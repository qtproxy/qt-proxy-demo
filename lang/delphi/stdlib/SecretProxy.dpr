program SecretProxy;

{$APPTYPE CONSOLE}

uses
  System.SysUtils, System.Classes, System.JSON,
  System.Net.HttpClient, System.Net.URLClient,
  System.NetEncoding;

{
  ============================================================
  重要：ApiUrl 是唯一需要修改的变量！！！
  这里获取 ApiUrl：https://proxy.horocn.com/tools/api-doc
  注意：请确保 API 链接中包含 format=json 参数
  ============================================================
}
const
  ApiUrl = 'https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx';
  TargetUrl = 'http://42.194.246.108:9444/ip';

var
  HttpClient: THTTPClient;
  Response: IHTTPResponse;
  JsonData: TJSONObject;
  ProxyList: TJSONArray;
  ProxyInfo: TJSONObject;
  Host: string;
  Port: Integer;
  I: Integer;
  ProxyClient: THTTPClient;
  ProxyResponse: IHTTPResponse;
  Text: string;

begin
  try
    { 第一步：获取代理IP列表 }
    HttpClient := THTTPClient.Create;
    try
      HttpClient.ConnectionTimeout := 10000;
      HttpClient.ResponseTimeout := 10000;
      Response := HttpClient.Get(ApiUrl);
    except
      on E: Exception do
      begin
        Writeln('API 请求异常: ', E.Message);
        Exit;
      end;
    end;

    try
      JsonData := TJSONObject.ParseJSONValue(Response.ContentAsString) as TJSONObject;
    except
      Writeln('API 返回的不是有效的 JSON 数据');
      Exit;
    end;

    if JsonData = nil then
    begin
      Writeln('API 返回的不是有效的 JSON 数据');
      Exit;
    end;

    try
      { 检查错误码 }
      if JsonData.GetValue<Integer>('code') <> 0 then
      begin
        Writeln('API 请求失败 [错误码: ', JsonData.GetValue<Integer>('code'), ']');
        Writeln('   原因: ', JsonData.GetValue<string>('msg', '未知错误'));
        Exit;
      end;

      ProxyList := JsonData.GetValue<TJSONArray>('data');
      if ProxyList = nil then
      begin
        Writeln('API 返回数据格式异常');
        Exit;
      end;

      Writeln('本次提取到 ', ProxyList.Count, ' 个代理IP');

      { 第二步：使用代理IP发送请求 }
      for I := 0 to ProxyList.Count - 1 do
      begin
        ProxyInfo := ProxyList.Items[I] as TJSONObject;
        Host := ProxyInfo.GetValue<string>('host');
        Port := ProxyInfo.GetValue<Integer>('port');

        ProxyClient := THTTPClient.Create;
        try
          ProxyClient.ProxySettings := TProxySettings.Create(Host, Port);
          ProxyClient.ConnectionTimeout := 10000;
          ProxyClient.ResponseTimeout := 10000;
          try
            ProxyResponse := ProxyClient.Get(TargetUrl);
            Text := ProxyResponse.ContentAsString;
            if Length(Text) > 200 then
              Text := Copy(Text, 1, 200);
            Writeln(Format('代理 %s:%d => 状态码: %d, 响应: %s',
              [Host, Port, ProxyResponse.StatusCode, Text]));
          except
            on E: Exception do
              Writeln(Format('代理 %s:%d 请求失败: %s', [Host, Port, E.Message]));
          end;
        finally
          ProxyClient.Free;
        end;
      end;
    finally
      JsonData.Free;
    end;
    HttpClient.Free;
  except
    on E: Exception do
      Writeln('程序异常: ', E.Message);
  end;
end.
