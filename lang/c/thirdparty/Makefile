CC = gcc
CFLAGS = -Wall -Wextra -O2
LDFLAGS = -lcurl

all: secret_proxy tunnel_proxy

secret_proxy: secret_proxy.c
	$(CC) $(CFLAGS) -o $@ $< $(LDFLAGS)

tunnel_proxy: tunnel_proxy.c
	$(CC) $(CFLAGS) -o $@ $< $(LDFLAGS)

clean:
	rm -f secret_proxy tunnel_proxy

.PHONY: all clean
