package main

import (
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"net/url"
	"os"
	"time"
)

// ============================================================
// 重要：apiURL 是唯一需要修改的变量！！！
// 这里获取 apiURL：https://proxy.horocn.com/tools/api-doc
// 注意：请确保 API 链接中包含 format=json 参数
// ============================================================
var apiURL = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx"

// API 响应结构
type APIResponse struct {
	Code int             `json:"code"`
	Msg  string          `json:"msg"`
	Data json.RawMessage `json:"data"`
}

// 代理信息
type ProxyInfo struct {
	Host string `json:"host"`
	Port int    `json:"port"`
}

// 错误提示
type ErrorData struct {
	Tip string `json:"tip"`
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
	client := &http.Client{Timeout: 10 * time.Second}
	resp, err := client.Get(finalURL)
	if err != nil {
		fmt.Printf("API 请求异常: %v\n", err)
		os.Exit(1)
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		fmt.Printf("API 请求异常: %v\n", err)
		os.Exit(1)
	}

	var apiResp APIResponse
	if err := json.Unmarshal(body, &apiResp); err != nil {
		fmt.Println("API 返回的不是有效的 JSON 数据")
		os.Exit(1)
	}

	// 检查错误码
	if apiResp.Code != 0 {
		msg := apiResp.Msg
		if msg == "" {
			msg = "未知错误"
		}
		var errData ErrorData
		json.Unmarshal(apiResp.Data, &errData)
		fmt.Printf("API 请求失败 [错误码: %d]\n", apiResp.Code)
		fmt.Printf("   原因: %s\n", msg)
		if errData.Tip != "" {
			fmt.Printf("   建议: %s\n", errData.Tip)
		}
		os.Exit(1)
	}

	var proxyList []ProxyInfo
	if err := json.Unmarshal(apiResp.Data, &proxyList); err != nil {
		fmt.Println("API 返回数据格式异常")
		os.Exit(1)
	}

	fmt.Printf("本次提取到 %d 个代理IP\n", len(proxyList))

	// 第二步：使用代理IP发送请求
	targetURL := "http://42.194.246.108:9444/ip"

	for _, proxy := range proxyList {
		proxyURL, err := url.Parse(fmt.Sprintf("http://%s:%d", proxy.Host, proxy.Port))
		if err != nil {
			fmt.Printf("代理 %s:%d URL 解析失败: %v\n", proxy.Host, proxy.Port, err)
			continue
		}
		proxyClient := &http.Client{
			Timeout: 10 * time.Second,
			Transport: &http.Transport{
				Proxy: http.ProxyURL(proxyURL),
			},
		}

		result, err := proxyClient.Get(targetURL)
		if err != nil {
			fmt.Printf("代理 %s:%d 请求失败: %v\n", proxy.Host, proxy.Port, err)
			continue
		}

		resultBody, _ := io.ReadAll(result.Body)
		result.Body.Close()
		text := string(resultBody)
		if len(text) > 200 {
			text = text[:200]
		}
		fmt.Printf("代理 %s:%d => 状态码: %d, 响应: %s\n", proxy.Host, proxy.Port, result.StatusCode, text)
	}
}
