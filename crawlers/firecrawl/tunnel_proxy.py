"""
Firecrawl 隧道代理接入示例

自部署 Firecrawl 时，通过环境变量配置隧道代理。
"""

import os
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

if __name__ == "__main__":
    # 设置环境变量，Firecrawl 内部的 HTTP 请求会自动使用该代理
    os.environ["HTTP_PROXY"] = proxyUrl
    os.environ["HTTPS_PROXY"] = proxyUrl

    from firecrawl import FirecrawlApp

    app = FirecrawlApp(api_key="your_api_key", api_url="http://localhost:3002")

    # 返回结果参考：{"origin":"xxx"}
    # 这是我们内部搭建的 httpbin
    result = app.scrape_url("http://42.194.246.108:9444/ip")
    print(f"代理响应 => {result}")
