use reqwest::Proxy;
use std::process;
use url::form_urlencoded;

// 代理隧道验证信息
// 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
// 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
const PROXY_USER: &str = "隧道代理订单号";
const PROXY_PASS: &str = "密码";

// 要访问的目标页面
const TARGET_URL: &str = "http://42.194.246.108:9444/ip";

// 代理服务器
const PROXY_HOST: &str = "dyn.horocn.com";
const PROXY_PORT: u16 = 50000;

#[tokio::main]
async fn main() {
    let encoded_user: String = form_urlencoded::byte_serialize(PROXY_USER.as_bytes()).collect();
    let encoded_pass: String = form_urlencoded::byte_serialize(PROXY_PASS.as_bytes()).collect();
    let proxy_url = format!(
        "http://{}:{}@{}:{}",
        encoded_user, encoded_pass, PROXY_HOST, PROXY_PORT
    );

    let client = match reqwest::Client::builder()
        .proxy(Proxy::all(&proxy_url).unwrap())
        .timeout(std::time::Duration::from_secs(10))
        .build()
    {
        Ok(c) => c,
        Err(e) => {
            println!("请求失败: {}", e);
            process::exit(1);
        }
    };

    match client.get(TARGET_URL).send().await {
        Ok(resp) => {
            let text = resp.text().await.unwrap_or_default();
            println!("{}", text);
        }
        Err(e) => {
            println!("请求失败: {}", e);
        }
    }
}
