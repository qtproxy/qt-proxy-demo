"""
Scrapy 隧道代理接入示例

通过请求的 meta 参数设置隧道代理，每次请求自动切换IP。
"""

import scrapy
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


class ProxySpider(scrapy.Spider):
    name = "proxy_spider"

    def start_requests(self):
        # 返回结果参考：{"origin":"xxx"}
        # 这是我们内部搭建的 httpbin
        target_url = "http://42.194.246.108:9444/ip"

        for _ in range(3):
            yield scrapy.Request(
                url=target_url,
                meta={"proxy": proxyUrl},
                callback=self.parse,
                dont_filter=True,
            )

    def parse(self, response):
        self.logger.info(f"代理响应 => 状态码: {response.status}, 响应: {response.text[:200]}")


# ============================================================
# 运行方式: scrapy runspider tunnel_proxy.py
# ============================================================
