package main

import (
	"context"
	"fmt"

	"github.com/chromedp/chromedp"
)

// 代理隧道验证信息
// 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
// 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
var proxyUser = "隧道代理订单号"
var proxyPass = "密码"

// 要访问的目标页面
var targetUrl = "http://42.194.246.108:9444/ip"

// 代理服务器
var proxyHost = "dyn.horocn.com"
var proxyPort = "50000"

func main() {
	// 代理服务器地址（带认证）
	proxyServer := fmt.Sprintf("http://%s:%s@%s:%s", proxyUser, proxyPass, proxyHost, proxyPort)

	ctx, cancel := context.WithCancel(context.Background())
	defer cancel()

	// 设置代理
	opts := append(chromedp.DefaultExecAllocatorOptions[:],
		chromedp.Proxy(proxyServer),
	)
	allocCtx, cancel := chromedp.NewExecAllocator(ctx, opts...)
	defer cancel()

	browserCtx, cancel := chromedp.NewContext(allocCtx)
	defer cancel()

	var html string
	err := chromedp.Run(browserCtx,
		chromedp.Navigate(targetUrl),
		chromedp.OuterHTML("html", &html),
	)
	if err != nil {
		fmt.Printf("请求失败: %v\n", err)
		return
	}

	fmt.Println(html[:min(len(html), 200)])
}
