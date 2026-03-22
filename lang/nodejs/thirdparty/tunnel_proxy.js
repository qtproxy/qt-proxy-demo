const axios = require('axios');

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

async function main() {
    try {
        const response = await axios.get(targetUrl, {
            timeout: 10000,
            proxy: {
                host: proxyHost,
                port: proxyPort,
                auth: {
                    username: proxyUser,
                    password: proxyPass,
                },
            },
        });
        console.log(response.data);
    } catch (e) {
        console.log(`请求失败: ${e.message}`);
    }
}

main();
