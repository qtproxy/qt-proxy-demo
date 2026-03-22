import Foundation
import Alamofire

// 代理隧道验证信息
// 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
// 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
let proxyUser = "隧道代理订单号"
let proxyPass = "密码"

// 要访问的目标页面
let targetUrl = "http://42.194.246.108:9444/ip"

// 代理服务器
let proxyHost = "dyn.horocn.com"
let proxyPort = 50000

let semaphore = DispatchSemaphore(value: 0)

// 创建带代理和认证的 Session
let config = URLSessionConfiguration.default
config.timeoutIntervalForRequest = 10
config.connectionProxyDictionary = [
    kCFNetworkProxiesHTTPEnable: true,
    kCFNetworkProxiesHTTPProxy: proxyHost,
    kCFNetworkProxiesHTTPPort: proxyPort,
]

let credentials = "\(proxyUser):\(proxyPass)"
let base64Credentials = Data(credentials.utf8).base64EncodedString()

let session = Session(configuration: config)
var request = URLRequest(url: URL(string: targetUrl)!)
request.setValue("Basic \(base64Credentials)", forHTTPHeaderField: "Proxy-Authorization")

session.request(request).validate().responseString { response in
    switch response.result {
    case .success(let text):
        print(text)
    case .failure(let error):
        print("请求失败: \(error.localizedDescription)")
    }
    semaphore.signal()
}

semaphore.wait()
