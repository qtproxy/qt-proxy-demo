<?php
require_once __DIR__ . '/vendor/autoload.php';

use GuzzleHttp\Client;

// ============================================================
// 重要：$apiUrl 是唯一需要修改的变量！！！
// 这里获取 $apiUrl：https://proxy.horocn.com/tools/api-doc
// 注意：请确保 API 链接中包含 format=json 参数
// ============================================================
$apiUrl = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx";

function ensureFormatJson($url) {
    $parsed = parse_url($url);
    parse_str($parsed['query'] ?? '', $params);
    if (isset($params['format']) && $params['format'] === 'json') {
        return $url;
    }
    $params['format'] = 'json';
    $parsed['query'] = http_build_query($params);
    echo "API 链接中未包含 format=json 参数，已自动添加\n";
    $scheme = $parsed['scheme'] ?? 'https';
    $host = $parsed['host'] ?? '';
    $path = $parsed['path'] ?? '';
    $query = $parsed['query'] ?? '';
    return "{$scheme}://{$host}{$path}?{$query}";
}

$url = ensureFormatJson($apiUrl);

// 第一步：获取代理IP列表
$client = new Client(['timeout' => 10]);
try {
    $response = $client->get($url);
    $data = json_decode($response->getBody()->getContents(), true);
} catch (Exception $e) {
    echo "API 请求异常: " . $e->getMessage() . "\n";
    exit(1);
}

if ($data === null) {
    echo "API 返回的不是有效的 JSON 数据\n";
    exit(1);
}

// 检查错误码
if ($data['code'] !== 0) {
    $dataField = $data['data'] ?? [];
    $tip = is_array($dataField) ? ($dataField['tip'] ?? '') : '';
    echo "API 请求失败 [错误码: {$data['code']}]\n";
    echo "   原因: " . ($data['msg'] ?? '未知错误') . "\n";
    if ($tip) {
        echo "   建议: {$tip}\n";
    }
    exit(1);
}

$proxyList = $data['data'];
if (!is_array($proxyList)) {
    echo "API 返回数据格式异常，期望列表，实际: " . gettype($proxyList) . "\n";
    exit(1);
}

echo "本次提取到 " . count($proxyList) . " 个代理IP\n";

// 第二步：使用代理IP发送请求
$targetUrl = "http://42.194.246.108:9444/ip";

foreach ($proxyList as $proxyInfo) {
    $host = $proxyInfo['host'];
    $port = $proxyInfo['port'];
    try {
        $proxyClient = new Client([
            'timeout' => 10,
            'proxy' => "http://{$host}:{$port}",
        ]);
        $result = $proxyClient->get($targetUrl);
        $text = substr($result->getBody()->getContents(), 0, 200);
        echo "代理 {$host}:{$port} => 状态码: {$result->getStatusCode()}, 响应: {$text}\n";
    } catch (Exception $e) {
        echo "代理 {$host}:{$port} 请求失败: " . $e->getMessage() . "\n";
    }
}
