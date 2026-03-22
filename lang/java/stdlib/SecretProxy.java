import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.net.InetSocketAddress;
import java.net.Proxy;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * 通过API获取代理IP列表，使用代理发送请求（Java 标准库版本）
 * 需要 Java 11+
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

        // 第一步：获取代理IP列表
        String responseBody;
        try {
            HttpClient client = HttpClient.newBuilder()
                    .connectTimeout(Duration.ofSeconds(10))
                    .build();
            HttpRequest request = HttpRequest.newBuilder()
                    .uri(URI.create(url))
                    .timeout(Duration.ofSeconds(10))
                    .GET()
                    .build();
            HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
            responseBody = response.body();
        } catch (Exception e) {
            System.out.println("API 请求异常: " + e.getMessage());
            System.exit(1);
            return;
        }

        // 简单的 JSON 解析（不依赖第三方库）
        int code = getJsonInt(responseBody, "code", -1);
        if (code != 0) {
            String msg = getJsonString(responseBody, "msg", "未知错误");
            System.out.println("API 请求失败 [错误码: " + code + "]");
            System.out.println("   原因: " + msg);
            System.exit(1);
            return;
        }

        // 提取代理列表
        List<String[]> proxyList = extractProxyList(responseBody);
        System.out.println("本次提取到 " + proxyList.size() + " 个代理IP");

        // 第二步：使用代理IP发送请求
        String targetUrl = "http://42.194.246.108:9444/ip";

        for (String[] proxy : proxyList) {
            String host = proxy[0];
            int port = Integer.parseInt(proxy[1]);
            try {
                HttpClient proxyClient = HttpClient.newBuilder()
                        .proxy(java.net.ProxySelector.of(new InetSocketAddress(host, port)))
                        .connectTimeout(Duration.ofSeconds(10))
                        .build();
                HttpRequest req = HttpRequest.newBuilder()
                        .uri(URI.create(targetUrl))
                        .timeout(Duration.ofSeconds(10))
                        .GET()
                        .build();
                HttpResponse<String> result = proxyClient.send(req, HttpResponse.BodyHandlers.ofString());
                String text = result.body().length() > 200 ? result.body().substring(0, 200) : result.body();
                System.out.println("代理 " + host + ":" + port + " => 状态码: " + result.statusCode() + ", 响应: " + text);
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

    /** 简单 JSON 字符串值提取 */
    private static String getJsonString(String json, String key, String defaultValue) {
        Pattern p = Pattern.compile("\"" + key + "\"\\s*:\\s*\"([^\"]*?)\"");
        Matcher m = p.matcher(json);
        return m.find() ? m.group(1) : defaultValue;
    }

    /** 简单 JSON 整数值提取 */
    private static int getJsonInt(String json, String key, int defaultValue) {
        Pattern p = Pattern.compile("\"" + key + "\"\\s*:\\s*(-?\\d+)");
        Matcher m = p.matcher(json);
        return m.find() ? Integer.parseInt(m.group(1)) : defaultValue;
    }

    /** 从 JSON 响应中提取代理列表 [{host, port}, ...] */
    private static List<String[]> extractProxyList(String json) {
        List<String[]> list = new ArrayList<>();
        // 匹配 "host":"xxx" 和 "port":"xxx" 或 "port":xxx 的模式
        Pattern p = Pattern.compile("\\{[^}]*?\"host\"\\s*:\\s*\"([^\"]+)\"[^}]*?\"port\"\\s*:\\s*\"?(\\d+)\"?[^}]*?\\}");
        Matcher m = p.matcher(json);
        while (m.find()) {
            list.add(new String[]{m.group(1), m.group(2)});
        }
        return list;
    }
}
