import Foundation
#if canImport(FoundationNetworking)
import FoundationNetworking
#endif

// ============================================================
// 重要：apiUrl 是唯一需要修改的变量！！！
// 这里获取 apiUrl：https://proxy.horocn.com/tools/api-doc
// 注意：请确保 API 链接中包含 format=json 参数
// ============================================================
let apiUrl = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx"

func ensureFormatJson(_ urlString: String) -> String {
    guard var components = URLComponents(string: urlString) else { return urlString }
    let items = components.queryItems ?? []
    if items.contains(where: { $0.name == "format" && $0.value == "json" }) {
        return urlString
    }
    var newItems = items.filter { $0.name != "format" }
    newItems.append(URLQueryItem(name: "format", value: "json"))
    components.queryItems = newItems
    print("API 链接中未包含 format=json 参数，已自动添加")
    return components.string ?? urlString
}

/// 同步发送 HTTP 请求
func httpGet(url: URL, proxyHost: String? = nil, proxyPort: Int? = nil) -> (Data?, URLResponse?, Error?) {
    let semaphore = DispatchSemaphore(value: 0)
    var resultData: Data?
    var resultResponse: URLResponse?
    var resultError: Error?

    var config = URLSessionConfiguration.default
    config.timeoutIntervalForRequest = 10

    if let host = proxyHost, let port = proxyPort {
        config.connectionProxyDictionary = [
            kCFNetworkProxiesHTTPEnable: true,
            kCFNetworkProxiesHTTPProxy: host,
            kCFNetworkProxiesHTTPPort: port,
        ]
    }

    let session = URLSession(configuration: config)
    let task = session.dataTask(with: url) { data, response, error in
        resultData = data
        resultResponse = response
        resultError = error
        semaphore.signal()
    }
    task.resume()
    semaphore.wait()
    return (resultData, resultResponse, resultError)
}

// 主逻辑
let finalUrl = ensureFormatJson(apiUrl)

guard let url = URL(string: finalUrl) else {
    print("无效的 URL")
    exit(1)
}

// 第一步：获取代理IP列表
let (data, _, error) = httpGet(url: url)
if let error = error {
    print("API 请求异常: \(error.localizedDescription)")
    exit(1)
}
guard let data = data else {
    print("API 请求异常: 无响应数据")
    exit(1)
}

guard let json = try? JSONSerialization.jsonObject(with: data) as? [String: Any] else {
    print("API 返回的不是有效的 JSON 数据")
    exit(1)
}

// 检查错误码
guard let code = json["code"] as? Int, code == 0 else {
    let errorCode = json["code"] ?? "未知"
    let msg = json["msg"] as? String ?? "未知错误"
    print("API 请求失败 [错误码: \(errorCode)]")
    print("   原因: \(msg)")
    if let dataField = json["data"] as? [String: Any], let tip = dataField["tip"] as? String, !tip.isEmpty {
        print("   建议: \(tip)")
    }
    exit(1)
}

guard let proxyList = json["data"] as? [[String: Any]] else {
    print("API 返回数据格式异常")
    exit(1)
}

print("本次提取到 \(proxyList.count) 个代理IP")

// 第二步：使用代理IP发送请求
let targetUrl = URL(string: "http://42.194.246.108:9444/ip")!

for proxyInfo in proxyList {
    guard let host = proxyInfo["host"] as? String else { continue }
    let port: Int
    if let p = proxyInfo["port"] as? Int {
        port = p
    } else if let p = proxyInfo["port"] as? String, let pi = Int(p) {
        port = pi
    } else {
        continue
    }

    let (resultData, resultResponse, resultError) = httpGet(url: targetUrl, proxyHost: host, proxyPort: port)
    if let error = resultError {
        print("代理 \(host):\(port) 请求失败: \(error.localizedDescription)")
        continue
    }
    let statusCode = (resultResponse as? HTTPURLResponse)?.statusCode ?? 0
    let text = String(data: resultData ?? Data(), encoding: .utf8) ?? ""
    let displayText = String(text.prefix(200))
    print("代理 \(host):\(port) => 状态码: \(statusCode), 响应: \(displayText)")
}
