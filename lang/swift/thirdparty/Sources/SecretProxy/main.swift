import Foundation
import Alamofire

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

/// 创建带代理的 Alamofire Session
func createProxySession(host: String, port: Int, user: String? = nil, pass: String? = nil) -> Session {
    let config = URLSessionConfiguration.default
    config.timeoutIntervalForRequest = 10
    var proxyDict: [AnyHashable: Any] = [
        kCFNetworkProxiesHTTPEnable: true,
        kCFNetworkProxiesHTTPProxy: host,
        kCFNetworkProxiesHTTPPort: port,
    ]
    if let user = user, let pass = pass {
        // 代理认证
        _ = proxyDict  // 通过 URLCredential 处理
    }
    config.connectionProxyDictionary = proxyDict
    return Session(configuration: config)
}

let semaphore = DispatchSemaphore(value: 0)

let finalUrl = ensureFormatJson(apiUrl)

// 第一步：获取代理IP列表
AF.request(finalUrl, method: .get).validate().responseData { response in
    switch response.result {
    case .success(let data):
        guard let json = try? JSONSerialization.jsonObject(with: data) as? [String: Any] else {
            print("API 返回的不是有效的 JSON 数据")
            semaphore.signal()
            return
        }

        guard let code = json["code"] as? Int, code == 0 else {
            let errorCode = json["code"] ?? "未知"
            let msg = json["msg"] as? String ?? "未知错误"
            print("API 请求失败 [错误码: \(errorCode)]")
            print("   原因: \(msg)")
            semaphore.signal()
            return
        }

        guard let proxyList = json["data"] as? [[String: Any]] else {
            print("API 返回数据格式异常")
            semaphore.signal()
            return
        }

        print("本次提取到 \(proxyList.count) 个代理IP")

        // 第二步：使用代理IP发送请求
        let targetUrl = "http://42.194.246.108:9444/ip"
        let group = DispatchGroup()

        for proxyInfo in proxyList {
            guard let host = proxyInfo["host"] as? String else { continue }
            let port: Int
            if let p = proxyInfo["port"] as? Int { port = p }
            else if let p = proxyInfo["port"] as? String, let pi = Int(p) { port = pi }
            else { continue }

            group.enter()
            let session = createProxySession(host: host, port: port)
            session.request(targetUrl, method: .get).validate().responseString { result in
                switch result.result {
                case .success(let text):
                    let statusCode = result.response?.statusCode ?? 0
                    let displayText = String(text.prefix(200))
                    print("代理 \(host):\(port) => 状态码: \(statusCode), 响应: \(displayText)")
                case .failure(let error):
                    print("代理 \(host):\(port) 请求失败: \(error.localizedDescription)")
                }
                group.leave()
            }
        }

        group.notify(queue: .main) {
            semaphore.signal()
        }

    case .failure(let error):
        print("API 请求异常: \(error.localizedDescription)")
        semaphore.signal()
    }
}

semaphore.wait()
