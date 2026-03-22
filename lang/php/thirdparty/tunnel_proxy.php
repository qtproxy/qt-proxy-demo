<?php
require_once __DIR__ . '/vendor/autoload.php';

use GuzzleHttp\Client;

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

$client = new Client([
    'timeout' => 10,
    'proxy' => "http://{$encodedUser}:{$encodedPass}@{$proxyHost}:{$proxyPort}",
]);

try {
    $response = $client->get($targetUrl);
    echo $response->getBody()->getContents() . "\n";
} catch (Exception $e) {
    echo "请求失败: " . $e->getMessage() . "\n";
}
