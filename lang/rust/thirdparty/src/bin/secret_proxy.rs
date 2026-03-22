use reqwest::Proxy;
use serde_json::Value;
use std::process;
use url::Url;

// ============================================================
// 重要：API_URL 是唯一需要修改的变量！！！
// 这里获取 API_URL：https://proxy.horocn.com/tools/api-doc
// 注意：请确保 API 链接中包含 format=json 参数
// ============================================================
const API_URL: &str = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx";

/// 确保 URL 中包含 format=json 参数
fn ensure_format_json(url_str: &str) -> String {
    let mut url = Url::parse(url_str).expect("无效的 URL");
    let has_format_json = url
        .query_pairs()
        .any(|(k, v)| k == "format" && v == "json");
    if has_format_json {
        return url_str.to_string();
    }
    url.query_pairs_mut().append_pair("format", "json");
    println!("API 链接中未包含 format=json 参数，已自动添加");
    url.to_string()
}

#[tokio::main]
async fn main() {
    let url = ensure_format_json(API_URL);

    // 第一步：获取代理IP列表
    let client = reqwest::Client::builder()
        .timeout(std::time::Duration::from_secs(10))
        .build()
        .unwrap();

    let data: Value = match client.get(&url).send().await {
        Ok(resp) => match resp.json().await {
            Ok(json) => json,
            Err(_) => {
                println!("API 返回的不是有效的 JSON 数据");
                process::exit(1);
            }
        },
        Err(e) => {
            println!("API 请求异常: {}", e);
            process::exit(1);
        }
    };

    // 检查错误码
    let code = data["code"].as_i64().unwrap_or(-1);
    if code != 0 {
        let msg = data["msg"].as_str().unwrap_or("未知错误");
        let tip = data["data"]["tip"].as_str().unwrap_or("");
        println!("API 请求失败 [错误码: {}]", code);
        println!("   原因: {}", msg);
        if !tip.is_empty() {
            println!("   建议: {}", tip);
        }
        process::exit(1);
    }

    let proxy_list = match data["data"].as_array() {
        Some(list) => list,
        None => {
            println!("API 返回数据格式异常");
            process::exit(1);
        }
    };

    println!("本次提取到 {} 个代理IP", proxy_list.len());

    // 第二步：使用代理IP发送请求
    let target_url = "http://42.194.246.108:9444/ip";

    for proxy_info in proxy_list {
        let host = proxy_info["host"].as_str().unwrap_or("");
        let port = proxy_info["port"].as_u64().unwrap_or(0);
        let proxy_url = format!("http://{}:{}", host, port);

        match reqwest::Client::builder()
            .proxy(Proxy::all(&proxy_url).unwrap())
            .timeout(std::time::Duration::from_secs(10))
            .build()
        {
            Ok(proxy_client) => match proxy_client.get(target_url).send().await {
                Ok(result) => {
                    let status = result.status().as_u16();
                    let text = result.text().await.unwrap_or_default();
                    let display_text = if text.len() > 200 { &text[..200] } else { &text };
                    println!(
                        "代理 {}:{} => 状态码: {}, 响应: {}",
                        host, port, status, display_text
                    );
                }
                Err(e) => println!("代理 {}:{} 请求失败: {}", host, port, e),
            },
            Err(e) => println!("代理 {}:{} 请求失败: {}", host, port, e),
        }
    }
}
