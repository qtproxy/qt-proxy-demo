# Rust 标准库版本

## 说明

Rust 标准库（`std`）不包含 HTTP 客户端功能。`std::net` 仅提供 TCP/UDP 级别的网络支持（`TcpStream`、`UdpSocket` 等），
不支持 HTTP 协议的解析和代理设置。

要实现完整的 HTTP 客户端（包括 HTTPS、HTTP 代理、JSON 解析等），需要从底层 TCP 连接开始手动实现 HTTP 协议，
这过于复杂且不实用。

## 推荐方案

请使用 `thirdparty/` 目录下的版本，该版本使用以下第三方库：

- **reqwest** - 最流行的 Rust HTTP 客户端库
- **tokio** - 异步运行时
- **serde / serde_json** - JSON 序列化/反序列化
