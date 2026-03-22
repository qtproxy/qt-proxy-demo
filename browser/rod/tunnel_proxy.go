package main

import (
	"fmt"

	"github.com/go-rod/rod"
)

// 代理隧道验证信息
// 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
// 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
var proxyUser = "隧道代理订单号"
var proxyPass = "密码"

// 要访问的目标页面
var targetUrlRod = "http://42.194.246.108:9444/ip"

// 代理服务器
var proxyHost = "dyn.horocn.com"
var proxyPort = "50000"

func main() {
	// 代理服务器地址（带认证）
	proxyServer := fmt.Sprintf("http://%s:%s@%s:%s", proxyUser, proxyPass, proxyHost, proxyPort)

	browser := rod.New().Proxy(proxyServer).MustConnect()
	defer browser.Close()

	page := browser.MustPage(targetUrlRod)
	html := page.MustHTML()
	if len(html) > 200 {
		html = html[:200]
	}
	fmt.Println(html)
}
