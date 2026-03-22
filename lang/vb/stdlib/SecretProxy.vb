Imports System
Imports System.Net
Imports System.Net.Http
Imports System.Text.Json
Imports System.Web

Module SecretProxy
    ' ============================================================
    ' 重要：apiUrl 是唯一需要修改的变量！！！
    ' 这里获取 apiUrl：https://proxy.horocn.com/tools/api-doc
    ' 注意：请确保 API 链接中包含 format=json 参数
    ' ============================================================
    Private apiUrl As String = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx"

    Function EnsureFormatJson(url As String) As String
        Dim uri As New Uri(url)
        Dim query = HttpUtility.ParseQueryString(uri.Query)
        If query("format") = "json" Then Return url
        query("format") = "json"
        Dim builder As New UriBuilder(uri) With {.Query = query.ToString()}
        Console.WriteLine("API 链接中未包含 format=json 参数，已自动添加")
        Return builder.ToString()
    End Function

    Async Function Main() As Task
        Dim finalUrl = EnsureFormatJson(apiUrl)

        ' 第一步：获取代理IP列表
        Dim client As New HttpClient()
        client.Timeout = TimeSpan.FromSeconds(10)
        Dim responseBody As String
        Try
            responseBody = Await client.GetStringAsync(finalUrl)
        Catch ex As Exception
            Console.WriteLine($"API 请求异常: {ex.Message}")
            Return
        End Try

        Dim data As JsonElement
        Try
            data = JsonSerializer.Deserialize(Of JsonElement)(responseBody)
        Catch
            Console.WriteLine("API 返回的不是有效的 JSON 数据")
            Return
        End Try

        ' 检查错误码
        Dim code = data.GetProperty("code").GetInt32()
        If code <> 0 Then
            Dim msg = "未知错误"
            Dim msgProp As JsonElement
            If data.TryGetProperty("msg", msgProp) Then msg = If(msgProp.GetString(), "未知错误")
            Console.WriteLine($"API 请求失败 [错误码: {code}]")
            Console.WriteLine($"   原因: {msg}")
            Return
        End If

        Dim proxyList = data.GetProperty("data")
        Console.WriteLine($"本次提取到 {proxyList.GetArrayLength()} 个代理IP")

        ' 第二步：使用代理IP发送请求
        Dim targetUrl = "http://42.194.246.108:9444/ip"

        For Each proxyInfo In proxyList.EnumerateArray()
            Dim host = proxyInfo.GetProperty("host").GetString()
            Dim port = proxyInfo.GetProperty("port").GetInt32()
            Try
                Dim proxy As New WebProxy(host, port)
                Dim handler As New HttpClientHandler() With {.Proxy = proxy, .UseProxy = True}
                Using proxyClient As New HttpClient(handler)
                    proxyClient.Timeout = TimeSpan.FromSeconds(10)
                    Dim result = Await proxyClient.GetAsync(targetUrl)
                    Dim text = Await result.Content.ReadAsStringAsync()
                    If text.Length > 200 Then text = text.Substring(0, 200)
                    Console.WriteLine($"代理 {host}:{port} => 状态码: {CInt(result.StatusCode)}, 响应: {text}")
                End Using
            Catch ex As Exception
                Console.WriteLine($"代理 {host}:{port} 请求失败: {ex.Message}")
            End Try
        Next
    End Function
End Module
