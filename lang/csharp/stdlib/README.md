# C# 标准库版本

## 说明

使用 .NET 内置的 `System.Net.Http.HttpClient` 和 `System.Text.Json` 实现。

## 编译和运行

```bash
# 运行 SecretProxy（需要先将 SecretProxy.cs 作为入口文件）
dotnet run --project .

# 如需运行 TunnelProxy，替换 csproj 中的入口文件或单独创建项目
```

## 依赖

- .NET 8.0 或更高版本（也兼容 .NET 6.0+）
