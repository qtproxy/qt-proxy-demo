# C 标准库版本

## 说明

C 标准库不包含 HTTP 客户端功能。C 标准库仅提供基础的文件 I/O、字符串处理、内存管理等功能，
不包含任何网络协议的实现。

虽然可以使用 POSIX socket API（`<sys/socket.h>`）从底层 TCP 连接开始手动实现 HTTP 协议，
但这需要处理以下复杂问题：
- HTTP 协议的请求/响应解析
- HTTPS/TLS 加密（需要 OpenSSL 等库）
- HTTP 代理协议（CONNECT 方法）
- URL 编码/解码
- JSON 解析

这些功能从零实现过于复杂且容易出错，不推荐在生产环境中使用。

## 推荐方案

请使用 `thirdparty/` 目录下的版本，该版本使用 **libcurl** 库，这是 C 语言中最流行的 HTTP 客户端库。
