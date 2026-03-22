# C++ 标准库版本

## 说明

C++ 标准库不包含 HTTP 客户端功能。C++ 标准库提供了 `<iostream>`、`<string>`、`<vector>` 等基础设施，
但不包含网络协议的实现。

虽然 C++23 引入了一些网络相关的提案，但截至目前主流编译器尚未完全实现 HTTP 客户端功能。

## 推荐方案

请使用 `thirdparty/` 目录下的版本，该版本使用：

- **libcurl** - C/C++ 中最流行的 HTTP 客户端库
- **nlohmann/json** - 现代 C++ JSON 库（header-only）
