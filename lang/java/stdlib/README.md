# Java 标准库版本

## 说明

使用 Java 11+ 标准库 (`java.net.http.HttpClient`) 实现。

由于 Java 标准库没有内置 JSON 解析器，`SecretProxy.java` 使用正则表达式进行简单的 JSON 解析。
如果需要更健壮的 JSON 解析，请参考 `thirdparty/` 目录下使用 Gson 的版本。

## 编译和运行

```bash
# 编译
javac SecretProxy.java
javac TunnelProxy.java

# 运行
java SecretProxy
java TunnelProxy
```

## 依赖

- Java 11 或更高版本
