SOURCES := $(shell find . -type f \( -name '*.py' -o -name '*.js' -o -name '*.go' -o -name '*.java' -o -name '*.php' -o -name '*.rb' -o -name '*.pl' -o -name '*.cs' -o -name '*.vb' -o -name '*.swift' -o -name '*.rs' -o -name '*.c' -o -name '*.cpp' -o -name '*.dpr' -o -name '*.txt' \))

.PHONY: check-secrets release

RELEASE_NAME := qt-proxy-demo-$(shell date +%Y%m%d%H%M%S)
RELEASE_FILES := browser crawlers lang LICENSE README.md

release: check-secrets
	@echo "正在打包发布文件..."
	zip -r $(RELEASE_NAME).zip $(RELEASE_FILES)
	@echo "打包完成: $(RELEASE_NAME).zip"

# 检查是否泄露了订单号、token、隧道订单号、隧道密码
# 安全的占位符值：order_id=xxx, user_token=xxx, proxy_user="隧道代理订单号", proxy_pass="密码"
check-secrets:
	@echo "正在检查是否存在凭据泄露..."
	@has_leak=0; \
	leaked=$$(grep -rn 'order_id=' $(SOURCES) 2>/dev/null | grep -v 'order_id=xxx' | grep -v 'order_id=&'); \
	if [ -n "$$leaked" ]; then \
		echo "[ERROR] 发现订单号(order_id)泄露:"; \
		echo "$$leaked"; \
		has_leak=1; \
	fi; \
	leaked=$$(grep -rn 'user_token=' $(SOURCES) 2>/dev/null | grep -v 'user_token=xxx' | grep -v 'user_token=&'); \
	if [ -n "$$leaked" ]; then \
		echo "[ERROR] 发现Token(user_token)泄露:"; \
		echo "$$leaked"; \
		has_leak=1; \
	fi; \
	leaked=$$(grep -rn -E '[Pp]roxy[_]?[Uu]ser\s*=\s*' $(SOURCES) 2>/dev/null | grep -v '隧道代理订单号' | grep -v 'system\.args' | grep -v 'os\.environ' | grep -v 'process\.env'); \
	if [ -n "$$leaked" ]; then \
		echo "[ERROR] 发现隧道订单号(proxy_user)泄露:"; \
		echo "$$leaked"; \
		has_leak=1; \
	fi; \
	leaked=$$(grep -rn -E '[Pp]roxy[_]?[Pp]ass\s*=\s*' $(SOURCES) 2>/dev/null | grep -v '密码' | grep -v 'system\.args' | grep -v 'os\.environ' | grep -v 'process\.env'); \
	if [ -n "$$leaked" ]; then \
		echo "[ERROR] 发现隧道密码(proxy_pass)泄露:"; \
		echo "$$leaked"; \
		has_leak=1; \
	fi; \
	if [ $$has_leak -eq 0 ]; then \
		echo "检查通过，未发现凭据泄露。"; \
	else \
		echo ""; \
		echo "请将泄露的凭据替换为占位符值:"; \
		echo "  order_id=xxx"; \
		echo "  user_token=xxx"; \
		echo '  proxy_user = "隧道代理订单号"'; \
		echo '  proxy_pass = "密码"'; \
		exit 1; \
	fi
