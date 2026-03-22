Imports System
Imports System.Net
Imports System.Net.Http

Module TunnelProxy
    ' 代理隧道验证信息
    ' 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
    ' 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
    Private proxyUser As String = "隧道代理订单号"
    Private proxyPass As String = "密码"

    ' 要访问的目标页面
    Private targetUrl As String = "http://42.194.246.108:9444/ip"

    ' 代理服务器
    Private proxyHost As String = "dyn.horocn.com"
    Private proxyPort As Integer = 50000

    Async Function Main() As Task
        Try
            Dim proxy As New WebProxy(proxyHost, proxyPort) With {
                .Credentials = New NetworkCredential(proxyUser, proxyPass)
            }
            Dim handler As New HttpClientHandler() With {.Proxy = proxy, .UseProxy = True}
            Using client As New HttpClient(handler)
                client.Timeout = TimeSpan.FromSeconds(10)
                Dim response = Await client.GetStringAsync(targetUrl)
                Console.WriteLine(response)
            End Using
        Catch ex As Exception
            Console.WriteLine($"请求失败: {ex.Message}")
        End Try
    End Function
End Module
