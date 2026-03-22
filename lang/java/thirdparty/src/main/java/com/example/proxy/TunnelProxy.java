package com.example.proxy;

import okhttp3.Authenticator;
import okhttp3.Credentials;
import okhttp3.OkHttpClient;
import okhttp3.Request;
import okhttp3.Response;
import okhttp3.Route;

import java.net.InetSocketAddress;
import java.net.Proxy;
import java.util.concurrent.TimeUnit;

/**
 * 使用隧道代理发送请求（OkHttp 版本）
 */
public class TunnelProxy {

    // 代理隧道验证信息
    // 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
    // 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
    private static final String PROXY_USER = "隧道代理订单号";
    private static final String PROXY_PASS = "密码";

    // 要访问的目标页面
    private static final String TARGET_URL = "http://42.194.246.108:9444/ip";

    // 代理服务器
    private static final String PROXY_HOST = "dyn.horocn.com";
    private static final int PROXY_PORT = 50000;

    public static void main(String[] args) {
        try {
            Proxy proxy = new Proxy(Proxy.Type.HTTP, new InetSocketAddress(PROXY_HOST, PROXY_PORT));

            // 设置代理认证
            Authenticator proxyAuthenticator = (Route route, Response response) -> {
                if (response.request().header("Proxy-Authorization") != null) {
                    return null;
                }
                String credential = Credentials.basic(PROXY_USER, PROXY_PASS);
                return response.request().newBuilder()
                        .header("Proxy-Authorization", credential)
                        .build();
            };

            OkHttpClient client = new OkHttpClient.Builder()
                    .proxy(proxy)
                    .proxyAuthenticator(proxyAuthenticator)
                    .connectTimeout(10, TimeUnit.SECONDS)
                    .readTimeout(10, TimeUnit.SECONDS)
                    .build();

            Request request = new Request.Builder().url(TARGET_URL).get().build();
            try (Response response = client.newCall(request).execute()) {
                System.out.println(response.body().string());
            }
        } catch (Exception e) {
            System.out.println("请求失败: " + e.getMessage());
        }
    }
}
