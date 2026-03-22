program TunnelProxy;

{$APPTYPE CONSOLE}

uses
  System.SysUtils, IdHTTP;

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
  Http: TIdHTTP;

begin
  try
    Http := TIdHTTP.Create(nil);
    try
      Http.ProxyParams.ProxyServer := ProxyHost;
      Http.ProxyParams.ProxyPort := ProxyPort;
      Http.ProxyParams.ProxyUsername := ProxyUser;
      Http.ProxyParams.ProxyPassword := ProxyPass;
      Http.ConnectTimeout := 10000;
      Http.ReadTimeout := 10000;

      Writeln(Http.Get(TargetUrl));
    finally
      Http.Free;
    end;
  except
    on E: Exception do
      Writeln('请求失败: ', E.Message);
  end;
end.
