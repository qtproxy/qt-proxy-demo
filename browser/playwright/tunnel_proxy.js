const { chromium, firefox, webkit } = require("playwright");

// 代理隧道验证信息
// 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
// 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
const proxyUser = "隧道代理订单号";
const proxyPass = "密码";

// 要访问的目标页面
// 返回结果参考：{"origin":"xxx"}
// 这是我们内部搭建的 httpbin
const targetUrl = "http://42.194.246.108:9444/ip";

// 代理服务器
const proxyHost = "dyn.horocn.com";
const proxyPort = "50000";

async function main() {
  const browser = await chromium.launch({
    headless: true,
    proxy: {
      server: `http://${proxyHost}:${proxyPort}`,
      username: proxyUser,
      password: proxyPass,
    },
  });

  try {
    const page = await browser.newPage();
    page.setDefaultNavigationTimeout(15000);

    const response = await page.goto(targetUrl, { waitUntil: "networkidle" });
    const text = await page.evaluate(() => document.body.innerText);
    console.log(text);
  } catch (e) {
    console.log(`请求失败: ${e.message}`);
  } finally {
    await browser.close();
  }
}

main();
