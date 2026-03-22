import asyncio
import botright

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


async def main():
    async with botright.Botright() as botright_client:
        # 设置代理（带认证）
        proxy = f"http://{proxy_user}:{proxy_pass}@{proxy_host}:{proxy_port}"
        page = await botright_client.new_page()
        await page.set_proxy(proxy)

        await page.goto(target_url)
        content = await page.content()
        print(content)
        await page.close()


asyncio.run(main())
