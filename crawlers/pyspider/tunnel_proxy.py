"""
pyspider 隧道代理接入示例

在 Handler 的 crawl_config 中配置隧道代理。
"""

from urllib.parse import quote
from pyspider.libs.base_handler import BaseHandler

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


class Handler(BaseHandler):
    # 返回结果参考：{"origin":"xxx"}
    # 这是我们内部搭建的 httpbin
    crawl_config = {
        "proxy": proxyUrl,
    }

    def on_start(self):
        self.crawl("http://42.194.246.108:9444/ip", callback=self.index_page)

    def index_page(self, response):
        print(f"代理响应 => 状态码: {response.status_code}, 响应: {response.text[:200]}")
