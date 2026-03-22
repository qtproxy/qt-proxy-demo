const { PlaywrightCrawler } = require("crawlee");

// 代理隧道验证信息
// 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
// 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
const proxyUser = "隧道代理订单号";
const proxyPass = "密码";

// 要访问的目标页面
const targetUrl = "http://42.194.246.108:9444/ip";

// 代理服务器
const proxyHost = "dyn.horocn.com";
const proxyPort = "50000";

const crawler = new PlaywrightCrawler({
  maxConcurrency: 1,
  async requestHandler({ page }) {
    const content = await page.content();
    console.log(content);
  },
});

crawler.run([{
  url: targetUrl,
  proxy: {
    url: `http://${proxyUser}:${proxyPass}@${proxyHost}:${proxyPort}`,
  },
}]);
