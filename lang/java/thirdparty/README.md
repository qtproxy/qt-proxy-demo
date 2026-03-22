# Java 第三方库版本（OkHttp + Gson）

## 说明

使用 OkHttp 作为 HTTP 客户端，Gson 进行 JSON 解析。

## 编译和运行

```bash
# 编译
mvn compile

# 运行 SecretProxy
mvn exec:java -Dexec.mainClass="com.example.proxy.SecretProxy"

# 运行 TunnelProxy
mvn exec:java -Dexec.mainClass="com.example.proxy.TunnelProxy"
```

## 依赖

- Java 11 或更高版本
- Maven 3.x
- OkHttp 4.12.0
- Gson 2.10.1
