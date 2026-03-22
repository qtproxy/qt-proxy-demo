require 'net/http'
require 'uri'
require 'json'

# ============================================================
# 重要：api_url 是唯一需要修改的变量！！！
# 这里获取 api_url：https://proxy.horocn.com/tools/api-doc
# 注意：请确保 API 链接中包含 format=json 参数
# ============================================================
API_URL = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx"

def ensure_format_json(url)
  uri = URI.parse(url)
  params = URI.decode_www_form(uri.query || "").to_h
  if params["format"] == "json"
    return url
  end
  params["format"] = "json"
  uri.query = URI.encode_www_form(params)
  puts "API 链接中未包含 format=json 参数，已自动添加"
  uri.to_s
end

def main
  url = ensure_format_json(API_URL)

  # 第一步：获取代理IP列表
  begin
    uri = URI.parse(url)
    http = Net::HTTP.new(uri.host, uri.port)
    http.use_ssl = (uri.scheme == "https")
    http.open_timeout = 10
    http.read_timeout = 10
    response = http.get(uri.request_uri)
    data = JSON.parse(response.body)
  rescue StandardError => e
    puts "API 请求异常: #{e}"
    exit 1
  end

  # 检查错误码
  if data["code"] != 0
    data_field = data["data"] || {}
    tip = data_field.is_a?(Hash) ? (data_field["tip"] || "") : ""
    puts "API 请求失败 [错误码: #{data["code"]}]"
    puts "   原因: #{data["msg"] || "未知错误"}"
    puts "   建议: #{tip}" unless tip.empty?
    exit 1
  end

  proxy_list = data["data"]
  unless proxy_list.is_a?(Array)
    puts "API 返回数据格式异常，期望列表，实际: #{proxy_list.class}"
    exit 1
  end

  puts "本次提取到 #{proxy_list.length} 个代理IP"

  # 第二步：使用代理IP发送请求
  target_url = "http://42.194.246.108:9444/ip"
  target_uri = URI.parse(target_url)

  proxy_list.each do |proxy_info|
    host = proxy_info["host"]
    port = proxy_info["port"]
    begin
      http = Net::HTTP.new(target_uri.host, target_uri.port, host, port.to_i)
      http.open_timeout = 10
      http.read_timeout = 10
      result = http.get(target_uri.request_uri)
      puts "代理 #{host}:#{port} => 状态码: #{result.code}, 响应: #{result.body[0, 200]}"
    rescue StandardError => e
      puts "代理 #{host}:#{port} 请求失败: #{e}"
    end
  end
end

main
