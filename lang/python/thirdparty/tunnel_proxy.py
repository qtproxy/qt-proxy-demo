import requests
from urllib.parse import quote

# 代理隧道验证信息
# 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
# 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
proxyUser = "隧道代理订单号"
proxyPass = "密码"

# 要访问的目标页面
# 返回结果参考：{"origin":"xxx"}
# 这是我们内部搭建的 httpbin
targetUrl = "http://42.194.246.108:9444/ip"

# 代理服务器
proxyHost = "dyn.horocn.com"
proxyPort = "50000"

proxyMeta = "http://%(user)s:%(pass)s@%(host)s:%(port)s" % {
    "host": proxyHost,
    "port": proxyPort,
    "user": quote(proxyUser),
    "pass": quote(proxyPass),
}

proxies = {
    "http": proxyMeta,
    "https": proxyMeta,
}

try:
    resp = requests.get(targetUrl, proxies=proxies, timeout=10)
    print(resp.text)
except requests.exceptions.RequestException as e:
    print(f"请求失败: {e}")
