#include <iostream>
#include <string>
#include <utility>
#include <vector>
#include <curl/curl.h>
#include <nlohmann/json.hpp>

using json = nlohmann::json;

/*
 * ============================================================
 * 重要：API_URL 是唯一需要修改的变量！！！
 * 这里获取 API_URL：https://proxy.horocn.com/tools/api-doc
 * 注意：请确保 API 链接中包含 format=json 参数
 * ============================================================
 */
const std::string API_URL = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx";
const std::string TARGET_URL = "http://42.194.246.108:9444/ip";

/* libcurl 写回调 */
static size_t write_callback(void* contents, size_t size, size_t nmemb, std::string* userp) {
    size_t total_size = size * nmemb;
    userp->append(static_cast<char*>(contents), total_size);
    return total_size;
}

/* 发送 HTTP GET 请求 */
std::pair<std::string, long> http_get(const std::string& url, const std::string& proxy = "") {
    CURL* curl = curl_easy_init();
    if (!curl) throw std::runtime_error("curl 初始化失败");

    std::string response;
    curl_easy_setopt(curl, CURLOPT_URL, url.c_str());
    curl_easy_setopt(curl, CURLOPT_WRITEFUNCTION, write_callback);
    curl_easy_setopt(curl, CURLOPT_WRITEDATA, &response);
    curl_easy_setopt(curl, CURLOPT_TIMEOUT, 10L);

    if (!proxy.empty()) {
        curl_easy_setopt(curl, CURLOPT_PROXY, proxy.c_str());
    }

    CURLcode res = curl_easy_perform(curl);
    long status_code = 0;
    curl_easy_getinfo(curl, CURLINFO_RESPONSE_CODE, &status_code);
    curl_easy_cleanup(curl);

    if (res != CURLE_OK) {
        throw std::runtime_error(curl_easy_strerror(res));
    }

    return {response, status_code};
}

int main() {
    curl_global_init(CURL_GLOBAL_ALL);

    // 第一步：获取代理IP列表
    std::string response_body;
    try {
        response_body = http_get(API_URL).first;
    } catch (const std::exception& e) {
        std::cout << "API 请求异常: " << e.what() << std::endl;
        curl_global_cleanup();
        return 1;
    }

    json data;
    try {
        data = json::parse(response_body);
    } catch (...) {
        std::cout << "API 返回的不是有效的 JSON 数据" << std::endl;
        curl_global_cleanup();
        return 1;
    }

    // 检查错误码
    int code = data.value("code", -1);
    if (code != 0) {
        std::string msg = data.value("msg", "未知错误");
        std::string tip;
        if (data.contains("data") && data["data"].is_object()) {
            tip = data["data"].value("tip", "");
        }
        std::cout << "API 请求失败 [错误码: " << code << "]" << std::endl;
        std::cout << "   原因: " << msg << std::endl;
        if (!tip.empty()) {
            std::cout << "   建议: " << tip << std::endl;
        }
        curl_global_cleanup();
        return 1;
    }

    auto proxy_list = data["data"];
    if (!proxy_list.is_array()) {
        std::cout << "API 返回数据格式异常" << std::endl;
        curl_global_cleanup();
        return 1;
    }

    std::cout << "本次提取到 " << proxy_list.size() << " 个代理IP" << std::endl;

    // 第二步：使用代理IP发送请求
    for (const auto& proxy_info : proxy_list) {
        std::string host = proxy_info.value("host", "");
        int port = 0;
        if (proxy_info["port"].is_number()) {
            port = proxy_info["port"].get<int>();
        } else if (proxy_info["port"].is_string()) {
            port = std::stoi(proxy_info["port"].get<std::string>());
        }

        std::string proxy_url = "http://" + host + ":" + std::to_string(port);
        try {
            auto result = http_get(TARGET_URL, proxy_url);
            std::string text = result.first.length() > 200 ? result.first.substr(0, 200) : result.first;
            std::cout << "代理 " << host << ":" << port << " => 状态码: " << result.second << ", 响应: " << text << std::endl;
        } catch (const std::exception& e) {
            std::cout << "代理 " << host << ":" << port << " 请求失败: " << e.what() << std::endl;
        }
    }

    curl_global_cleanup();
    return 0;
}
