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

# Splash 服务器地址
splash_url = "http://localhost:8050/render.json"

payload = {
    "url": target_url,
    "proxy": f"{proxy_host}:{proxy_port}",
    "proxy_auth": f"{proxy_user}:{proxy_pass}",
}

try:
    resp = requests.post(splash_url, json=payload, timeout=30)
    print(resp.text)
except requests.exceptions.RequestException as e:
    print(f"请求失败: {e}")
