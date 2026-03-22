import requests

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

# Rendertron 服务器地址
rendertron_url = "http://localhost:3000/render"

# Rendertron 通过自定义请求头传递代理信息
headers = {
    "x-prerender-proxy": f"http://{proxy_user}:{proxy_pass}@{proxy_host}:{proxy_port}",
}

payload = {
    "url": target_url,
}

try:
    resp = requests.get(rendertron_url, params=payload, headers=headers, timeout=30)
    print(resp.text)
except requests.exceptions.RequestException as e:
    print(f"请求失败: {e}")
