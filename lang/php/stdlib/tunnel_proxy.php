<?php
// 代理隧道验证信息
// 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
// 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
$proxyUser = "隧道代理订单号";
$proxyPass = "密码";

// 要访问的目标页面
$targetUrl = "http://42.194.246.108:9444/ip";

// 代理服务器
$proxyHost = "dyn.horocn.com";
$proxyPort = "50000";

$encodedUser = urlencode($proxyUser);
$encodedPass = urlencode($proxyPass);
$proxyUrl = "http://{$encodedUser}:{$encodedPass}@{$proxyHost}:{$proxyPort}";

$context = stream_context_create([
    'http' => [
        'proxy' => "tcp://{$proxyHost}:{$proxyPort}",
        'request_fulluri' => true,
        'timeout' => 10,
        'header' => "Proxy-Authorization: Basic " . base64_encode("{$proxyUser}:{$proxyPass}"),
    ],
]);

$response = @file_get_contents($targetUrl, false, $context);
if ($response !== false) {
    echo $response . "\n";
} else {
    echo "请求失败\n";
}
