# C 第三方库版本（libcurl）

## 说明

使用 libcurl 作为 HTTP 客户端库。JSON 解析使用简单的字符串匹配实现。

## 安装依赖

```bash
# macOS
brew install curl

# Ubuntu/Debian
sudo apt-get install libcurl4-openssl-dev

# CentOS/RHEL
sudo yum install libcurl-devel
```

## 编译和运行

```bash
# 编译
make

# 运行
./secret_proxy
./tunnel_proxy

# 清理
make clean
```
