import sys
import requests
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

# ============================================================
# 重要：api_url 是唯一需要修改的变量！！！
# 这里获取 api_url：https://proxy.horocn.com/tools/api-doc
# 注意：请确保 API 链接中包含 format=json 参数
# ============================================================
api_url = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx"

# PhantomJS 脚本模板
phantomjs_script = """
var page = require('webpage').create();
var system = require('system');

var proxyServer = system.args[1];
var targetUrl = system.args[2];

page.settings.proxy = proxyServer;
page.settings.proxyAuth = system.args[3] + ':' + system.args[4];

page.open(targetUrl, function(status) {
    if (status === 'success') {
        console.log(page.content);
    } else {
        console.log('Page failed to load');
    }
    phantom.exit();
});
"""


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

        # 使用 subprocess 调用 phantomjs
        import subprocess
        result = subprocess.run(
            ["phantomjs", phantomjs_script, proxy_server, target_url, "", ""],
            capture_output=True,
            text=True
        )
        print(f"代理 {proxy_server} => {result.stdout[:200]}")


if __name__ == "__main__":
    main()
