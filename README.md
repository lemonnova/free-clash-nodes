# 每日免费 Clash 节点池

最后成功检测：2026-12-10T12:30:26+08:00（北京时间）
配置构建时间：2026-12-10T04:51:39.675352+00:00；规则版本：0b6897dc17e0c513d25449c935a9694818e32f0c。

四份 YAML 内置 OpenAI、Telegram、YouTube 规则：本地直连，服务走手动选择，中国直连，其余走手动选择。
服务列表含共享域名、ASN 及进程规则，可能覆盖相关服务以外的流量；Mihomo 首次使用 ASN/GEOIP 时可能下载数据库。
规则源、GPL-2.0 许可与修改声明见 [rules/SOURCES.md](rules/SOURCES.md) 和 [rules/DERIVED_CONFIGS.md](rules/DERIVED_CONFIGS.md)。
合格 58 个；港日新韩台澳 9 个。

连接至少 4/5 成功且覆盖两个 HTTPS 目标；三轮下载中位数至少 0.5 MB/s，高速组至少 2 MB/s。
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
| sub/v2rayn.b64 | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn.b64 |
| sub/v2rayn-asia.b64 | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn-asia.b64 |

状态看 [status.json](status.json)，实测看 [NODES.md](NODES.md)，来源看 [SOURCES.md](SOURCES.md)。
## 节点从哪里来

这里**没有任何自建节点**。本轮是**复测轮**：没有重新抓取订阅源，候选直接来自上一轮已发布的池子，只在本机把每个节点重新实测一遍连通与三轮下载，保留本次仍合格者。节点最初由下列公开订阅仓库的作者或其上游抓取、分享，版权归原作者所有；本仓库只做筛选、测速和重新发布，不运营、不担保任何节点。

| 上游来源仓库 | 本轮 |
|---|---|
| [SSRSub](https://github.com/ssrsub/ssr/blob/master/v2ray) | 未抓取（复测轮） |
| [NoMoreWalls](https://github.com/peasoft/NoMoreWalls/blob/master/list.txt) | 未抓取（复测轮） |
| [Pawdroid](https://github.com/Pawdroid/Free-servers/blob/main/sub) | 未抓取（复测轮） |
| [Pawdroid-ja](https://github.com/Pawdroid/Free-servers/blob/main/static/sub_ja) | 未抓取（复测轮） |
| [Pawdroid-ko](https://github.com/Pawdroid/Free-servers/blob/main/static/sub_ko-KR) | 未抓取（复测轮） |

每个节点具体来自哪些源见 [SOURCES.md](SOURCES.md) 的「节点出处」表和 [NODES.md](NODES.md) 的「来源」列；alive.json 每条记录的 `source` 字段是同一信息的机器可读形式。来源标为「上代复测」表示该节点本轮不是从上游订阅重新抓到的，而是来自上一轮已发布池、本轮实测仍合格。

节点名称格式为「中文地区 + 实测中位速度 + 稳定身份」，例如 `香港 1.68MB/s 20d737`；速度就是本机实测的中位下行，不是订阅标签里的宣传数字。速度变化会改变名称，所以手动选择组里请按分组选，不要长期依赖某个节点名。
URI/Base64 只携带节点，不包含分流规则。统计的是导出条数，不是 v2rayN 客户端在线实测数。
VLESS/VMess 若要求跳过 TLS 证书校验，不列入分享链接：不降低客户端安全设置，也不把原配置的成绩当作链接的成绩。
出口地区为中国大陆的节点一律不收录（对翻墙无用，且会把流量绕回本地），统计见 status.json 的 excluded_by_region。
HTTPS 加密内容不会因 HTTP/SOCKS 代理就自动变成明文；代理仍可观察连接目标等元数据。

## 国内网络备用订阅入口

下列第三方镜像可作为 raw 无法访问时的备用入口；是否直连可用及内容是否最新取决于网络和镜像状态，不保证持续可用。

| 订阅 | 免翻墙地址 |
|---|---|
| clash.yaml | https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/clash.yaml |
| sub/asia.yaml | https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/asia.yaml |
| sub/asia-fast.yaml | https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/asia-fast.yaml |
| sub/nodes.yaml | https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.yaml |
| sub/nodes.txt | https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.txt |
| sub/nodes.b64 | https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.b64 |
| sub/v2rayn.b64 | https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn.b64 |
| sub/v2rayn-asia.b64 | https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn-asia.b64 |

映射规则：把 `https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/<路径>` 整段拼在 `https://gh-proxy.com/` 后面即可，例如 `https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/asia.yaml`。

发布时单独回读原始地址与镜像并记录结果；构建本配置并不代表镜像已验证。

**不要用 jsDelivr 系镜像**（`cdn.jsdmirror.com`、`testingcf.jsdelivr.net`、`gcore.jsdelivr.net`）：它们缓存 `@main` 分支，本仓库逐日更新后仍会返回几天前的旧节点；即便逐个路径调用 `purge.jsdelivr.net` 返回 finished，实测依旧返回旧内容，无法作为日更订阅源。

本机若已能上 GitHub，raw 地址仍然是最快拿到最新版的方式；反代适合首次导入或没有代理的环境。

## v2rayN / v2rayNG 订阅

`sub/v2rayn.b64` 是 base64 订阅（20 个节点），`sub/v2rayn-asia.b64` 只含港日新韩台澳（8 个）。导入方式：v2rayN 里「订阅 → 订阅分组设置 → 添加」，地址填下表任意一条，类型选 **Base64**，确定后右键更新订阅。

| 订阅 | 地址 |
|---|---|
| sub/v2rayn.b64 | https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn.b64 |
| sub/v2rayn-asia.b64 | https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn-asia.b64 |

只包含 v2rayN 认得的 7 种协议（vmess / vless / trojan / ss / socks5 / hysteria2 / anytls）。`http`、`https` 节点不在其中——v2rayN 的 `FmtHandler.ResolveConfig` 没有该协议分支，导入了也只会提示不支持；这类节点仍然完整保留在 `clash.yaml` 里。

如果想在 v2rayN 里用全部协议（含 http），可以改用 mihomo 内核：「服务器 → 从剪贴板导入批量URL」不合适，正确做法是「订阅分组 → 添加」，把 `clash.yaml` 地址填进去并勾选 mihomo 内核，v2rayN 会按自定义配置加载。

