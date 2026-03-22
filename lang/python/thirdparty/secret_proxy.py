import sys
import requests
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
    print(f"API 链接中未包含 format=json 参数，已自动添加")
    return new_url


def main():
    url = ensure_format_json(api_url)

    try:
        resp = requests.get(url, timeout=10)
        data = resp.json()
    except requests.RequestException as e:
        print(f"API 请求异常: {e}")
        sys.exit(1)
    except ValueError:
        print(f"API 返回的不是有效的 JSON 数据")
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

    # 第二步：使用代理IP发送请求
    # 返回结果参考：{"origin":"xxx"}
    # 这是我们内部搭建的 httpbin
    target_url = "http://42.194.246.108:9444/ip"

    for proxy_info in proxy_list:
        host = proxy_info["host"]
        port = proxy_info["port"]
        proxies = {
            "http": f"http://{host}:{port}",
            "https": f"http://{host}:{port}",
        }
        try:
            result = requests.get(target_url, proxies=proxies, timeout=10)
            print(f"代理 {host}:{port} => 状态码: {result.status_code}, 响应: {result.text[:200]}")
        except requests.RequestException as e:
            print(f"代理 {host}:{port} 请求失败: {e}")


if __name__ == "__main__":
    main()
