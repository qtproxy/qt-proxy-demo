using System;
using System.Collections.Generic;
using System.Net;
using System.Net.Http;
using System.Text.Json;
using System.Web;

// ============================================================
// 重要：apiUrl 是唯一需要修改的变量！！！
// 这里获取 apiUrl：https://proxy.horocn.com/tools/api-doc
// 注意：请确保 API 链接中包含 format=json 参数
// ============================================================
string apiUrl = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx";

string EnsureFormatJson(string url)
{
    var uri = new Uri(url);
    var query = HttpUtility.ParseQueryString(uri.Query);
    if (query["format"] == "json") return url;
    query["format"] = "json";
    var builder = new UriBuilder(uri) { Query = query.ToString() };
    Console.WriteLine("API 链接中未包含 format=json 参数，已自动添加");
    return builder.ToString();
}

var finalUrl = EnsureFormatJson(apiUrl);

// 第一步：获取代理IP列表
using var client = new HttpClient { Timeout = TimeSpan.FromSeconds(10) };
string responseBody;
try
{
    responseBody = await client.GetStringAsync(finalUrl);
}
catch (Exception ex)
{
    Console.WriteLine($"API 请求异常: {ex.Message}");
    return;
}

JsonElement data;
try
{
    data = JsonSerializer.Deserialize<JsonElement>(responseBody);
}
catch
{
    Console.WriteLine("API 返回的不是有效的 JSON 数据");
    return;
}

// 检查错误码
int code = data.GetProperty("code").GetInt32();
if (code != 0)
{
    string msg = data.TryGetProperty("msg", out var msgProp) ? msgProp.GetString() ?? "未知错误" : "未知错误";
    string tip = "";
    if (data.TryGetProperty("data", out var dataField) && dataField.ValueKind == JsonValueKind.Object)
    {
        if (dataField.TryGetProperty("tip", out var tipProp))
            tip = tipProp.GetString() ?? "";
    }
    Console.WriteLine($"API 请求失败 [错误码: {code}]");
    Console.WriteLine($"   原因: {msg}");
    if (!string.IsNullOrEmpty(tip))
        Console.WriteLine($"   建议: {tip}");
    return;
}

var proxyList = data.GetProperty("data");
if (proxyList.ValueKind != JsonValueKind.Array)
{
    Console.WriteLine($"API 返回数据格式异常，期望列表，实际: {proxyList.ValueKind}");
    return;
}

Console.WriteLine($"本次提取到 {proxyList.GetArrayLength()} 个代理IP");

// 第二步：使用代理IP发送请求
string targetUrl = "http://42.194.246.108:9444/ip";

foreach (var proxyInfo in proxyList.EnumerateArray())
{
    string host = proxyInfo.GetProperty("host").GetString()!;
    int port = proxyInfo.GetProperty("port").GetInt32();
    try
    {
        var proxy = new WebProxy(host, port);
        var handler = new HttpClientHandler { Proxy = proxy, UseProxy = true };
        using var proxyClient = new HttpClient(handler) { Timeout = TimeSpan.FromSeconds(10) };
        var result = await proxyClient.GetAsync(targetUrl);
        string text = await result.Content.ReadAsStringAsync();
        if (text.Length > 200) text = text[..200];
        Console.WriteLine($"代理 {host}:{port} => 状态码: {(int)result.StatusCode}, 响应: {text}");
    }
    catch (Exception ex)
    {
        Console.WriteLine($"代理 {host}:{port} 请求失败: {ex.Message}");
    }
}
