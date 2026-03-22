#!/usr/bin/env perl
use strict;
use warnings;
use utf8;
use HTTP::Tiny;
use URI::Escape;

binmode(STDOUT, ":utf8");

# 代理隧道验证信息
# 请修改以下两个变量为你自己的隧道代理订单号和密码！！！
# 在这里获取隧道代理订单号和密码：https://proxy.horocn.com/user-tunnel-orders
my $proxy_user = "隧道代理订单号";
my $proxy_pass = "密码";

# 要访问的目标页面
my $target_url = "http://42.194.246.108:9444/ip";

# 代理服务器
my $proxy_host = "dyn.horocn.com";
my $proxy_port = "50000";

my $encoded_user = uri_escape($proxy_user);
my $encoded_pass = uri_escape($proxy_pass);
my $proxy_url = "http://${encoded_user}:${encoded_pass}\@${proxy_host}:${proxy_port}";

my $http = HTTP::Tiny->new(
    timeout => 10,
    proxy   => $proxy_url,
);

my $response = $http->get($target_url);
if ($response->{success}) {
    print "$response->{content}\n";
} else {
    print "请求失败: $response->{status} $response->{reason}\n";
}
