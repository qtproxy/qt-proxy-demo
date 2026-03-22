package main

import (
	"context"
	"encoding/json"
	"fmt"
	"io"
	"log"
	"net/http"
	"net/url"
	"os"
	"strings"
)

// ============================================================
// 重要：apiUrl 是唯一需要修改的变量！！！
// 这里获取 apiUrl：https://proxy.horocn.com/tools/api-doc
// 注意：请确保 API 链接中包含 format=json 参数
// ============================================================
var apiUrl = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx"

// 要访问的目标页面
var targetUrl = "http://42.194.246.108:9444/ip"

type ProxyResponse struct {
	Code int         `json:"code"`
	Msg  string      `json:"msg"`
	Data interface{} `json:"data"`
}

type ProxyInfo struct {
	Host string `json:"host"`
	Port int    `json:"port"`
}

func fetchProxies() ([]ProxyInfo, error) {
	resp, err := http.Get(apiUrl)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

	var proxyResp ProxyResponse
	if err := json.Unmarshal(body, &proxyResp); err != nil {
		return nil, err
	}

	if proxyResp.Code != 0 {
		return nil, fmt.Errorf("API error: %s", proxyResp.Msg)
	}

	data, ok := proxyResp.Data.([]interface{})
	if !ok {
		return nil, fmt.Errorf("invalid data format")
	}

	var proxies []ProxyInfo
	for _, p := range data {
		pMap, ok := p.(map[string]interface{})
		if !ok {
			continue
		}
		host, _ := pMap["host"].(string)
		port, _ := pMap["port"].(float64)
		proxies = append(proxies, ProxyInfo{Host: host, Port: int(port)})
	}

	return proxies, nil
}

func main() {
	proxies, err := fetchProxies()
	if err != nil {
		log.Fatalf("Failed to fetch proxies: %v", err)
	}

	fmt.Printf("本次提取到 %d 个代理IP\n", len(proxies))

	for _, proxy := range proxies {
		proxyServer := fmt.Sprintf("%s:%d", proxy.Host, proxy.Port)

		// 使用 chromedp
		ctx, cancel := context.WithCancel(context.Background())

		// 创建代理 URL
		proxyURL := url.URL{
			Scheme: "http",
			Host:   proxyServer,
		}

		// chromedp 示例代码
		// import "github.com/chromedp/chromedp"
		//
		// opts := append(chromedp.DefaultExecAllocatorOptions[:],
		// 	chromedp.Proxy(proxyURL.String()),
		// )
		// allocCtx, cancel := chromedp.NewExecAllocator(ctx, opts...)
		// defer cancel()
		//
		// browserCtx, cancel := chromedp.NewContext(allocCtx)
		// defer cancel()
		//
		// var html string
		// chromedp.Run(browserCtx,
		// 	chromedp.Navigate(targetUrl, &html),
		// )
		// fmt.Printf("代理 %s => %s\n", proxyServer, html[:200])

		fmt.Printf("代理 %s 需要 chromedp 运行时执行\n", proxyServer)
		cancel()
	}

	_ = targetUrl
}
