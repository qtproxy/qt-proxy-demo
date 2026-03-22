"""
Crawl4ai 隧道代理接入示例

通过 BrowserConfig 配置隧道代理。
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
    from crawl4ai import AsyncWebCrawler, BrowserConfig

    browser_config = BrowserConfig(proxy=proxyUrl)

    async with AsyncWebCrawler(config=browser_config) as crawler:
        # 返回结果参考：{"origin":"xxx"}
        # 这是我们内部搭建的 httpbin
        result = await crawler.arun(url="http://42.194.246.108:9444/ip")
        print(f"代理响应 => {result.html[:200]}")


if __name__ == "__main__":
    asyncio.run(main())
