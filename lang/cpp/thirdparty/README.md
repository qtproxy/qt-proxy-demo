# C++ 第三方库版本（libcurl + nlohmann/json）

## 说明

使用以下第三方库实现：
- **libcurl** - HTTP 客户端库
- **nlohmann/json** - 现代 C++ JSON 库（通过 CMake FetchContent 自动下载）

## 安装依赖

```bash
# macOS
brew install curl cmake

# Ubuntu/Debian
sudo apt-get install libcurl4-openssl-dev cmake

# CentOS/RHEL
sudo yum install libcurl-devel cmake
```

## 编译和运行

```bash
# 创建构建目录
mkdir build && cd build

# 配置（首次会下载 nlohmann/json）
cmake ..

# 编译
cmake --build .

# 运行
./secret_proxy
./tunnel_proxy
```
