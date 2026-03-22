Imports System
Imports RestSharp

Module TunnelProxy
    Private proxyUser As String = "隧道代理订单号"
    Private proxyPass As String = "密码"
    Private targetUrl As String = "http://42.194.246.108:9444/ip"
    Private proxyHost As String = "dyn.horocn.com"
    Private proxyPort As Integer = 50000

    Async Function Main() As Task
        Try
            Dim options As New RestClientOptions() With {
                .Proxy = New System.Net.WebProxy(proxyHost, proxyPort) With {
                    .Credentials = New System.Net.NetworkCredential(proxyUser, proxyPass)
                },
                .MaxTimeout = 10000
            }
            Dim client As New RestClient(options)
            Dim request As New RestRequest(targetUrl)
            Dim response = Await client.GetAsync(request)
            Console.WriteLine(response.Content)
        Catch ex As Exception
            Console.WriteLine($"请求失败: {ex.Message}")
        End Try
    End Function
End Module
