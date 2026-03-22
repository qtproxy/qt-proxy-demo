import sys
import requests
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

# ============================================================
# 重要：api_url 是唯一需要修改的变量！！！
# 这里获取 api_url：https://proxy.horocn.com/tools/api-doc
# 注意：请确保 API 链接中包含 format=json 参数
# ============================================================
api_url = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx"

# Rendertron 服务器地址
rendertron_url = "http://localhost:3000/render"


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


def fetch_with_rendertron(target_url, proxy_host, proxy_port):
    """使用 Rendertron 渲染页面"""
    # Rendertron 本身不支持代理，需要配合外部代理使用
    # 这里演示通过设置环境变量或启动参数使用代理
    payload = {
        "url": target_url,
    }
    headers = {
        "x-prerender-proxy": f"http://{proxy_host}:{proxy_port}",
    }
    try:
        resp = requests.get(rendertron_url, params=payload, headers=headers, timeout=30)
        return resp.text
    except requests.RequestException as e:
        return f"请求失败: {e}"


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

    if data.get("code") != 0:
        print(f"API 请求失败 [错误码: {data.get('code')}]")
        print(f"   原因: {data.get('msg', '未知错误')}")
        sys.exit(1)

    proxy_list = data.get("data", [])
    if not isinstance(proxy_list, list):
        print(f"API 返回数据格式异常")
        sys.exit(1)

    print(f"本次提取到 {len(proxy_list)} 个代理IP")

    target_url = "http://42.194.246.108:9444/ip"

    for proxy_info in proxy_list:
        host = proxy_info["host"]
        port = proxy_info["port"]
        proxy_server = f"{host}:{port}"

        result = fetch_with_rendertron(target_url, host, port)
        print(f"代理 {proxy_server} => {result[:200]}")


if __name__ == "__main__":
    main()
