const http = require('http');
const https = require('https');

const apiUrl = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx";
const targetUrl = "http://42.194.246.108:9444/ip";

const get = (url, proxy) => new Promise((resolve, reject) => {
  const opts = proxy ? { hostname: proxy.host, port: proxy.port, path: url } : url;
  const req = (proxy ? http : url.startsWith('https') ? https : http).get(opts, res => {
    let b = ''; res.on('data', c => b += c);
    res.on('end', () => resolve({ status: res.statusCode, body: b }));
  });
  req.on('error', reject);
  req.setTimeout(4000, () => { req.destroy(); reject(new Error('timeout')); });
});

(async () => {
  const { body } = await get(apiUrl);
  const data = JSON.parse(body);
  if (data.code !== 0) { console.error(`API 失败: ${body}`); process.exit(1); }
  for (const p of data.data) {
    try {
      const { status, body: t } = await get(targetUrl, { host: p.host, port: p.port });
      console.log(`${p.host}:${p.port} => ${status}, ${t.slice(0, 200)}`);
    } catch (e) { console.log(`${p.host}:${p.port} 失败: ${e.message}`); }
  }
})();
