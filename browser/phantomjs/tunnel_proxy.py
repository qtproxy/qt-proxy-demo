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

# PhantomJS 脚本
phantomjs_script = """
var page = require('webpage').create();
var system = require('system');

var proxyHost = system.args[1];
var proxyPort = system.args[2];
var proxyUser = system.args[3];
var proxyPass = system.args[4];
var targetUrl = system.args[5];

page.settings.proxy = proxyHost + ':' + proxyPort;
page.settings.proxyAuth = proxyUser + ':' + proxyPass;

page.open(targetUrl, function(status) {
    if (status === 'success') {
        console.log(page.content);
    } else {
        console.log('Page failed to load');
    }
    phantom.exit();
});
"""

import subprocess

result = subprocess.run(
    ["phantomjs", phantomjs_script, proxy_host, proxy_port, proxy_user, proxy_pass, target_url],
    capture_output=True,
    text=True
)
print(result.stdout)
