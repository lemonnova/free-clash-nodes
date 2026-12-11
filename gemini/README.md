# Gemini / Antigravity 免费节点清单

更新：2026-12-11 14:35（UTC+8）

节点：**13** 条 —— 通用 **13** 条，仅 Antigravity **0** 条。

## 地区口径

- Gemini API / AI Studio 可用地区（231 个国家/地区）：<https://ai.google.dev/gemini-api/docs/available-regions>
- Antigravity 可用地区（225 个国家/地区，按 **Google 账号所属国家** 判定，不是出口 IP）：<https://antigravity.google/docs/faq>
- 两份名单不一致的地方按严格口径处理：**香港、澳门**在 Antigravity 名单内，但不在 Gemini API 名单内，这类节点只放进 GEMINI-仅Antigravity 组。
- **俄罗斯、白俄罗斯、中国大陆、伊朗、朝鲜、古巴、缅甸**：两份名单都没有，已全部剔除。叙利亚只在 API 名单内，只可用于 API。

## 入选标准（全部通过才进清单）

1. 协议：VLESS+TCP+TLS、VLESS+TCP+Reality、VMess+TCP+TLS、Trojan、Shadowsocks（无插件）；拒绝 ws/grpc/h2 传输与 skip-cert-verify。
2. 出口地区在官方名单内（按上面的口径分组）。
3. 从本机直连节点端口 8 次 TCP 握手全部成功，平均 RTT < 300ms。
4. 经节点隧道完成到 www.gstatic.com:443 的 TLS 握手。
5. 空闲 90 秒后仍能发出请求（模拟流式长连接）：存活 90s 记 S，75–89s 记 A。
6. gstatic.com/generate_204 连续 10 次全部返回 204。
7. 业务探测 daily-cloudcode-pa.googleapis.com 返回 401/403/404，确认请求到达 Google 而不是被地区拦截。

## 用法

- Clash / mihomo：直接导入本文件，规则已内置，不需要额外下载 geosite.dat。
- 组结构（三层，与 ACL4SSR 这类成熟订阅同一思路）：`GEMINI` 是入口 select，只负责选策略；真正测速的是两个策略组——`GEMINI-自动`（url-test，每 5 分钟挑当前延迟最低的节点）和 `GEMINI-稳定`（fallback，钉住一条直到它失效，适合长连接和流式输出，避免中途换出口 IP）；最后才是具体节点。想追最快选「自动」，想不断流选「稳定」，想固定某条就在下面直接挑。只有出现港澳这类「仅 Antigravity」节点时才会多一个 `GEMINI-仅Antigravity`。规则统一指向 `GEMINI`。
- 分流规则（60 条）：Gemini / Antigravity / AI Studio / DeepMind 等 50 个 AI 域名走 GEMINI（存在港澳节点时，其中 4 个 Antigravity 专用域名先走 `GEMINI-仅Antigravity`，因为 Gemini API 在港澳不可用），另加 Google 登录与静态资源（accounts、gstatic、googleusercontent、oauth2、www.googleapis 等）9 条，其余流量 **MATCH,DIRECT** 直连。规则取自 MetaCubeX geosite google-gemini 清单（2026-12-11），已全部展开成 DOMAIN-SUFFIX。
- 想并入自己的主配置：把 proxies 里的节点、`GEMINI-自动` / `GEMINI-稳定` / `GEMINI`（有港澳节点时再加 `GEMINI-仅Antigravity`）以及 rules 段一起复制过去，组名保持 GEMINI 即可；不要把 MATCH,DIRECT 放在已有规则前面。
- v2rayN 等客户端：本清单是 Clash 配置，不包含分享链接。

## 说明

- 节点全部来自公开订阅池，由第三方运营，随时可能失效；不保证持续可用。
- 流量经过对方服务器，不要用于敏感账号。
- 本清单只做连通性、长连接与地区匹配筛选，不代表节点运营方立场。
