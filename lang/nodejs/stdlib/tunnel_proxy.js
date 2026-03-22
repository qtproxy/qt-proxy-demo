const http = require('http');

// 代理隧道验证信息
// 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
// 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
const proxyUser = "隧道代理订单号";
const proxyPass = "密码";

// 要访问的目标页面
const targetUrl = "http://42.194.246.108:9444/ip";

// 代理服务器
const proxyHost = "dyn.horocn.com";
const proxyPort = 50000;

// 构造带认证的代理请求
const auth = Buffer.from(`${proxyUser}:${proxyPass}`).toString('base64');

const options = {
    host: proxyHost,
    port: proxyPort,
    path: targetUrl,
    method: 'GET',
    timeout: 10000,
    headers: {
        'Proxy-Authorization': `Basic ${auth}`,
    },
};

const req = http.request(options, (res) => {
    let data = '';
    res.on('data', chunk => data += chunk);
    res.on('end', () => console.log(data));
});

req.on('error', (e) => {
    console.log(`请求失败: ${e.message}`);
});

req.on('timeout', () => {
    req.destroy();
    console.log('请求失败: 请求超时');
});

req.end();
