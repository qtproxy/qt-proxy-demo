const puppeteer = require("puppeteer");
const http = require("http");
const { URL } = require("url");

// ============================================================
// 重要：apiUrl 是唯一需要修改的变量！！！
// 这里获取 apiUrl：https://proxy.horocn.com/tools/api-doc
// 注意：请确保 API 链接中包含 format=json 参数
// ============================================================
const apiUrl =
  "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx";

// 要访问的目标页面
// 返回结果参考：{"origin":"xxx"}
// 这是我们内部搭建的 httpbin
const targetUrl = "http://42.194.246.108:9444/ip";

function ensureFormatJson(url) {
  const u = new URL(url);
  if (u.searchParams.get("format") !== "json") {
    u.searchParams.set("format", "json");
    console.log("API 链接中未包含 format=json 参数，已自动添加");
  }
  return u.toString();
}

function httpGet(url) {
  return new Promise((resolve, reject) => {
    const req = (url.startsWith("https") ? require("https") : http).get(url, (res) => {
      let body = "";
      res.on("data", (chunk) => (body += chunk));
      res.on("end", () => resolve(body));
    });
    req.on("error", reject);
    req.setTimeout(10000, () => {
      req.destroy();
      reject(new Error("请求超时"));
    });
  });
}

async function fetchProxies() {
  const url = ensureFormatJson(apiUrl);
  const body = await httpGet(url);
  const data = JSON.parse(body);

  if (data.code !== 0) {
    const tip =
      data.data && typeof data.data === "object" ? data.data.tip || "" : "";
    console.error(`API 请求失败 [错误码: ${data.code}]`);
    console.error(`   原因: ${data.msg || "未知错误"}`);
    if (tip) console.error(`   建议: ${tip}`);
    process.exit(1);
  }

  if (!Array.isArray(data.data)) {
    console.error(
      `API 返回数据格式异常，期望数组，实际: ${typeof data.data}`
    );
    process.exit(1);
  }

  return data.data;
}

async function main() {
  const proxies = await fetchProxies();
  console.log(`本次提取到 ${proxies.length} 个代理IP`);

  for (const proxy of proxies) {
    const proxyServer = `${proxy.host}:${proxy.port}`;
    let browser;
    try {
      browser = await puppeteer.launch({
        headless: true,
        args: [
          `--proxy-server=http://${proxyServer}`,
          "--no-sandbox",
          "--disable-setuid-sandbox",
        ],
      });
      const page = await browser.newPage();
      page.setDefaultNavigationTimeout(15000);

      const response = await page.goto(targetUrl, {
        waitUntil: "networkidle0",
      });
      const text = await page.evaluate(() => document.body.innerText);
      console.log(
        `代理 ${proxyServer} => 状态码: ${response.status()}, 响应: ${text.slice(0, 200)}`
      );
    } catch (e) {
      console.log(`代理 ${proxyServer} 请求失败: ${e.message}`);
    } finally {
      if (browser) await browser.close();
    }
  }
}

main();
