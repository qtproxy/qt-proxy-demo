import base64
from selenium import webdriver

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


def main():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-setuid-sandbox")
    options.add_argument(f"--proxy-server=http://{proxy_host}:{proxy_port}")

    driver = webdriver.Chrome(options=options)

    try:
        # 隧道代理需要认证
        credentials = base64.b64encode(f"{proxy_user}:{proxy_pass}".encode()).decode()
        driver.execute_cdp_cmd("Network.enable", {})
        driver.execute_cdp_cmd("Network.setExtraHTTPHeaders", {
            "headers": {"Proxy-Authorization": f"Basic {credentials}"}
        })

        driver.get(target_url)
        print(driver.page_source)
    except Exception as e:
        print(f"请求失败: {e}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
