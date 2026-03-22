# Rust 第三方库版本（reqwest + tokio）

## 说明

使用以下第三方库实现：
- **reqwest** - HTTP 客户端，支持代理
- **tokio** - 异步运行时
- **serde_json** - JSON 解析
- **url** - URL 解析

## 编译和运行

```bash
# 编译
cargo build --release

# 运行 secret_proxy
cargo run --bin secret_proxy

# 运行 tunnel_proxy
cargo run --bin tunnel_proxy
```

## 依赖

- Rust 1.70+ 和 Cargo
