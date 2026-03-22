import Foundation
#if canImport(FoundationNetworking)
import FoundationNetworking
#endif

// 代理隧道验证信息
// 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
// 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
let proxyUser = "隧道代理订单号"
let proxyPass = "密码"

// 要访问的目标页面
let targetUrl = URL(string: "http://42.194.246.108:9444/ip")!

// 代理服务器
let proxyHost = "dyn.horocn.com"
let proxyPort = 50000

let semaphore = DispatchSemaphore(value: 0)

var config = URLSessionConfiguration.default
config.timeoutIntervalForRequest = 10
config.connectionProxyDictionary = [
    kCFNetworkProxiesHTTPEnable: true,
    kCFNetworkProxiesHTTPProxy: proxyHost,
    kCFNetworkProxiesHTTPPort: proxyPort,
    // 代理认证通过 Proxy-Authorization 头实现
]

// 设置代理认证头
let credentials = "\(proxyUser):\(proxyPass)"
let base64Credentials = Data(credentials.utf8).base64EncodedString()

var request = URLRequest(url: targetUrl)
request.setValue("Basic \(base64Credentials)", forHTTPHeaderField: "Proxy-Authorization")

let session = URLSession(configuration: config)
let task = session.dataTask(with: request) { data, response, error in
    if let error = error {
        print("请求失败: \(error.localizedDescription)")
    } else if let data = data {
        let text = String(data: data, encoding: .utf8) ?? ""
        print(text)
    }
    semaphore.signal()
}
task.resume()
semaphore.wait()
