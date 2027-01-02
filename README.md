<p align="center">
  <a href="https://lemonnova.github.io/free-clash-nodes/"><img src="docs/images/hero.png" width="100%" alt="每日免费 Clash 节点池 · 同地区自动切换与本机复测"></a>
</p>

<p align="center">
  <a href="https://lemonnova.github.io/free-clash-nodes/"><strong>节点池首页</strong></a>　·　<a href="https://lemonnova.github.io/free-clash-nodes/#subscriptions"><strong>复制订阅</strong></a>　·　<a href="https://lemonnova.github.io/free-clash-nodes/#shadowrocket"><strong>苹果小火箭</strong></a>　·　<a href="https://lemonnova.github.io/free-clash-nodes/#local"><strong>对比网络</strong></a>
</p>

<p align="center">
  每天自动抓取公开代理并实测筛选，提供可直接导入 <strong>Clash / Shadowrocket / v2rayN</strong> 的免费订阅，内置国内直连分流。
</p>

<p align="center">
  <strong>64 / 70</strong> 条普通线路通过　·　<strong>14</strong> 个地区　·　亚洲高速 <strong>2</strong> 条<br><sub>其中 40 条为 HTTP 代理，仅支持 TCP；语音和游戏需另测支持 UDP 的节点。</sub><br>
  <sub>Google 晚间两轮复核 · 2027-01-02 23:33（北京时间）　<a href="NODES.md">实测清单</a> · <a href="SOURCES.md">来源审计</a> · <a href="status.json">运行状态</a></sub>
</p>

## 快速上手：选一个订阅直接用

| 你的设备 / 客户端 | 推荐订阅 | 说明 |
| --- | --- | --- |
| **Clash / Mihomo**（新手推荐）<br>Clash Verge / Clash Meta / Mihomo Party 等 | [跨区自动版（sub/auto.yaml）](https://lemonnova.github.io/free-clash-nodes/sub/auto.yaml) | 默认跨地区按本机延迟自动择优，省心 |
| **Clash / Mihomo**（固定地区）<br>同上 | [主配置（clash.yaml）](https://lemonnova.github.io/free-clash-nodes/clash.yaml) | 手选香港/日本/美国等，断线仅在同区切换，含 Gemini 分流 |
| **iPhone / iPad**<br>Shadowrocket（小火箭） | 见下方「小火箭」两步教程 | 需分两步导入：节点订阅 + 国内直连分流配置 |
| **v2rayN / v2rayNG** | [v2rayN 订阅（Base64）](https://lemonnova.github.io/free-clash-nodes/sub/v2rayn.b64) | 仅含兼容协议节点列表，不含分流规则 |

> **必看（Clash / Mihomo 系列）**：导入或更新订阅后，请切换为 **规则模式（Rule）**。微信、支付宝、淘宝、抖音、哔哩哔哩等常用国内服务默认直连；如果开启「全局模式」，国内流量也会绕代理。

### 1. Clash / Mihomo 与 v2rayN（Windows / macOS / Android）

点二维码可放大扫码，或在[网页订阅面板](https://lemonnova.github.io/free-clash-nodes/#subscriptions)一键复制（默认使用 GitHub Pages）。

<div align="center">

| [跨区自动（新手推荐）](https://lemonnova.github.io/free-clash-nodes/sub/auto.yaml) | [主配置（固定地区）](https://lemonnova.github.io/free-clash-nodes/clash.yaml) | [v2rayN（Base64）](https://lemonnova.github.io/free-clash-nodes/sub/v2rayn.b64) |
| :---: | :---: | :---: |
| <a href="docs/images/auto.png"><img src="docs/images/auto.png" width="196" alt="自动选线版订阅二维码"></a> | <a href="docs/images/clash.png"><img src="docs/images/clash.png" width="196" alt="Clash 主配置订阅二维码"></a> | <a href="docs/images/v2rayn.png"><img src="docs/images/v2rayn.png" width="196" alt="v2rayN订阅二维码"></a> |
| 36 条候选 · 14 个地区<br>自动按本机延迟择优 | 固定地区<br>同区断线自动切 | 仅节点列表<br>不含分流规则 |

</div>

**方式 A：跨区自动（首次使用推荐）** — 在客户端添加远程配置并粘贴下方地址，导入后在「手动选择」中点「跨区自动」。

```text
https://lemonnova.github.io/free-clash-nodes/sub/auto.yaml
```

**方式 B：主配置（固定地区）** — 想固定香港、日本、美国等地区时粘贴下方地址，导入后在「手动选择」里选地区即可；内置 Gemini 专项分流。

```text
https://lemonnova.github.io/free-clash-nodes/clash.yaml
```

**大陆网络连不上 GitHub Pages 或旧订阅更新失败？** 直接看下方单独列出的 **「备用订阅地址」**（第三方转发更易直连），或从[订阅面板](https://lemonnova.github.io/free-clash-nodes/#subscriptions)复制地址、编辑原订阅替换 URL 并保存后点「更新」：[跨区自动 · 第三方转发](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/auto.yaml) · [主配置 · 第三方转发](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/clash.yaml) · [跨区自动 Raw](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/auto.yaml) · [主配置 Raw](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/clash.yaml)。

### 2. iPhone / iPad · Shadowrocket 小火箭

小火箭需要**分两步**导入（节点与分流规则分开管理）：

**第 1 步：导入节点订阅**（当前 19 条兼容线路）

在 Safari 打开网页点「导入小火箭」；若未跳转，在小火箭首页 → ＋ → 类型选 `Subscribe` → 粘贴下方地址 → 保存。

```text
https://lemonnova.github.io/free-clash-nodes/sub/shadowrocket.yaml
```

<a href="docs/images/shadowrocket.png"><img src="docs/images/shadowrocket.png" width="196" alt="小火箭节点订阅二维码"></a>

二维码请用小火箭 App 内扫码。系统相机打开网页时，复制网址后按上方步骤添加。

[节点订阅 · 第三方转发（大陆备用）](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/shadowrocket.yaml) · [Raw 备用](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/shadowrocket.yaml) · [旧版兼容 Base64（12 条）](https://lemonnova.github.io/free-clash-nodes/sub/shadowrocket.b64)

两个节点地址任选一个。YAML 支持 HTTPS 代理。若 YAML 解析失败或显示 0 个节点，可试 Base64 兼容版，协议和线路数量可能较少。小火箭订阅只收录通过 Google 检测且无需跳过证书验证的兼容线路。

**第 2 步：导入国内直连分流配置**（避免微信、支付等走代理）

小火箭底部点「配置」→ ＋ → 粘贴下方地址 → 下载 → 点击文件选「使用配置」→ 回到首页将「全局路由」设为 **「配置」**。

```text
https://lemonnova.github.io/free-clash-nodes/sub/shadowrocket.conf
```

[分流配置 · 第三方转发（大陆备用）](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/shadowrocket.conf) · [Raw 备用](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/shadowrocket.conf) · 这份文件只包含分流规则，不含节点。

<details>
<summary><strong>更多订阅地址</strong> · v2rayN、亚洲专选、亚洲高速、URI 与 Base64</summary>

**v2rayN / v2rayNG**

```text
https://lemonnova.github.io/free-clash-nodes/sub/v2rayn.b64
```

| 文件 | 用途 |
| --- | --- |
| [sub/auto.yaml](https://lemonnova.github.io/free-clash-nodes/sub/auto.yaml) | 自动选线版，支持跨区择优和手选地区 |
| [clash.yaml](https://lemonnova.github.io/free-clash-nodes/clash.yaml) | 主配置，按地区选线，含 Gemini 专项分流 |
| [sub/nodes.yaml](https://lemonnova.github.io/free-clash-nodes/sub/nodes.yaml) | 普通实测节点及分流规则 |
| [sub/asia.yaml](https://lemonnova.github.io/free-clash-nodes/sub/asia.yaml) | 香港、日本、新加坡、韩国、台湾、澳门 |
| [sub/asia-fast.yaml](https://lemonnova.github.io/free-clash-nodes/sub/asia-fast.yaml) | 亚洲线路中三轮下载中位数达到 2.0 MB/s 的节点 |
| [sub/nodes.txt](https://lemonnova.github.io/free-clash-nodes/sub/nodes.txt) | 每行一条 URI |
| [sub/nodes.b64](https://lemonnova.github.io/free-clash-nodes/sub/nodes.b64) | URI 列表的 Base64 编码 |
| [sub/v2rayn.b64](https://lemonnova.github.io/free-clash-nodes/sub/v2rayn.b64) | v2rayN 兼容协议 |
| [sub/v2rayn-asia.b64](https://lemonnova.github.io/free-clash-nodes/sub/v2rayn-asia.b64) | v2rayN 亚洲线路 |

URI 和 Base64 仅包含连接信息。HTTP、HTTPS 线路可使用 Clash 配置。需要跳过 TLS 证书验证的 VLESS 和 VMess 线路会从分享链接中排除。

</details>

## 备用订阅地址（中国大陆直连：第三方转发与 GitHub Raw）

中国大陆网络直接访问 GitHub Pages（`lemonnova.github.io`）或 GitHub Raw（`raw.githubusercontent.com`）经常超时。导入或更新订阅失败时，请优先复制下方 **第三方转发（gh-proxy）** 地址；代理连通后也可换回 GitHub Pages / Raw。

> 下方代码块使用 `gh-proxy.com`，超时可在表格里选同一行的 `ghproxy.net`。如果浏览器能下载，客户端却超时，更新请求可能经过了失效节点。若客户端支持，可只为这条公开订阅选择直连更新。
>
> 转发服务能看到下载请求和来源 IP，内容可能延迟更新。仅用于本项目的公开地址。下方仅列出本轮有内容的文件。

**跨区自动（第三方转发，推荐）**

```text
https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/auto.yaml
```

**主配置（第三方转发，固定地区）**

```text
https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/clash.yaml
```

**小火箭节点订阅（第三方转发）**

```text
https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/shadowrocket.yaml
```

**小火箭国内直连分流配置（第三方转发）**

```text
https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/shadowrocket.conf
```

| 文件 | GitHub Raw | 第三方转发 |
| --- | --- | --- |
| `clash.yaml` | [Raw 地址](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/clash.yaml) | [gh-proxy.com](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/clash.yaml) · [ghproxy.net](https://ghproxy.net/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/clash.yaml) |
| `sub/auto.yaml` | [Raw 地址](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/auto.yaml) | [gh-proxy.com](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/auto.yaml) · [ghproxy.net](https://ghproxy.net/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/auto.yaml) |
| `sub/asia.yaml` | [Raw 地址](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/asia.yaml) | [gh-proxy.com](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/asia.yaml) · [ghproxy.net](https://ghproxy.net/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/asia.yaml) |
| `sub/asia-fast.yaml` | [Raw 地址](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/asia-fast.yaml) | [gh-proxy.com](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/asia-fast.yaml) · [ghproxy.net](https://ghproxy.net/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/asia-fast.yaml) |
| `sub/nodes.yaml` | [Raw 地址](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.yaml) | [gh-proxy.com](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.yaml) · [ghproxy.net](https://ghproxy.net/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.yaml) |
| `sub/nodes.txt` | [Raw 地址](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.txt) | [gh-proxy.com](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.txt) · [ghproxy.net](https://ghproxy.net/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.txt) |
| `sub/nodes.b64` | [Raw 地址](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.b64) | [gh-proxy.com](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.b64) · [ghproxy.net](https://ghproxy.net/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.b64) |
| `sub/v2rayn.b64` | [Raw 地址](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn.b64) | [gh-proxy.com](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn.b64) · [ghproxy.net](https://ghproxy.net/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn.b64) |
| `sub/v2rayn-asia.b64` | [Raw 地址](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn-asia.b64) | [gh-proxy.com](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn-asia.b64) · [ghproxy.net](https://ghproxy.net/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn-asia.b64) |
| `sub/shadowrocket.yaml` | [Raw 地址](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/shadowrocket.yaml) | [gh-proxy.com](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/shadowrocket.yaml) · [ghproxy.net](https://ghproxy.net/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/shadowrocket.yaml) |
| `sub/shadowrocket.b64` | [Raw 地址](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/shadowrocket.b64) | [gh-proxy.com](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/shadowrocket.b64) · [ghproxy.net](https://ghproxy.net/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/shadowrocket.b64) |
| `sub/shadowrocket.conf` | [Raw 地址](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/shadowrocket.conf) | [gh-proxy.com](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/shadowrocket.conf) · [ghproxy.net](https://ghproxy.net/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/shadowrocket.conf) |

## 导入后怎么选线路？

[![三种选线方式。跨区自动按本机延迟择优，手选地区只在同区切换，指定节点后可点回自动切换。](docs/images/routing.png)](https://lemonnova.github.io/free-clash-nodes/#subscriptions)

- **跨区自动**（仅 `sub/auto.yaml`）：在「手动选择」里点「跨区自动」，客户端会定期测速并自动切换到当前最快的节点。
- **固定地区**（默认推荐）：在「手动选择」里点地区名（如香港、日本、美国），默认开启 **自动切换 · 地区名**，线路失效时只在同地区内自动切换；全区失效时可手动换其他地区。
- **锁定单条线路**：展开对应地区并点选具体节点即可固定；想恢复自动切换，点回 **自动切换 · 地区名** 即可。

节点名采用「中文地区 + 速度档 + 稳定身份」（例如 `香港 1-3MB/s 20d737`）。速度档分为 `<1`、`1-3`、`3-6`、`6-10`、`10+ MB/s`（含下限、不含上限），同一档内重测不会改名，以免客户端里已选的节点失效；精确速度见[实测清单](NODES.md)的「中位 MB/s」列。

## 常见问题与本机复测

| 遇到什么问题 | 说明与解决方法 |
| --- | --- |
| 测延迟有数字，但 Google 打不开 | 很多免费节点只通轻量探测但访问不了首页。本池除了测 204，还检查首页内容，遇到跳转、验证页或证书错误就淘汰；也可使用[本机复测](tools/client/)在当前网络重查。 |
| 晚上高峰期打开就超时 | 每天 **19:40**（北京时间）在晚高峰做三轮下载测速，并在 **17:30、19:00、21:40、23:30** 用新连接复核两轮。查看[本轮通过数和失败原因](NODES.md)。 |
| 换了宽带或手机网络，大量节点连不上 | 不同运营商到同一批出口的连通性差异很大。[用自己的宽带复测](https://lemonnova.github.io/free-clash-nodes/#local)，筛出当前网络能用的线路并导出配置。 |
| 微信、支付或视频 App 走了代理 | Clash 请确认处于「规则模式」，常用国内域名与从 Telegram 打开的微信文章均按域名直连，详见[国内直连规则](rules/SOURCES.md)。[小火箭需单独导入分流配置](https://lemonnova.github.io/free-clash-nodes/#shadowrocket)。 |
| 语音通话或联机游戏连不上 | 公开免费节点（尤其是 HTTP 代理）通常不支持 UDP 转发，语音、游戏等依赖 UDP 的应用需另测支持 UDP 的节点。 |

### 本机复测：筛出你当前网络真正能用的线路

1. 在实际使用的宽带上运行[本机复测工具](https://github.com/lemonnova/free-clash-nodes/tree/main/tools/client)，默认检查两轮 Google 204 和首页。
2. 将生成的 `clash-local.yaml` 导入 Clash Verge（或其他 Mihomo 内核客户端）。工具会按本机延迟排序，并移除没有可用线路的地区。
3. 在[报告对比页](https://lemonnova.github.io/free-clash-nodes/#local)打开 `.local-report.json`，查看各地区通过数、最低延迟和失败原因。报告仅在浏览器本地读取。

> **隐私提示**：对比网络时标签可用 A、B 代替；交流时只摘录时段、条数等匿名汇总，请勿公开完整 JSON 报告、YAML 配置或检测截图。原始个人日志不会发布。

## 本轮记录与技术细则

**本轮记录（北京时间）**　三轮下载测速完成于 2027-01-02 21:17。2027-01-02 23:33 复核完成，首轮通过 64 条，两轮均通过 64 条。上一版 61 条中保留 57 条，另有 7 条恢复。 复测只检查当时的连通性，下载速度沿用完整测速结果。

<details>
<summary><strong>发布端测速与筛选细则</strong> · 门槛、复核节奏、命名规则与跨区候选口径</summary>

| 检查 | 入选条件 |
| --- | --- |
| 连接 | 两个 HTTPS 目标，5 次连接至少成功 4 次 |
| Google | 经节点访问 `https://www.google.com/generate_204` 返回 204，且首页返回正常的 200 页面 |
| 速度 | 连续三轮下载的中位数至少 0.5 MB/s，亚洲高速组至少 2.0 MB/s |
| 出口 | 以实测出口判定地区，排除中国大陆出口，同一已知出口保留一条 |

每天北京时间 **19:40** 开始抓取和完整测速，三轮下载集中在晚高峰。17:30、19:00、21:40、23:30 复核普通线路。首轮结束至少 20 秒后，用新连接复测通过者。两轮都通过 Google 204 和首页检查才入选。

下载测速源返回异常时，使用独立备用源重测受影响的线路。三轮速度样本来自同一测速源。多个测速源同时不可用时保留上一版的测速数据。

晚间复核从最近一次完整测速的合格线路中重新筛选。其他时段约每 4 小时复核上一轮晚间入选的线路。即使 Gemini 新候选预筛超时，已入选线路仍可独立复核。晚间淘汰的线路要在下次晚间复核或完整测速中重新通过。复核中断时保留上一版。各次检测时间和留存数量见[实测清单](NODES.md)。

本轮候选来自公开订阅源。 [来源审计](SOURCES.md)列出公开来源与解析结果。「上代复测」表示曾发布的线路本轮复测后继续入选。抓取可经本地代理，节点测试各自独立连接目标。

当前跨区自动包含 36 条候选、覆盖 14 个地区，其中 24 条连续入选且三轮达标，分布在 25 组入口。

跨区自动每 3 分钟用 Google 204 复查最多 36 条候选。选线时先覆盖各地区，兼顾不同协议和连续入选的线路，尽量分散共用账号与同一网段的入口。

入口按服务器地址分组。IPv4 取 /24，IPv6 取 /48，域名按完整主机名统计。同组线路有可能同时受影响，分组数只用来观察入口的集中程度。

“连续入选且三轮达标”指完整测速前已在订阅中，本次仍通过 Google 检查，双目标连接 5/5 成功，三轮下载每轮至少 0.5 MB/s。计数仅统计跨区候选。手机会按当前网络的实测延迟选线。

比较两条宽带时，请用同一份 YAML、相同轮数，尽量在相近时间完成全量检测。生成的配置是一次快照，换网络后可重新运行工具。

</details>

<details>
<summary><strong>分流规则、UDP 行为与开源许可</strong></summary>

五份 Clash 配置内置国内域名清单。局域网直连，Google、GitHub、OpenAI、Telegram、YouTube 等服务的明确域名走选定线路。微信、支付、视频等常用国内域名和 .cn 域名直连。从 Telegram 打开链接时也按目标域名分流。

阿里云、腾讯云的共享 CDN 可能同时服务境内外网站。规则先查大陆 IP，再匹配云服务商的网络编号（ASN），避免把同一网络内的国内地址送进代理。首次使用时内核可能下载地理数据库。

选中的节点不支持 UDP 时，需要代理的 UDP 请求会被拒绝。支持 TCP 回退的应用可以重新连接。语音、游戏等依赖 UDP 的服务需要可转发 UDP 的节点。

五份 YAML 使用派生规则。修改和再分发请参阅[派生配置说明](rules/DERIVED_CONFIGS.md)、[规则来源](rules/SOURCES.md)和 [GPL-2.0 许可](rules/LICENSE)。

</details>

> **安全提示**：节点由公开来源提供，可能随时失效。运营方可以看到连接目标、时间和流量大小，请避免通过免费节点处理敏感账号或重要数据。

<!-- dsh-gemini-v1 -->
## Gemini 独立选线

主配置（`clash.yaml`）和跨区自动（`sub/auto.yaml`）已内置「🚀 Gemini」专项分流，无需额外导入。本轮有 **3 条**专项线路通过复核，默认使用「🔄 Gemini 故障切换」，也可以在「🚀 Gemini」中手选线路或改为跟随「手动选择」。

<details>
<summary>适用服务、健康检查与独立订阅</summary>

主配置和自动选线版将 Gemini 网页、AI Studio、生成式 API、Antigravity 和 Cloud Code 的核心请求交给「🚀 Gemini」。普通 Google 搜索、账号登录、YouTube 和 ChatGPT 走常规规则。

有合格线路时，使用中约每 3 分钟检查一次健康状态，备用线路仅供手选。专项复核测试匿名网页访问和长连接，登录后的服务状态还取决于账号与网络环境。

[独立订阅](https://lemonnova.github.io/free-clash-nodes/gemini/gemini.yaml) · [专项实测](gemini/README.md) · [普通节点记录](alive.json)

</details>
