const http = require('http');
const https = require('https');
const url = require('url');

// ============================================================
// 重要：apiUrl 是唯一需要修改的变量！！！
// 这里获取 apiUrl：https://proxy.horocn.com/tools/api-doc
// 注意：请确保 API 链接中包含 format=json 参数
// ============================================================
const apiUrl = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx";

function ensureFormatJson(urlStr) {
    const parsed = new URL(urlStr);
    if (parsed.searchParams.get("format") === "json") {
        return urlStr;
    }
    parsed.searchParams.set("format", "json");
    console.log("API 链接中未包含 format=json 参数，已自动添加");
    return parsed.toString();
}

/** 发送 HTTP/HTTPS GET 请求 */
function httpGet(urlStr, proxyHost, proxyPort) {
    return new Promise((resolve, reject) => {
        const parsed = new URL(urlStr);

        if (proxyHost && proxyPort) {
            // 通过代理发送请求
            const options = {
                host: proxyHost,
                port: proxyPort,
                path: urlStr,
                method: 'GET',
                timeout: 10000,
            };
            const req = http.request(options, (res) => {
                let data = '';
                res.on('data', chunk => data += chunk);
                res.on('end', () => resolve({ statusCode: res.statusCode, body: data }));
            });
            req.on('error', reject);
            req.on('timeout', () => { req.destroy(); reject(new Error('请求超时')); });
            req.end();
        } else {
            // 直接发送请求
            const client = parsed.protocol === 'https:' ? https : http;
            const req = client.get(urlStr, { timeout: 10000 }, (res) => {
                let data = '';
                res.on('data', chunk => data += chunk);
                res.on('end', () => resolve({ statusCode: res.statusCode, body: data }));
            });
            req.on('error', reject);
            req.on('timeout', () => { req.destroy(); reject(new Error('请求超时')); });
        }
    });
}

async function main() {
    const finalUrl = ensureFormatJson(apiUrl);

    // 第一步：获取代理IP列表
    let data;
    try {
        const response = await httpGet(finalUrl);
        data = JSON.parse(response.body);
    } catch (e) {
        console.log(`API 请求异常: ${e.message}`);
        process.exit(1);
    }

    // 检查错误码
    if (data.code !== 0) {
        const dataField = data.data || {};
        const tip = typeof dataField === 'object' ? (dataField.tip || "") : "";
        console.log(`API 请求失败 [错误码: ${data.code}]`);
        console.log(`   原因: ${data.msg || "未知错误"}`);
        if (tip) console.log(`   建议: ${tip}`);
        process.exit(1);
    }

    const proxyList = data.data;
    if (!Array.isArray(proxyList)) {
        console.log(`API 返回数据格式异常，期望列表，实际: ${typeof proxyList}`);
        process.exit(1);
    }

    console.log(`本次提取到 ${proxyList.length} 个代理IP`);

    // 第二步：使用代理IP发送请求
    const targetUrl = "http://42.194.246.108:9444/ip";

    for (const proxyInfo of proxyList) {
        const host = proxyInfo.host;
        const port = proxyInfo.port;
        try {
            const result = await httpGet(targetUrl, host, port);
            const text = result.body.substring(0, 200);
            console.log(`代理 ${host}:${port} => 状态码: ${result.statusCode}, 响应: ${text}`);
        } catch (e) {
            console.log(`代理 ${host}:${port} 请求失败: ${e.message}`);
        }
    }
}

main();
