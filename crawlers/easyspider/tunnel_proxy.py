"""
EasySpider 隧道代理接入示例

EasySpider 是可视化爬虫，在「高级设置」->「代理」中填入下方生成的代理地址即可。
"""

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
    print(f"请将以下代理地址填入 EasySpider「高级设置」->「代理」中：")
    print(f"  {proxyUrl}")
