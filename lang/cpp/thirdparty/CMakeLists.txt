cmake_minimum_required(VERSION 3.14)
project(proxy_demo CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(CURL REQUIRED)

# nlohmann/json - 使用 FetchContent 自动下载
include(FetchContent)
FetchContent_Declare(
    json
    GIT_REPOSITORY https://github.com/nlohmann/json.git
    GIT_TAG v3.11.3
)
FetchContent_MakeAvailable(json)

# secret_proxy
add_executable(secret_proxy secret_proxy.cpp)
target_link_libraries(secret_proxy PRIVATE CURL::libcurl nlohmann_json::nlohmann_json)

# tunnel_proxy
add_executable(tunnel_proxy tunnel_proxy.cpp)
target_link_libraries(tunnel_proxy PRIVATE CURL::libcurl)
