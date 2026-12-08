# 每日免费 Clash 节点池

最后成功检测：2026-12-08T14:08:33+08:00（北京时间）
复检剔除：2026-12-08T17:59:58+08:00（7 个节点二次真实出网失败，已从全部订阅删除）
合格 24 个；港日新韩台澳 8 个；另有 v2ray 3 个（HK vmess / GB vless / DE trojan）。

连接至少 4/5 成功且覆盖两个 HTTPS 目标；三轮下载中位数至少 0.5 MB/s，高速组至少 2.0 MB/s。
本机杭州移动直测；抓取可以经本地代理，节点测试不经该上游代理。

每天 07:30 北京时间尝试更新；电脑需要开机联网。更新失败保留上一版并标记时间，不保证全天稳定。

| 订阅 | 地址 |
|---|---|
| clash.yaml | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/clash.yaml |
| sub/asia.yaml | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/asia.yaml |
| sub/asia-fast.yaml | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/asia-fast.yaml |
| sub/nodes.yaml | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.yaml |
| sub/nodes.txt | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.txt |
| sub/nodes.b64 | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.b64 |

状态看 [status.json](status.json)，实测看 [NODES.md](NODES.md)，来源看 [SOURCES.md](SOURCES.md)。
节点名称为地区加稳定身份，测速数字放报告，避免自动更新重命名手动选择。
URI 只导出可保守无损表示的节点，YAML 包含所有合格节点。
HTTPS 加密内容不会因 HTTP/SOCKS 代理就自动变成明文；代理仍可观察连接目标等元数据。
