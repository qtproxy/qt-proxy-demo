package main

import (
	"fmt"
	"io"
	"net/http"
	"net/url"
	"os"
	"time"
)

// 代理隧道验证信息
// 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
// 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
var proxyUser = "隧道代理订单号"
var proxyPass = "密码"

// 要访问的目标页面
var targetURL = "http://42.194.246.108:9444/ip"

// 代理服务器
var proxyHost = "dyn.horocn.com"
var proxyPort = "50000"

func main() {
	proxyURL, err := url.Parse(fmt.Sprintf("http://%s:%s@%s:%s",
		url.QueryEscape(proxyUser), url.QueryEscape(proxyPass),
		proxyHost, proxyPort))
	if err != nil {
		fmt.Printf("代理 URL 解析失败: %v\n", err)
		os.Exit(1)
	}

	client := &http.Client{
		Timeout: 10 * time.Second,
		Transport: &http.Transport{
			Proxy: http.ProxyURL(proxyURL),
		},
	}

	resp, err := client.Get(targetURL)
	if err != nil {
		fmt.Printf("请求失败: %v\n", err)
		os.Exit(1)
	}
	defer resp.Body.Close()

	body, _ := io.ReadAll(resp.Body)
	fmt.Println(string(body))
}
