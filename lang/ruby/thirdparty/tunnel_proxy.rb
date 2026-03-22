require 'httparty'
require 'uri'

# 代理隧道验证信息
# 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
# 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
PROXY_USER = "隧道代理订单号"
PROXY_PASS = "密码"

# 要访问的目标页面
TARGET_URL = "http://42.194.246.108:9444/ip"

# 代理服务器
PROXY_HOST = "dyn.horocn.com"
PROXY_PORT = 50000

begin
  response = HTTParty.get(
    TARGET_URL,
    timeout: 10,
    http_proxyaddr: PROXY_HOST,
    http_proxyport: PROXY_PORT,
    http_proxyuser: PROXY_USER,
    http_proxypass: PROXY_PASS
  )
  puts response.body
rescue StandardError => e
  puts "请求失败: #{e}"
end
