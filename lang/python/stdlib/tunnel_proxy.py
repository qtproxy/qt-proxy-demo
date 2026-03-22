import urllib.request
from urllib.parse import quote

# 代理隧道验证信息
# 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
# 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
proxy_user = "隧道代理订单号"
proxy_pass = "密码"

# 要访问的目标页面
# 返回结果参考：{"origin":"xxx"}
# 这是我们内部搭建的 httpbin
target_url = "http://42.194.246.108:9444/ip"

# 代理服务器
proxy_host = "dyn.horocn.com"
proxy_port = "50000"

proxy_url = f"http://{quote(proxy_user)}:{quote(proxy_pass)}@{proxy_host}:{proxy_port}"

proxy_handler = urllib.request.ProxyHandler({
    "http": proxy_url,
    "https": proxy_url,
})
opener = urllib.request.build_opener(proxy_handler)

try:
    req = urllib.request.Request(target_url)
    with opener.open(req, timeout=10) as resp:
        print(resp.read().decode("utf-8"))
except Exception as e:
    print(f"请求失败: {e}")
