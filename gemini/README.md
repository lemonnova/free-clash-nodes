# Gemini / Antigravity 免费节点清单

更新：20261214-060501（UTC+8）

节点：**6** 条 —— 通用 **6** 条，仅 Antigravity **0** 条，备用 **0** 条（不参与分流，见「备用组」）。

## 地区口径

- Gemini API / AI Studio 可用地区（231 个国家/地区）：<https://ai.google.dev/gemini-api/docs/available-regions>
- Antigravity 可用地区（225 个国家/地区，按 **Google 账号所属国家** 判定，不是出口 IP）：<https://antigravity.google/docs/faq>
- 两份名单不一致的地方按严格口径处理：**香港、澳门**在 Antigravity 名单内，但不在 Gemini API 名单内，这类节点只放进 `🧭 仅 Antigravity` 组。
- **俄罗斯、白俄罗斯、中国大陆、伊朗、朝鲜、古巴、缅甸**：两份名单都没有，已全部剔除。叙利亚只在 API 名单内，只可用于 API。

## 入选标准（全部通过才进清单）

1. 协议：VLESS+TCP+TLS、VLESS+TCP+Reality、VMess+TCP+TLS、Trojan、Shadowsocks（无插件）；拒绝 ws/grpc/h2 传输与 skip-cert-verify。
2. 出口地区在官方名单内（按上面的口径分组），**以 Google 自己判定的地区为准**，见第 9 条。
3. 从本机直连节点端口 8 次 TCP 握手全部成功，平均 RTT < 300ms。
4. 经节点隧道完成到 www.gstatic.com:443 的 TLS 握手。
5. gstatic.com/generate_204 连续 10 次全部返回 204，且**尾部时延 p90 ≤ 2500ms**（看 p90 不看平均：流式输出等的是最慢的那一次）。
6. **真实下载 4 MiB**（dl.google.com 的 Chrome 安装包，取不到时退回 speed.cloudflare.com），两轮取最好值 ≥ **0.4 MB/s**。能应答 204 只说明出口会回包，不代表它能承载内容。
7. **长连接跑两轮**：空闲阶梯 20/45/75/90 秒各发一次请求，第一轮通过后**复用同一条连接再跑一轮**；两轮都活到 90s 记 S，只到 75–89s 记 A。第二轮失败＝连接被中间设备回收，流式输出会随机中断，直接剔除。
8. 业务探测 daily-cloudcode-pa.googleapis.com 返回 401/403/404，确认请求到达 Google 而不是被地区拦截。
9. Google 视角地区判定：经节点请求 YouTube 首页，连续采样 3 次 `INNERTUBE_CONTEXT_GL` 取多数票，多数票成立且属于官方名单；同时 www.google.com 不得 302 到 google.com.hk。取不到、票数不成立、或落在名单外（例如 GL=RU）的节点一律剔除——这类节点 IP 库显示在美/欧，Gemini 却按俄罗斯等地区拒绝服务。`GL=US` 是 Google 对没有本地版的地区的回退值，此时改看 IP 库国家，两种口径都得在名单内。

## 节点表

| 节点 | Google 地区 | 尾部时延 p90 | 下载 | 空闲 90s |
| --- | --- | --- | --- | --- |
| 🇯🇵 日本 6-10MB/s 72ceca | JP | 172 ms | 6.71 MB/s | 90s |
| 🇯🇵 日本 6-10MB/s 266f89 | JP | 204 ms | 7.90 MB/s | 90s |
| 🇰🇷 韩国 6-10MB/s fe3da1 | KR | 219 ms | 7.24 MB/s | 90s |
| 🇺🇸 美国 1-3MB/s 0a92b7 | US | 813 ms | 1.38 MB/s | 90s |
| 🇺🇸 美国 1-3MB/s 79369c | US | 828 ms | 1.46 MB/s | 90s |
| 🇦🇪 AE 1-3MB/s 3ccdbe | AE | 1063 ms | 1.29 MB/s | 90s |

- 速度列是**档位**不是精确值：`<1` / `1-3` / `3-6` / `6-10` / `10+`（MB/s，左闭右开）。精确中位值在 `a-list.json`。
- 尾部时延（p90）越低，对话页面首字延迟越稳；吞吐列是 4 MiB 实测结果。

## 备用组

- `🛟 备用` 的 **0** 条线路只供手选，包括本轮超出同地区名额的合格线路，以及此前合格、本轮未复测或部分性能指标未达标的线路。
- 沿用旧线路时，最近一次 Google 检查至少要有 10 次请求，成功率至少 80%。本轮有记录就以本轮为准。隧道、业务、下载或长连接检查明确失败，或缺少有效请求记录，都会取消备用资格。
- 旧线路最多再保留两轮。名称沿用原速度档位，`a-list.json` 中 `mbps` 优先记录本轮下载结果，未测时沿用前次数据。备用不计入本轮合格数，不保证登录后可用。

## 用法

- Clash / mihomo：直接导入本文件，规则已内置，不需要额外下载 geosite.dat。
- 组结构：`🚀 Gemini`（select，规则只指向它）的成员就是各条节点加 `DIRECT`；出现港澳这类「仅 Antigravity」节点时多一个 `🧭 仅 Antigravity`。**全是手动选择组，不做自动测速切换**——Gemini 的长连接和流式输出最怕中途换出口 IP，一条用着没问题就别动它，挂了再手动换。同地区最多放 2 条，避免整组扎堆在一个机房。另有 `🛟 备用` 组兜底，规则不指向它。
- 分流规则（60 条）：Gemini / Antigravity / AI Studio / DeepMind 等 50 个 AI 域名走 `🚀 Gemini`（存在港澳节点时，其中 4 个 Antigravity 专用域名先走 `🧭 仅 Antigravity`，因为 Gemini API 在港澳不可用），另加 Google 登录与静态资源（accounts、gstatic、googleusercontent、oauth2、www.googleapis 等）9 条，其余流量 **MATCH,DIRECT** 直连。规则取自 MetaCubeX geosite google-gemini 清单（2026-12-11），已全部展开成 DOMAIN-SUFFIX。
- 节点名 = `国旗 地区 速度档 身份前缀`，例如 `🇬🇧 英国 1-3MB/s 4af200`。身份前缀来自节点本身，**重排不会改名**；只有节点被淘汰换成另一条，或它的速度真的跨了档位，名字才会变——速度写成档位就是为了让手选能长期记住。
- 想并入自己的主配置：把 proxies 里的节点、`⚡ 自动·最快` / `🛡 稳定·不换` / `🚀 Gemini`（有港澳节点时再加 `🧭 仅 Antigravity`）以及 rules 段一起复制过去，组名保持原样即可；不要把 MATCH,DIRECT 放在已有规则前面。
- v2rayN 等客户端：本清单是 Clash 配置，不包含分享链接。

## 说明

- 节点全部来自公开订阅池，由第三方运营，随时可能失效；不保证持续可用。
- **本清单在杭州移动宽带上实测**。换成电信、联通或别的省份，时延和吞吐会不一样，请以自己的客户端为准；「Google 认为这个出口属于哪个地区」跨运营商一致，所以地区判定是稳的。
- 流量经过对方服务器，不要用于敏感账号。
- 本清单只做连通性、长连接与地区匹配筛选，不代表节点运营方立场。
