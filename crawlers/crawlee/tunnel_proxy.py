"""
Crawlee 隧道代理接入示例

通过 ProxyConfiguration 配置隧道代理。
"""

import asyncio
from urllib.parse import quote

# ============================================================
# 重要：请修改以下两个变量为你自己的隧道代理订单号和密码！！！
# 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
# ============================================================
proxyUser = "隧道代理订单号"
proxyPass = "密码"

# 代理服务器
proxyHost = "dyn.horocn.com"
proxyPort = "50000"

proxyUrl = "http://%(user)s:%(pass)s@%(host)s:%(port)s" % {
    "host": proxyHost,
    "port": proxyPort,
    "user": quote(proxyUser),
    "pass": quote(proxyPass),
}


async def main():
    from crawlee.beautifulsoup_crawler import BeautifulSoupCrawler
    from crawlee.proxy_configuration import ProxyConfiguration

    proxy_configuration = ProxyConfiguration(proxy_urls=[proxyUrl])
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
