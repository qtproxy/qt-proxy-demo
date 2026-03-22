## 说明

[蜻蜓代理](https://proxy.horocn.com) 是一家企业级HTTP代理IP提供商，专注于爬虫数据采集业务。

我们提供两个服务：
1. [私密代理](https://proxy.horocn.com/buy/secret-proxy.html)：用户需通过 API 接口获取代理 IP 列表，使用 IP 白名单进行身份验证，适合需要自主管理 IP 池、灵活度要求高的开发者。
2. [隧道代理](https://proxy.horocn.com/buy/tunnel-proxy.html)：平台提供统一的入口，云端动态转发请求，每次请求自动切换新 IP。使用账号密码验证，极简接入。

这个仓库是各种编程语言、多框架使用我们服务的示例代码。其中，`secret_proxy` 代表私密代理，`tunnel_proxy` 代表隧道代理。

## 编程语言示例

- **Python** — [标准库](lang/python/stdlib/) / [第三方库](lang/python/thirdparty/)（requests） / [HTTPX](browser/httpx/)（异步 HTTP 客户端）
- **Java** — [标准库](lang/java/stdlib/) / [第三方库](lang/java/thirdparty/)（OkHttp + Gson）
- **Node.js** — [标准库](lang/nodejs/stdlib/) / [第三方库](lang/nodejs/thirdparty/)（axios）
- **C#** — [标准库](lang/csharp/stdlib/) / [第三方库](lang/csharp/thirdparty/)（RestSharp）
- **PHP** — [标准库](lang/php/stdlib/) / [第三方库](lang/php/thirdparty/)（GuzzleHttp）
- **C++** — [第三方库](lang/cpp/thirdparty/)（libcurl + nlohmann/json）
- **C** — [第三方库](lang/c/thirdparty/)（libcurl）
- **Go** — [标准库](lang/golang/stdlib/) / [第三方库](lang/golang/thirdparty/)（go-resty/resty）
- **Ruby** — [标准库](lang/ruby/stdlib/) / [第三方库](lang/ruby/thirdparty/)（httparty）
- **Swift** — [标准库](lang/swift/stdlib/) / [第三方库](lang/swift/thirdparty/)（Alamofire）
- **Rust** — [第三方库](lang/rust/thirdparty/)（reqwest + tokio + serde）
- **Perl** — [标准库](lang/perl/stdlib/) / [第三方库](lang/perl/thirdparty/)（LWP::UserAgent）
- **Delphi** — [标准库](lang/delphi/stdlib/) / [第三方库](lang/delphi/thirdparty/)（Indy）
- **VB.NET** — [标准库](lang/vb/stdlib/) / [第三方库](lang/vb/thirdparty/)（RestSharp）
- **易语言** — [标准库](lang/epl/stdlib/)

## 浏览器自动化

| 工具 | 语言 | 目录 | 备注 |
|------|------|:---:|------|
| Selenium | Python | [查看](browser/selenium/) | |
| Playwright | Node.js | [查看](browser/playwright/) | |
| Puppeteer | Node.js | [查看](browser/puppeteer/) | |
| PhantomJS | Python | [查看](browser/phantomjs/) | ⚠️ 已停止维护 |
| Splash | Python | [查看](browser/splash/) | |
| Requests-HTML | Python | [查看](browser/requests_html/) | 内置 Pyppeteer 渲染 |
| ChromeDP | Go | [查看](browser/chromedp/) | |
| Rod | Go | [查看](browser/rod/) | |
| Crawlee | Node.js | [查看](browser/crawlee/) | |
| Camoufox | Python | [查看](browser/camoufox/) | |
| Botright | Python | [查看](browser/botright/) | |
| Rebrowser | Node.js | [查看](browser/rebrowser/) | |
| Rendertron | Python | [查看](browser/rendertron/) | |
| Ferret | Go | [查看](browser/ferret/) | |

## 爬虫框架

| 框架 | 语言 | 目录 | 备注 |
|------|------|:---:|------|
| Scrapy | Python | [查看](crawlers/scrapy/) | |
| Crawlee | Python | [查看](crawlers/crawlee/) | |
| Crawl4AI | Python | [查看](crawlers/crawl4ai/) | AI/LLM 友好 |
| Firecrawl | Python | [查看](crawlers/firecrawl/) | |
| PySpider | Python | [查看](crawlers/pyspider/) | 维护频率较低 |
| EasySpider | Python | [查看](crawlers/easyspider/) | |
