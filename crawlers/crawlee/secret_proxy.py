"""
Crawlee 短效代理接入示例

先通过 API 提取代理IP列表，再通过 ProxyConfiguration 轮换使用。
"""

import sys
import asyncio
import requests
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

# ============================================================
# 重要：api_url 是唯一需要修改的变量！！！
# 这里获取 api_url：https://proxy.horocn.com/tools/api-doc
# 注意：请确保 API 链接中包含 format=json 参数
# ============================================================
api_url = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx"


def ensure_format_json(url):
    parsed = urlparse(url)
    params = parse_qs(parsed.query)
    if params.get("format") == ["json"]:
        return url
    params["format"] = ["json"]
    new_query = urlencode(params, doseq=True)
    new_url = urlunparse(parsed._replace(query=new_query))
    print(f"API 链接中未包含 format=json 参数，已自动添加")
    return new_url


def fetch_proxies():
    """从 API 提取代理IP列表"""
    url = ensure_format_json(api_url)

    try:
        resp = requests.get(url, timeout=10)
        data = resp.json()
    except requests.RequestException as e:
        print(f"API 请求异常: {e}")
        sys.exit(1)
    except ValueError:
        print(f"API 返回的不是有效的 JSON 数据")
        sys.exit(1)

    if data.get("code") != 0:
        data_field = data.get("data", {})
        tip = data_field.get("tip", "") if isinstance(data_field, dict) else ""
        print(f"API 请求失败 [错误码: {data.get('code')}]")
        print(f"   原因: {data.get('msg', '未知错误')}")
        if tip:
            print(f"   建议: {tip}")
        sys.exit(1)

    proxy_list = data.get("data", [])
    if not isinstance(proxy_list, list):
        print(f"API 返回数据格式异常，期望列表，实际: {type(proxy_list).__name__}")
        sys.exit(1)

    print(f"本次提取到 {len(proxy_list)} 个代理IP")
    return proxy_list


async def main():
    from crawlee.beautifulsoup_crawler import BeautifulSoupCrawler
    from crawlee.proxy_configuration import ProxyConfiguration

    proxy_list = fetch_proxies()
    proxy_urls = [f"http://{p['host']}:{p['port']}" for p in proxy_list]

    proxy_configuration = ProxyConfiguration(proxy_urls=proxy_urls)
    crawler = BeautifulSoupCrawler(proxy_configuration=proxy_configuration)

    @crawler.router.default_handler
    async def request_handler(context):
        context.log.info(
            f"代理响应 => URL: {context.request.url}, 状态码: {context.http_response.status_code}"
        )
        context.log.info(f"响应内容: {(await context.http_response.read()).decode()[:200]}")

    # 返回结果参考：{"origin":"xxx"}
    # 这是我们内部搭建的 httpbin
    await crawler.run(["http://42.194.246.108:9444/ip"])


if __name__ == "__main__":
    asyncio.run(main())
