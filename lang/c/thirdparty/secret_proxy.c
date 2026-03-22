#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <curl/curl.h>

/*
 * ============================================================
 * 重要：API_URL 是唯一需要修改的变量！！！
 * 这里获取 API_URL：https://proxy.horocn.com/tools/api-doc
 * 注意：请确保 API 链接中包含 format=json 参数
 * ============================================================
 */
#define API_URL "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx"
#define TARGET_URL "http://42.194.246.108:9444/ip"

/* 响应数据缓冲区 */
struct ResponseBuffer {
    char *data;
    size_t size;
};

/* libcurl 写回调 */
static size_t write_callback(void *contents, size_t size, size_t nmemb, void *userp) {
    size_t total_size = size * nmemb;
    struct ResponseBuffer *buf = (struct ResponseBuffer *)userp;

    char *ptr = realloc(buf->data, buf->size + total_size + 1);
    if (!ptr) {
        fprintf(stderr, "内存分配失败\n");
        return 0;
    }

    buf->data = ptr;
    memcpy(&(buf->data[buf->size]), contents, total_size);
    buf->size += total_size;
    buf->data[buf->size] = '\0';

    return total_size;
}

/*
 * 简单的 JSON 字符串值提取
 * 注意：这是一个非常简化的实现，仅适用于简单场景
 */
static const char* json_get_string(const char *json, const char *key, char *buf, size_t buf_size) {
    char search[256];
    snprintf(search, sizeof(search), "\"%s\"", key);
    const char *pos = strstr(json, search);
    if (!pos) return NULL;

    pos = strchr(pos + strlen(search), ':');
    if (!pos) return NULL;
    pos++;
    while (*pos == ' ' || *pos == '\t') pos++;

    if (*pos == '"') {
        pos++;
        const char *end = strchr(pos, '"');
        if (!end) return NULL;
        size_t len = end - pos;
        if (len >= buf_size) len = buf_size - 1;
        strncpy(buf, pos, len);
        buf[len] = '\0';
        return buf;
    }
    return NULL;
}

/* 简单的 JSON 整数值提取 */
static int json_get_int(const char *json, const char *key, int default_value) {
    char search[256];
    snprintf(search, sizeof(search), "\"%s\"", key);
    const char *pos = strstr(json, search);
    if (!pos) return default_value;

    pos = strchr(pos + strlen(search), ':');
    if (!pos) return default_value;
    pos++;
    while (*pos == ' ' || *pos == '\t') pos++;

    return atoi(pos);
}

int main(void) {
    curl_global_init(CURL_GLOBAL_ALL);

    /* 第一步：获取代理IP列表 */
    CURL *curl = curl_easy_init();
    if (!curl) {
        fprintf(stderr, "curl 初始化失败\n");
        return 1;
    }

    struct ResponseBuffer response = {NULL, 0};
    response.data = malloc(1);
    response.data[0] = '\0';

    curl_easy_setopt(curl, CURLOPT_URL, API_URL);
    curl_easy_setopt(curl, CURLOPT_WRITEFUNCTION, write_callback);
    curl_easy_setopt(curl, CURLOPT_WRITEDATA, (void *)&response);
    curl_easy_setopt(curl, CURLOPT_TIMEOUT, 10L);

    CURLcode res = curl_easy_perform(curl);
    curl_easy_cleanup(curl);

    if (res != CURLE_OK) {
        fprintf(stderr, "API 请求异常: %s\n", curl_easy_strerror(res));
        free(response.data);
        curl_global_cleanup();
        return 1;
    }

    /* 检查错误码 */
    int code = json_get_int(response.data, "code", -1);
    if (code != 0) {
        char msg[512];
        if (!json_get_string(response.data, "msg", msg, sizeof(msg))) {
            strcpy(msg, "未知错误");
        }
        printf("API 请求失败 [错误码: %d]\n", code);
        printf("   原因: %s\n", msg);
        free(response.data);
        curl_global_cleanup();
        return 1;
    }

    /* 提取代理列表（简单解析） */
    char hosts[10][64];
    int ports[10];
    int proxy_count = 0;

    const char *search_pos = response.data;
    while (proxy_count < 10) {
        const char *host_pos = strstr(search_pos, "\"host\"");
        if (!host_pos) break;

        char host[64];
        if (!json_get_string(host_pos, "host", host, sizeof(host))) break;

        int port = json_get_int(host_pos, "port", 0);
        if (port == 0) {
            /* port 可能是字符串格式 */
            char port_str[16];
            if (json_get_string(host_pos, "port", port_str, sizeof(port_str))) {
                port = atoi(port_str);
            }
        }

        strcpy(hosts[proxy_count], host);
        ports[proxy_count] = port;
        proxy_count++;

        search_pos = host_pos + 6;
    }

    printf("本次提取到 %d 个代理IP\n", proxy_count);
    free(response.data);

    /* 第二步：使用代理IP发送请求 */
    for (int i = 0; i < proxy_count; i++) {
        CURL *proxy_curl = curl_easy_init();
        if (!proxy_curl) continue;

        struct ResponseBuffer proxy_response = {NULL, 0};
        proxy_response.data = malloc(1);
        proxy_response.data[0] = '\0';

        char proxy_str[128];
        snprintf(proxy_str, sizeof(proxy_str), "http://%s:%d", hosts[i], ports[i]);

        curl_easy_setopt(proxy_curl, CURLOPT_URL, TARGET_URL);
        curl_easy_setopt(proxy_curl, CURLOPT_PROXY, proxy_str);
        curl_easy_setopt(proxy_curl, CURLOPT_WRITEFUNCTION, write_callback);
        curl_easy_setopt(proxy_curl, CURLOPT_WRITEDATA, (void *)&proxy_response);
        curl_easy_setopt(proxy_curl, CURLOPT_TIMEOUT, 10L);

        CURLcode proxy_res = curl_easy_perform(proxy_curl);
        if (proxy_res == CURLE_OK) {
            long status_code;
            curl_easy_getinfo(proxy_curl, CURLINFO_RESPONSE_CODE, &status_code);
            /* 截取前200个字符 */
            if (proxy_response.size > 200) proxy_response.data[200] = '\0';
            printf("代理 %s:%d => 状态码: %ld, 响应: %s\n",
                   hosts[i], ports[i], status_code, proxy_response.data);
        } else {
            printf("代理 %s:%d 请求失败: %s\n",
                   hosts[i], ports[i], curl_easy_strerror(proxy_res));
        }

        free(proxy_response.data);
        curl_easy_cleanup(proxy_curl);
    }

    curl_global_cleanup();
    return 0;
}
