#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <curl/curl.h>

/*
 * 代理隧道验证信息
 * 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
 * 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
 */
#define PROXY_USER "隧道代理订单号"
#define PROXY_PASS "密码"

/* 要访问的目标页面 */
#define TARGET_URL "http://42.194.246.108:9444/ip"

/* 代理服务器 */
#define PROXY_HOST "dyn.horocn.com"
#define PROXY_PORT 50000

struct ResponseBuffer {
    char *data;
    size_t size;
};

static size_t write_callback(void *contents, size_t size, size_t nmemb, void *userp) {
    size_t total_size = size * nmemb;
    struct ResponseBuffer *buf = (struct ResponseBuffer *)userp;

    char *ptr = realloc(buf->data, buf->size + total_size + 1);
    if (!ptr) return 0;

    buf->data = ptr;
    memcpy(&(buf->data[buf->size]), contents, total_size);
    buf->size += total_size;
    buf->data[buf->size] = '\0';

    return total_size;
}

int main(void) {
    curl_global_init(CURL_GLOBAL_ALL);

    CURL *curl = curl_easy_init();
    if (!curl) {
        fprintf(stderr, "curl 初始化失败\n");
        return 1;
    }

    struct ResponseBuffer response = {NULL, 0};
    response.data = malloc(1);
    response.data[0] = '\0';

    char proxy_str[256];
    snprintf(proxy_str, sizeof(proxy_str), "http://%s:%d", PROXY_HOST, PROXY_PORT);

    curl_easy_setopt(curl, CURLOPT_URL, TARGET_URL);
    curl_easy_setopt(curl, CURLOPT_PROXY, proxy_str);
    curl_easy_setopt(curl, CURLOPT_PROXYUSERNAME, PROXY_USER);
    curl_easy_setopt(curl, CURLOPT_PROXYPASSWORD, PROXY_PASS);
    curl_easy_setopt(curl, CURLOPT_WRITEFUNCTION, write_callback);
    curl_easy_setopt(curl, CURLOPT_WRITEDATA, (void *)&response);
    curl_easy_setopt(curl, CURLOPT_TIMEOUT, 10L);

    CURLcode res = curl_easy_perform(curl);

    if (res == CURLE_OK) {
        printf("%s\n", response.data);
    } else {
        printf("请求失败: %s\n", curl_easy_strerror(res));
    }

    free(response.data);
    curl_easy_cleanup(curl);
    curl_global_cleanup();

    return 0;
}
