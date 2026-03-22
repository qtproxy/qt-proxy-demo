#include <iostream>
#include <string>
#include <curl/curl.h>

/*
 * 代理隧道验证信息
 * 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
 * 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
 */
const std::string PROXY_USER = "隧道代理订单号";
const std::string PROXY_PASS = "密码";

/* 要访问的目标页面 */
const std::string TARGET_URL = "http://42.194.246.108:9444/ip";

/* 代理服务器 */
const std::string PROXY_HOST = "dyn.horocn.com";
const int PROXY_PORT = 50000;

static size_t write_callback(void* contents, size_t size, size_t nmemb, std::string* userp) {
    size_t total_size = size * nmemb;
    userp->append(static_cast<char*>(contents), total_size);
    return total_size;
}

int main() {
    curl_global_init(CURL_GLOBAL_ALL);
    CURL* curl = curl_easy_init();

    if (!curl) {
        std::cerr << "curl 初始化失败" << std::endl;
        return 1;
    }

    std::string response;
    std::string proxy_str = "http://" + PROXY_HOST + ":" + std::to_string(PROXY_PORT);

    curl_easy_setopt(curl, CURLOPT_URL, TARGET_URL.c_str());
    curl_easy_setopt(curl, CURLOPT_PROXY, proxy_str.c_str());
    curl_easy_setopt(curl, CURLOPT_PROXYUSERNAME, PROXY_USER.c_str());
    curl_easy_setopt(curl, CURLOPT_PROXYPASSWORD, PROXY_PASS.c_str());
    curl_easy_setopt(curl, CURLOPT_WRITEFUNCTION, write_callback);
    curl_easy_setopt(curl, CURLOPT_WRITEDATA, &response);
    curl_easy_setopt(curl, CURLOPT_TIMEOUT, 10L);

    CURLcode res = curl_easy_perform(curl);

    if (res == CURLE_OK) {
        std::cout << response << std::endl;
    } else {
        std::cout << "请求失败: " << curl_easy_strerror(res) << std::endl;
    }

    curl_easy_cleanup(curl);
    curl_global_cleanup();

    return 0;
}
