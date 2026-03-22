using System;
using RestSharp;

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
    var options = new RestClientOptions
    {
        Proxy = new System.Net.WebProxy(proxyHost, proxyPort)
        {
            Credentials = new System.Net.NetworkCredential(proxyUser, proxyPass)
        },
        MaxTimeout = 10000,
    };
    var client = new RestClient(options);
    var request = new RestRequest(targetUrl);
    var response = await client.GetAsync(request);
    Console.WriteLine(response.Content);
}
catch (Exception ex)
{
    Console.WriteLine($"请求失败: {ex.Message}");
}
