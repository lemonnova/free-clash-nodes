# 每日免费 Clash 节点池

最后成功检测：2026-12-08T18:26:07+08:00（北京时间）
合格 24 个；港日新韩台澳 10 个。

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

## 免翻墙订阅（国内直连）

`raw.githubusercontent.com` 在国内需要代理。下面两个镜像可在不挂代理时直接拉取，内容与上面的 raw 地址一致。

| 镜像 | 说明 |
|---|---|
| https://cdn.jsdmirror.com/gh/lemonnova/free-clash-nodes@main/clash.yaml | 首选：实测延迟最低（约 0.04s） |
| https://testingcf.jsdelivr.net/gh/lemonnova/free-clash-nodes@main/clash.yaml | 备选：jsDelivr Cloudflare 节点 |

镜像对应关系：把 `https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/` 换成 `https://cdn.jsdmirror.com/gh/lemonnova/free-clash-nodes@main/` 即可，`sub/asia.yaml` 等路径不变。

镜像有缓存，更新后可能滞后几分钟到数小时；要立刻拿到最新版，仍以 raw 地址为准。

