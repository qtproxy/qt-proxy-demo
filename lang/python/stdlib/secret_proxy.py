import sys
import json
import urllib.request
import urllib.error
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

# ============================================================
# 重要：api_url 是唯一需要修改的变量！！！
# 这里获取 api_url：https://proxy.horocn.com/tools/api-doc
# 注意：请确保 API 链接中包含 format=json 参数
# ============================================================
api_url = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx"


def ensure_format_json(url):
    parsed = urlparse(url)
    params = parse_qs(parsed.query)
    if params.get("format") == ["json"]:
        return url
    params["format"] = ["json"]
    new_query = urlencode(params, doseq=True)
    new_url = urlunparse(parsed._replace(query=new_query))
    print("API 链接中未包含 format=json 参数，已自动添加")
    return new_url


def main():
    url = ensure_format_json(api_url)

    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=10) as resp:
            body = resp.read().decode("utf-8")
        data = json.loads(body)
    except urllib.error.URLError as e:
        print(f"API 请求异常: {e}")
        sys.exit(1)
    except json.JSONDecodeError:
        print("API 返回的不是有效的 JSON 数据")
        sys.exit(1)

    # 检查错误码
    if data.get("code") != 0:
        data_field = data.get("data", {})
        tip = data_field.get("tip", "") if isinstance(data_field, dict) else ""
        error_info = {
            "msg": data.get("msg", "未知错误"),
            "tip": tip,
            "code": data.get("code")
        }
        print(f"API 请求失败 [错误码: {error_info['code']}]")
        print(f"   原因: {error_info['msg']}")
        if error_info['tip']:
            print(f"   建议: {error_info['tip']}")
        sys.exit(1)

    proxy_list = data.get("data", [])
    if not isinstance(proxy_list, list):
        print(f"API 返回数据格式异常，期望列表，实际: {type(proxy_list).__name__}")
        sys.exit(1)

    print(f"本次提取到 {len(proxy_list)} 个代理IP")

    # 使用代理IP发送请求
    target_url = "http://42.194.246.108:9444/ip"

    for proxy_info in proxy_list:
        host = proxy_info["host"]
        port = proxy_info["port"]
        proxy_handler = urllib.request.ProxyHandler({
            "http": f"http://{host}:{port}",
            "https": f"http://{host}:{port}",
        })
        opener = urllib.request.build_opener(proxy_handler)
        try:
            req = urllib.request.Request(target_url)
            with opener.open(req, timeout=10) as result:
                text = result.read().decode("utf-8")
            print(f"代理 {host}:{port} => 状态码: {result.status}, 响应: {text[:200]}")
        except Exception as e:
            print(f"代理 {host}:{port} 请求失败: {e}")


if __name__ == "__main__":
    main()
