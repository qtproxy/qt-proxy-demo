#!/usr/bin/env perl
use strict;
use warnings;
use utf8;
use HTTP::Tiny;
use JSON::PP;
use URI;
use URI::QueryParam;

binmode(STDOUT, ":utf8");

# ============================================================
# 重要：api_url 是唯一需要修改的变量！！！
# 这里获取 api_url：https://proxy.horocn.com/tools/api-doc
# 注意：请确保 API 链接中包含 format=json 参数
# ============================================================
my $api_url = "https://proxyapi.horocn.com/api/v2/proxies?order_id=xxx&num=4&format=json&line_separator=win&can_repeat=yes&user_token=xxx";

sub ensure_format_json {
    my ($url) = @_;
    my $uri = URI->new($url);
    my %params = $uri->query_form;
    if (defined $params{format} && $params{format} eq "json") {
        return $url;
    }
    $params{format} = "json";
    $uri->query_form(%params);
    print "API 链接中未包含 format=json 参数，已自动添加\n";
    return $uri->as_string;
}

sub main {
    my $url = ensure_format_json($api_url);

    # 第一步：获取代理IP列表
    my $http = HTTP::Tiny->new(timeout => 10);
    my $response = $http->get($url);

    unless ($response->{success}) {
        print "API 请求异常: $response->{status} $response->{reason}\n";
        exit 1;
    }

    my $data = eval { decode_json($response->{content}) };
    if ($@) {
        print "API 返回的不是有效的 JSON 数据\n";
        exit 1;
    }

    # 检查错误码
    if ($data->{code} != 0) {
        my $data_field = $data->{data} || {};
        my $tip = ref($data_field) eq 'HASH' ? ($data_field->{tip} || "") : "";
        print "API 请求失败 [错误码: $data->{code}]\n";
        print "   原因: " . ($data->{msg} || "未知错误") . "\n";
        print "   建议: $tip\n" if $tip;
        exit 1;
    }

    my $proxy_list = $data->{data};
    unless (ref($proxy_list) eq 'ARRAY') {
        print "API 返回数据格式异常，期望列表，实际: " . ref($proxy_list) . "\n";
        exit 1;
    }

    my $count = scalar @$proxy_list;
    print "本次提取到 ${count} 个代理IP\n";

    # 第二步：使用代理IP发送请求
    my $target_url = "http://42.194.246.108:9444/ip";

    for my $proxy_info (@$proxy_list) {
        my $host = $proxy_info->{host};
        my $port = $proxy_info->{port};
        my $proxy_http = HTTP::Tiny->new(
            timeout => 10,
            proxy   => "http://${host}:${port}",
        );
        my $result = $proxy_http->get($target_url);
        if ($result->{success}) {
            my $text = substr($result->{content}, 0, 200);
            print "代理 ${host}:${port} => 状态码: $result->{status}, 响应: ${text}\n";
        } else {
            print "代理 ${host}:${port} 请求失败: $result->{status} $result->{reason}\n";
        }
    }
}

main();
