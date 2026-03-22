import requests
from urllib.parse import quote

# 代理隧道验证信息
# 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
# 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
proxy_user = "隧道代理订单号"
proxy_pass = "密码"

# 要访问的目标页面
target_url = "http://42.194.246.108:9444/ip"

# 代理服务器
proxy_host = "dyn.horocn.com"
proxy_port = "50000"

proxy_meta = "http://%(user)s:%(pass)s@%(host)s:%(port)s" % {
    "host": proxy_host,
    "port": proxy_port,
    "user": quote(proxy_user),
    "pass": quote(proxy_pass),
}

proxies = {
    "http": proxy_meta,
    "https": proxy_meta,
}

try:
    from requests_html import HTMLSession
    session = HTMLSession()
    resp = session.get(target_url, proxies=proxies, timeout=10)
    print(resp.text)
except Exception as e:
    print(f"请求失败: {e}")
