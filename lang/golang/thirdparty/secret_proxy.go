package main

import (
	"fmt"
	"net/url"
	"os"

	"github.com/go-resty/resty/v2"
)

// ============================================================
// 重要：apiURL 是唯一需要修改的变量！！！
// 这里获取 apiURL：https://proxy.horocn.com/tools/api-doc
// 注意：请确保 API 链接中包含 format=json 参数
// ============================================================
var apiURL = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx"

// API 响应结构
type APIResponse struct {
	Code int         `json:"code"`
	Msg  string      `json:"msg"`
	Data interface{} `json:"data"`
}

func ensureFormatJSON(rawURL string) string {
	parsed, err := url.Parse(rawURL)
	if err != nil {
		return rawURL
	}
	params := parsed.Query()
	if params.Get("format") == "json" {
		return rawURL
	}
	params.Set("format", "json")
	parsed.RawQuery = params.Encode()
	fmt.Println("API 链接中未包含 format=json 参数，已自动添加")
	return parsed.String()
}

func main() {
	finalURL := ensureFormatJSON(apiURL)

	// 第一步：获取代理IP列表
	client := resty.New().SetTimeout(10e9)
	var apiResp APIResponse
	resp, err := client.R().SetResult(&apiResp).Get(finalURL)
	if err != nil {
		fmt.Printf("API 请求异常: %v\n", err)
		os.Exit(1)
	}
	_ = resp

	// 检查错误码
	if apiResp.Code != 0 {
		msg := apiResp.Msg
		if msg == "" {
			msg = "未知错误"
		}
		fmt.Printf("API 请求失败 [错误码: %d]\n", apiResp.Code)
		fmt.Printf("   原因: %s\n", msg)
		os.Exit(1)
	}

	proxyList, ok := apiResp.Data.([]interface{})
	if !ok {
		fmt.Println("API 返回数据格式异常")
		os.Exit(1)
	}

	fmt.Printf("本次提取到 %d 个代理IP\n", len(proxyList))

	// 第二步：使用代理IP发送请求
	targetURL := "http://42.194.246.108:9444/ip"

	for _, item := range proxyList {
		proxyInfo, ok := item.(map[string]interface{})
		if !ok {
			continue
		}
		host := fmt.Sprintf("%v", proxyInfo["host"])
		port := fmt.Sprintf("%v", proxyInfo["port"])

		proxyClient := resty.New().
			SetTimeout(10e9).
			SetProxy(fmt.Sprintf("http://%s:%s", host, port))

		result, err := proxyClient.R().Get(targetURL)
		if err != nil {
			fmt.Printf("代理 %s:%s 请求失败: %v\n", host, port, err)
			continue
		}
		text := result.String()
		if len(text) > 200 {
			text = text[:200]
		}
		fmt.Printf("代理 %s:%s => 状态码: %d, 响应: %s\n", host, port, result.StatusCode(), text)
	}
}
