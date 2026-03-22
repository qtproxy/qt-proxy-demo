using System;
using System.Net;
using System.Net.Http;

// 代理隧道验证信息
// 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
// 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
string proxyUser = "隧道代理订单号";
string proxyPass = "密码";

// 要访问的目标页面
string targetUrl = "http://42.194.246.108:9444/ip";

// 代理服务器
string proxyHost = "dyn.horocn.com";
int proxyPort = 50000;

try
{
    var proxy = new WebProxy(proxyHost, proxyPort)
    {
        Credentials = new NetworkCredential(proxyUser, proxyPass)
    };
    var handler = new HttpClientHandler { Proxy = proxy, UseProxy = true };
    using var client = new HttpClient(handler) { Timeout = TimeSpan.FromSeconds(10) };
    string response = await client.GetStringAsync(targetUrl);
    Console.WriteLine(response);
}
catch (Exception ex)
{
    Console.WriteLine($"请求失败: {ex.Message}");
}
