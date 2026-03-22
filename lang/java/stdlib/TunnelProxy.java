import java.net.Authenticator;
import java.net.InetSocketAddress;
import java.net.PasswordAuthentication;
import java.net.ProxySelector;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.time.Duration;

/**
 * 使用隧道代理发送请求（Java 标准库版本）
 * 需要 Java 11+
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
            // 设置代理认证
            Authenticator authenticator = new Authenticator() {
                @Override
                protected PasswordAuthentication getPasswordAuthentication() {
                    if (getRequestorType() != RequestorType.PROXY) {
                        return null;
                    }
                    return new PasswordAuthentication(PROXY_USER, PROXY_PASS.toCharArray());
                }
            };

            HttpClient client = HttpClient.newBuilder()
                    .proxy(ProxySelector.of(new InetSocketAddress(PROXY_HOST, PROXY_PORT)))
                    .authenticator(authenticator)
                    .connectTimeout(Duration.ofSeconds(10))
                    .build();

            HttpRequest request = HttpRequest.newBuilder()
                    .uri(URI.create(TARGET_URL))
                    .timeout(Duration.ofSeconds(10))
                    .GET()
                    .build();

            HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
            System.out.println(response.body());
        } catch (Exception e) {
            System.out.println("请求失败: " + e.getMessage());
        }
    }
}
