# Delphi 标准库版本

## 说明

使用 Delphi XE8+ 内置的 `System.Net.HttpClient`（THTTPClient）和 `System.JSON` 实现。

## 编译和运行

1. 使用 Delphi IDE 打开 `.dpr` 项目文件
2. 编译运行（F9）

或者使用命令行编译器：

```bash
# 编译 SecretProxy
dcc32 SecretProxy.dpr
# 或 64 位
dcc64 SecretProxy.dpr

# 运行
./SecretProxy
```

## 依赖

- Delphi XE8 或更高版本
