# 每日免费 Clash 节点池

最后成功检测：2026-12-14T07:30:01+08:00（北京时间）
配置构建时间：2026-12-14T17:49:17+08:00；规则版本：0b6897dc17e0c513d25449c935a9694818e32f0c。
本次重新导出订阅，沿用上次实测结果和检测时间。
四份 YAML 内置 OpenAI、Telegram、YouTube 规则：本地直连，服务走手动选择，中国直连，其余走手动选择。
服务列表含共享域名、ASN 及进程规则，可能覆盖相关服务以外的流量；Mihomo 首次使用 ASN/GEOIP 时可能下载数据库。
规则源、GPL-2.0 许可与修改声明见 [rules/SOURCES.md](rules/SOURCES.md) 和 [rules/DERIVED_CONFIGS.md](rules/DERIVED_CONFIGS.md)。
合格 172 个；港日新韩台澳 27 个。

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
| sub/v2rayn.b64 | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn.b64 |
| sub/v2rayn-asia.b64 | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn-asia.b64 |

状态看 [status.json](status.json)，实测看 [NODES.md](NODES.md)，来源看 [SOURCES.md](SOURCES.md)。
## 节点从哪里来

这里**没有任何自建节点**。本轮从下列公开的免费订阅仓库抓取了候选（43 个源成功），在本机逐个实测连通和三轮下载速度，只收录合格者。节点由各来源仓库的作者或其上游抓取、分享，版权归原作者所有；本仓库只做筛选、测速和重新发布，不运营、不担保任何节点。

| 来源仓库 | 本轮可解析节点 |
|---|---:|
| [farshid78/all](https://raw.githubusercontent.com/farshid78/Free-v2ray-Configs/main/all/clash.yaml) | 10166 |
| [ALIILAPRO/v2ray](https://raw.githubusercontent.com/ALIILAPRO/v2rayNG-Config/main/server.txt) | 5557 |
| [Surfboardv2ray/tg](https://raw.githubusercontent.com/Surfboardv2ray/TGParse/main/splitted/mixed) | 4576 |
| [anaer/Sub](https://raw.githubusercontent.com/anaer/Sub/main/clash.yaml) | 2397 |
| [Barabama/merged](https://raw.githubusercontent.com/Barabama/FreeNodes/main/nodes/merged.yaml) | 1662 |
| [Barabama/fxrj](https://raw.githubusercontent.com/Barabama/FreeNodes/main/nodes/fxrj.yaml) | 1589 |
| [SoulBoy/free-nodes-clash](https://raw.githubusercontent.com/SoulBoy-01/free-nodes-clash/main/clash.yaml) | 1334 |
| [Barabama/merged.txt](https://raw.githubusercontent.com/Barabama/FreeNodes/main/nodes/merged.txt) | 1298 |
| [node-sub-zixf](https://raw.githubusercontent.com/chenzhihan1751-cyber/node-sub-zixf/main/sub/v2ray.txt) | 772 |
| [w1770/longterm](https://raw.githubusercontent.com/w1770946466/Auto_proxy/main/Long_term_subscription_num) | 551 |
| [Ruk1ng001/clash](https://raw.githubusercontent.com/Ruk1ng001/freeSub/main/clash.yaml) | 384 |
| [ermaozi/v2ray](https://raw.githubusercontent.com/ermaozi/get_subscribe/main/subscribe/v2ray.txt) | 353 |
| [FreeHarbor/all](https://raw.githubusercontent.com/Leechuihui/FreeHarbor/main/sub/all.txt) | 331 |
| [ermaozi/get_subscribe](https://raw.githubusercontent.com/ermaozi/get_subscribe/main/subscribe/clash.yml) | 326 |
| [cgp/list.txt](https://raw.githubusercontent.com/chengaopan/AutoMergePublicNodes/master/list.txt) | 296 |
| [peasoft/raw.txt](https://raw.githubusercontent.com/peasoft/NoMoreWalls/master/list.txt) | 296 |
| [ZywChannel/free](https://raw.githubusercontent.com/ZywChannel/free/main/sub) | 215 |
| [mahdibland/Eternity](https://raw.githubusercontent.com/mahdibland/V2RayAggregator/master/Eternity.yml) | 201 |
| [ts-sf/fly](https://raw.githubusercontent.com/ts-sf/fly/main/clash) | 200 |
| [ts-sf/fly_1](https://raw.githubusercontent.com/ts-sf/fly/main/addition/clash_1) | 200 |
| [ts-sf/fly_2](https://raw.githubusercontent.com/ts-sf/fly/main/addition/clash_2) | 200 |
| [ts-sf/v2](https://raw.githubusercontent.com/ts-sf/fly/main/v2) | 200 |
| [ts-sf/fly_3](https://raw.githubusercontent.com/ts-sf/fly/main/addition/clash_3) | 200 |
| [mfuu/sub](https://raw.githubusercontent.com/mfuu/v2ray/master/sub) | 130 |
| [peasoft/NoMoreWalls](https://raw.githubusercontent.com/peasoft/NoMoreWalls/master/list.yml) | 119 |
| [cgp/list.yml](https://raw.githubusercontent.com/chengaopan/AutoMergePublicNodes/master/list.yml) | 119 |
| [Kwinshadow/tg](https://raw.githubusercontent.com/Kwinshadow/TelegramV2rayCollector/main/sublinks/mix.txt) | 83 |
| [free18/v2ray](https://raw.githubusercontent.com/free18/v2ray/main/c.yaml) | 70 |
| [amirkma/proxykma](https://raw.githubusercontent.com/amirkma/proxykma/HEAD/mix.txt) | 64 |
| [longyang1233/clash](https://raw.githubusercontent.com/longyang1233/free-nodes-sub/main/clash.yaml) | 55 |
| [Barabama/datiya](https://raw.githubusercontent.com/Barabama/FreeNodes/main/nodes/datiya.yaml) | 54 |
| [ermaozi01/clash](https://raw.githubusercontent.com/ermaozi01/free_clash_vpn/main/subscribe/clash.yml) | 30 |
| [Barabama/cfmem](https://raw.githubusercontent.com/Barabama/FreeNodes/main/nodes/cfmem.yaml) | 28 |
| [zhangkai/passcro](https://raw.githubusercontent.com/zhangkaiitugithub/passcro/main/speednodes.yaml) | 27 |
| [Ruk1ng001/v2ray](https://raw.githubusercontent.com/Ruk1ng001/freeSub/main/v2ray) | 24 |
| [Pawdroid/sub_ja](https://raw.githubusercontent.com/Pawdroid/Free-servers/main/static/sub_ja) | 20 |
| [Pawdroid/sub_ko](https://raw.githubusercontent.com/Pawdroid/Free-servers/main/static/sub_ko-KR) | 20 |
| [ripaojiedian/clash](https://raw.githubusercontent.com/ripaojiedian/freenode/main/clash) | 18 |
| [freefq/free](https://raw.githubusercontent.com/freefq/free/master/v2) | 14 |
| [FreeHarbor/best](https://raw.githubusercontent.com/Leechuihui/FreeHarbor/main/sub/best.txt) | 14 |
| [ripaojiedian/sub](https://raw.githubusercontent.com/ripaojiedian/freenode/main/sub) | 13 |
| [roosterkid/vless](https://raw.githubusercontent.com/roosterkid/openproxylist/main/V2RAY_RAW.txt) | 11 |
| [Pawdroid/sub](https://raw.githubusercontent.com/Pawdroid/Free-servers/main/sub) | 11 |

每个节点具体来自哪些源见 [SOURCES.md](SOURCES.md) 的「节点出处」表和 [NODES.md](NODES.md) 的「来源」列；alive.json 每条记录的 `source` 字段是同一信息的机器可读形式。来源标为「上代复测」表示该节点本轮不是从上游订阅重新抓到的，而是来自上一轮已发布池、本轮实测仍合格。

从 `手动选择` 进入地区组、优选组或 `🌐 谷歌可用`。所有组均为手动选择。地区内优先展示谷歌可达、五次连接成功且三轮下载均达标的节点，再考虑响应时间和下载下限。

同一实测出口只保留一条线路。优先本轮连通、三轮下载和响应表现，条件相近时参考本机近期测速。不依据地区、域名或入口地址猜测出口。

四个手动优选组都要求双目标连接 5/5、谷歌检查通过，且三轮下载均达标。网页优先要求 HTTPS 中位耗时、谷歌响应都不超过 1 秒，每轮至少 0.5 MB/s。视频优先要求两项耗时都不超过 1.5 秒，每轮至少 2 MB/s。亚洲优选取港、日、新、韩、台、澳，两项耗时都不超过 1.5 秒，每轮至少 0.5 MB/s。美国优选只看实测美国出口，两项耗时都不超过 1.5 秒，每轮至少 1 MB/s，优先稳定的高速线路。各优选组内同一已知出口只取一条。没有符合条件的节点时隐藏该组。这些结果只反映检测时的网络表现，视频平台和 AI 服务可用性需另行确认。

本轮主订阅的优选数量为 网页优先 22 条、视频优先 31 条、亚洲优选 18 条、美国优选 18 条。

`🌐 谷歌可用` 把本轮实测能连通 `www.google.com/generate_204` 的节点单独收在一起；它只是选路捷径，网络环境不同不代表你那里也通。
**Clash/Verge 里显示的延迟不等于谷歌可达**：客户端的延迟测试默认打 `www.gstatic.com/generate_204`，而本仓库的谷歌判定打 `www.google.com/generate_204`，两者在出口侧可以完全不同的命运——实测过延迟一两百毫秒、gstatic 正常，但 google.com 的 443 一个字节都不回的节点。想让客户端显示的延迟直接代表谷歌可达性，请把测试 URL 改成 `https://www.google.com/generate_204`。
节点名称格式为「中文地区 + 速度档 + 稳定身份」，例如 `香港 1-3MB/s 20d737`；速度只写成粗档位（<1、1-3、3-6、6-10、10+ MB/s，边界值归上一档），同一档内重测不会改名——名字一变，你手动选中的那条就失效了。精确中位速度见 NODES.md 的「中位 MB/s」列和 alive.json 的 mbps 字段。只有节点被淘汰、实测出口地区改变，或速度跨到另一个档位时，这个名字才会消失；客户端记住的旧名字消失时，该组可能回落到第一条。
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

`sub/v2rayn.b64` 是 base64 订阅（54 个节点），`sub/v2rayn-asia.b64` 只含港日新韩台澳（17 个）。导入方式：v2rayN 里「订阅 → 订阅分组设置 → 添加」，地址填下表任意一条，类型选 **Base64**，确定后右键更新订阅。

| 订阅 | 地址 |
|---|---|
| sub/v2rayn.b64 | https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn.b64 |
| sub/v2rayn-asia.b64 | https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn-asia.b64 |

只包含 v2rayN 认得的 7 种协议（vmess / vless / trojan / ss / socks5 / hysteria2 / anytls）。`http`、`https` 节点不在其中——v2rayN 的 `FmtHandler.ResolveConfig` 没有该协议分支，导入了也只会提示不支持；这类节点仍然完整保留在 `clash.yaml` 里。

如果想在 v2rayN 里用全部协议（含 http），可以改用 mihomo 内核：「服务器 → 从剪贴板导入批量URL」不合适，正确做法是「订阅分组 → 添加」，把 `clash.yaml` 地址填进去并勾选 mihomo 内核，v2rayN 会按自定义配置加载。

<!-- dsh-gemini-v1 -->
## Gemini 独立选线

导入主订阅 clash.yaml 即可使用。Gemini 网页、AI Studio、生成式 API、Antigravity 和 Cloud Code 的核心请求都走「🚀 Gemini」。普通 Google 搜索、账号登录、YouTube 和 ChatGPT 沿用主订阅原规则。通过新版专项复核后默认使用「🔄 Gemini 故障切换」。可手选一条线路，也可切回「手动选择」。健康检查在使用时约每 3 分钟进行一次。备用只供手选，不计入本轮合格数。本轮无专项合格线路时，Gemini 默认跟随主订阅的手动选择。此时组内可选的普通分组均未通过专项确认。实测为匿名连通和性能检查，不保证登录后可用。

普通节点和测速证据仍见 sub/nodes.yaml、alive.json 和 NODES.md。专项新增线路只加入主订阅，不混入地区、普通优选或亚洲子清单。原独立订阅 gemini/gemini.yaml 保留。
