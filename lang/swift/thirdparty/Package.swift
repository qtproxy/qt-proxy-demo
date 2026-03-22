// swift-tools-version:5.9
import PackageDescription

let package = Package(
    name: "ProxyDemo",
    platforms: [.macOS(.v12)],
    dependencies: [
        .package(url: "https://github.com/Alamofire/Alamofire.git", from: "5.9.0"),
    ],
    targets: [
        .executableTarget(
            name: "SecretProxy",
            dependencies: ["Alamofire"],
            path: "Sources/SecretProxy"
        ),
        .executableTarget(
            name: "TunnelProxy",
            dependencies: ["Alamofire"],
            path: "Sources/TunnelProxy"
        ),
    ]
)
