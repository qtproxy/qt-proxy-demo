package com.example.proxy;

import com.google.gson.Gson;
import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import okhttp3.OkHttpClient;
import okhttp3.Request;
import okhttp3.Response;

import java.net.InetSocketAddress;
import java.net.Proxy;
import java.net.URI;
import java.util.concurrent.TimeUnit;

/**
 * 通过API获取代理IP列表，使用代理发送请求（OkHttp + Gson 版本）
 */
public class SecretProxy {

    // ============================================================
    // 重要：apiUrl 是唯一需要修改的变量！！！
    // 这里获取 apiUrl：https://proxy.horocn.com/tools/api-doc
    // 注意：请确保 API 链接中包含 format=json 参数
    // ============================================================
    private static String apiUrl = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx";

    public static void main(String[] args) {
        String url = ensureFormatJson(apiUrl);
        Gson gson = new Gson();

        // 第一步：获取代理IP列表
        OkHttpClient client = new OkHttpClient.Builder()
                .connectTimeout(10, TimeUnit.SECONDS)
                .readTimeout(10, TimeUnit.SECONDS)
                .build();

        JsonObject data;
        try {
            Request request = new Request.Builder().url(url).get().build();
            try (Response response = client.newCall(request).execute()) {
                String body = response.body().string();
                data = gson.fromJson(body, JsonObject.class);
            }
        } catch (Exception e) {
            System.out.println("API 请求异常: " + e.getMessage());
            System.exit(1);
            return;
        }

        // 检查错误码
        int code = data.get("code").getAsInt();
        if (code != 0) {
            String msg = data.has("msg") ? data.get("msg").getAsString() : "未知错误";
            JsonElement dataField = data.get("data");
            String tip = "";
            if (dataField != null && dataField.isJsonObject()) {
                JsonObject df = dataField.getAsJsonObject();
                if (df.has("tip")) {
                    tip = df.get("tip").getAsString();
                }
            }
            System.out.println("API 请求失败 [错误码: " + code + "]");
            System.out.println("   原因: " + msg);
            if (!tip.isEmpty()) {
                System.out.println("   建议: " + tip);
            }
            System.exit(1);
            return;
        }

        JsonArray proxyList = data.getAsJsonArray("data");
        System.out.println("本次提取到 " + proxyList.size() + " 个代理IP");

        // 第二步：使用代理IP发送请求
        String targetUrl = "http://42.194.246.108:9444/ip";

        for (JsonElement element : proxyList) {
            JsonObject proxyInfo = element.getAsJsonObject();
            String host = proxyInfo.get("host").getAsString();
            int port = proxyInfo.get("port").getAsInt();

            try {
                Proxy proxy = new Proxy(Proxy.Type.HTTP, new InetSocketAddress(host, port));
                OkHttpClient proxyClient = new OkHttpClient.Builder()
                        .proxy(proxy)
                        .connectTimeout(10, TimeUnit.SECONDS)
                        .readTimeout(10, TimeUnit.SECONDS)
                        .build();

                Request req = new Request.Builder().url(targetUrl).get().build();
                try (Response result = proxyClient.newCall(req).execute()) {
                    String text = result.body().string();
                    if (text.length() > 200) text = text.substring(0, 200);
                    System.out.println("代理 " + host + ":" + port + " => 状态码: " + result.code() + ", 响应: " + text);
                }
            } catch (Exception e) {
                System.out.println("代理 " + host + ":" + port + " 请求失败: " + e.getMessage());
            }
        }
    }

    /** 确保 URL 中包含 format=json 参数 */
    private static String ensureFormatJson(String url) {
        if (url.contains("format=json")) {
            return url;
        }
        String separator = url.contains("?") ? "&" : "?";
        System.out.println("API 链接中未包含 format=json 参数，已自动添加");
        return url + separator + "format=json";
    }
}
