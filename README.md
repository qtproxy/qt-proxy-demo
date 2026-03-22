## 说明

[蜻蜓代理](https://proxy.horocn.com) 是一家企业级HTTP代理IP提供商，专注于爬虫数据采集业务。

我们提供两个服务：
1. [私密代理](https://proxy.horocn.com/buy/secret-proxy.html)：用户需通过 API 接口获取代理 IP 列表，使用 IP 白名单进行身份验证，适合需要自主管理 IP 池、灵活度要求高的开发者。
2. [隧道代理](https://proxy.horocn.com/buy/tunnel-proxy.html)：平台提供统一的入口，云端动态转发请求，每次请求自动切换新 IP。使用账号密码验证，极简接入

这个仓库是各种编程语言、多框架使用我们服务的示例代码。其中，`secret_proxy` 代表私密代理，`tunnel_proxy` 代表隧道代理。

## 编程语言示例

| 语言 | 标准库示例 | 第三方库示例 | 第三方库 |
|------|:---:|:---:|------|
| [Python](lang/python/) | [有](lang/python/stdlib/) | [有](lang/python/thirdparty/) | requests |
| [Java](lang/java/) | [有](lang/java/stdlib/) | [有](lang/java/thirdparty/) | OkHttp + Gson |
| [Node.js](lang/nodejs/) | [有](lang/nodejs/stdlib/) | [有](lang/nodejs/thirdparty/) | axios |
| [C#](lang/csharp/) | [有](lang/csharp/stdlib/) | [有](lang/csharp/thirdparty/) | RestSharp |
| [PHP](lang/php/) | [有](lang/php/stdlib/) | [有](lang/php/thirdparty/) | GuzzleHttp |
| [C++](lang/cpp/) | 无 | [有](lang/cpp/thirdparty/) | libcurl + nlohmann/json |
| [C](lang/c/) | 无 | [有](lang/c/thirdparty/) | libcurl |
| [Go](lang/golang/) | [有](lang/golang/stdlib/) | [有](lang/golang/thirdparty/) | go-resty/resty |
| [Ruby](lang/ruby/) | [有](lang/ruby/stdlib/) | [有](lang/ruby/thirdparty/) | httparty |
| [Swift](lang/swift/) | [有](lang/swift/stdlib/) | [有](lang/swift/thirdparty/) | Alamofire |
| [Rust](lang/rust/) | 无 | [有](lang/rust/thirdparty/) | reqwest + tokio + serde |
| [Perl](lang/perl/) | [有](lang/perl/stdlib/) | [有](lang/perl/thirdparty/) | LWP::UserAgent |
| [Delphi](lang/delphi/) | [有](lang/delphi/stdlib/) | [有](lang/delphi/thirdparty/) | Indy (IdHTTP) |
| [VB.NET](lang/vb/) | [有](lang/vb/stdlib/) | [有](lang/vb/thirdparty/) | RestSharp |
| [易语言](lang/epl/) | [有](lang/epl/stdlib/) | 无 | - |

> C、C++、Rust 标准库不提供 HTTP 客户端功能，因此仅提供第三方库示例。

## 浏览器自动化

| 工具 | 语言 | 目录 |
|------|------|:---:|
| Selenium | Python | [查看](browser/selenium/) |
| Playwright | Node.js | [查看](browser/playwright/) |
| Puppeteer | Node.js | [查看](browser/puppeteer/) |
| PhantomJS | Python | [查看](browser/phantomjs/) |
| Splash | Python | [查看](browser/splash/) |
| Requests-HTML | Python | [查看](browser/requests_html/) |
| HTTPX | Python | [查看](browser/httpx/) |
| ChromeDP | Go | [查看](browser/chromedp/) |
| Rod | Go | [查看](browser/rod/) |
| Crawlee | Node.js | [查看](browser/crawlee/) |
| Camoufox | Python | [查看](browser/camoufox/) |
| Botright | Python | [查看](browser/botright/) |
| Rebrowser | Node.js | [查看](browser/rebrowser/) |
| Rendertron | Python | [查看](browser/rendertron/) |
| Ferret | Go | [查看](browser/ferret/) |

## 爬虫框架

| 框架 | 语言 | 目录 |
|------|------|:---:|
| Scrapy | Python | [查看](crawlers/scrapy/) |
| Crawlee | Python | [查看](crawlers/crawlee/) |
| Crawl4AI | Python | [查看](crawlers/crawl4ai/) |
| Firecrawl | Python | [查看](crawlers/firecrawl/) |
| PySpider | Python | [查看](crawlers/pyspider/) |
| EasySpider | Python | [查看](crawlers/easyspider/) |
