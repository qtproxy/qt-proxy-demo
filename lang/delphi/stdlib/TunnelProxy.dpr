program TunnelProxy;

{$APPTYPE CONSOLE}

uses
  System.SysUtils, System.Net.HttpClient, System.Net.URLClient,
  System.NetEncoding;

{
  代理隧道验证信息
  请修改以下两个变量为你自己的隧道代理订单号和密码！！！
  在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
}
const
  ProxyUser = '隧道代理订单号';
  ProxyPass = '密码';
  TargetUrl = 'http://42.194.246.108:9444/ip';
  ProxyHost = 'dyn.horocn.com';
  ProxyPort = 50000;

var
  HttpClient: THTTPClient;
  Response: IHTTPResponse;

begin
  try
    HttpClient := THTTPClient.Create;
    try
      HttpClient.ProxySettings := TProxySettings.Create(ProxyHost, ProxyPort,
        ProxyUser, ProxyPass);
      HttpClient.ConnectionTimeout := 10000;
      HttpClient.ResponseTimeout := 10000;

      Response := HttpClient.Get(TargetUrl);
      Writeln(Response.ContentAsString);
    finally
      HttpClient.Free;
    end;
  except
    on E: Exception do
      Writeln('请求失败: ', E.Message);
  end;
end.
