<div align="center">

<h1>每日免费 Clash 节点池</h1>
<p>杭州移动实测 · 本机复测 · 跨网络报告对比</p>
<p><a href="https://lemonnova.github.io/free-clash-nodes/"><strong>🌐 打开节点池首页，查看状态、筛选结果并复制订阅</strong></a></p>
<p><a href="https://github.com/lemonnova/free-clash-nodes/blob/main/status.json">运行状态</a>　·　<a href="https://github.com/lemonnova/free-clash-nodes/blob/main/NODES.md">实测清单</a>　·　<a href="https://github.com/lemonnova/free-clash-nodes/blob/main/SOURCES.md">来源审计</a>　·　<a href="https://github.com/lemonnova/free-clash-nodes/tree/main/rules">规则与许可</a></p>
</div>

> 本仓库不运营节点。节点来自公开订阅源，可能随时失效。请勿用免费节点处理敏感账号或重要数据。

## 快速使用

### Clash / Mihomo

在客户端添加一条远程配置订阅，粘贴以下地址。也可以打开网页，使用订阅卡片上的复制按钮。

```text
https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/clash.yaml
```

在「手动选择」里选地区，默认使用该地区第一条健康的线路。展开地区组可指定单个节点，点回「自动切换 · 地区名」即可恢复同地区故障转移。

例如选「美国」后，展开「美国」可选「自动切换 · 美国」或任意美国节点。自动模式按实测顺序检查，全部失效时可手动改选其他地区。Gemini 单独选线。

若多个地区超时，可单独导入[本地自动选线版](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/auto.yaml)，在「手动选择」中选「跨区自动」。Mihomo 在使用端按 Google 204 延迟择优，每 3 分钟复查最多 36 条候选。手选地区后仅在该区切换。

跨区候选先覆盖不同地区，再优先选择登录凭据不同的线路，兼顾地区和协议分布。这样能减少同一组凭据失效时受影响的候选数。无账号的线路按协议和服务器区分。

### 在自己的宽带上复测

发布端使用杭州移动。同一个节点换到杭州电信、联通或校园网，连通性和延迟都可能变化。节点名称里的速度档来自发布端。

1. 在实际使用的电脑上运行[本机复测工具](https://github.com/lemonnova/free-clash-nodes/tree/main/tools/client)。默认逐条检查 Google 204 和首页，首轮通过后再测一轮。专项线路还要检查两个 Gemini 网页入口。
2. 在 Clash Verge 里导入生成的 `clash-local.yaml`。工具按本机延迟重排地区内的线路，移除没有可用线路的地区。配置是本次快照，换网络后可以重新生成。
3. 在[报告对比页](https://lemonnova.github.io/free-clash-nodes/#local)选择 `.local-report.json` 查看地区通过数、延迟和失败原因。报告只在浏览器里读取。跨网络比较时，请在两台电脑上使用同一份 YAML 文件、相同轮数，尽量同时完成全量检测。

### v2rayN / v2rayNG

添加订阅时选择 **Base64** 类型。v2rayN 可按下方地址添加订阅分组。

```text
https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn.b64
```

只收录 v2rayN 支持的七种协议。HTTP 与 HTTPS 节点请使用 Clash / Mihomo 配置。

## 订阅选择

链接可直接打开。需要便捷复制时，请使用[网页订阅面板](https://lemonnova.github.io/free-clash-nodes/)。

| 文件 | 适合用途 | 内容说明 |
|---|---|---|
| [clash.yaml](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/clash.yaml) | Clash / Mihomo 主配置 | 节点、分流规则与 Gemini 选线 |
| [sub/auto.yaml](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/auto.yaml) | 本地自动选线 | 跨区自动择优、地区和用途组故障转移 |
| [sub/nodes.yaml](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.yaml) | 完整实测清单 | 全部合格节点与规则，不含 Gemini 专项选线 |
| [sub/asia.yaml](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/asia.yaml) | 亚洲地区 | 港、日、新、韩、台、澳节点 |
| [sub/asia-fast.yaml](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/asia-fast.yaml) | 亚洲高速筛选 | 以三轮测速中位数筛选的高速节点 |
| [sub/nodes.txt](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.txt) | URI 文本 | 每行一条节点链接，不包含分流规则 |
| [sub/nodes.b64](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.b64) | Base64 文本 | 节点链接的 Base64 编码，不包含分流规则 |
| [sub/v2rayn.b64](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn.b64) | v2rayN | Base64 格式的兼容节点 |
| [sub/v2rayn-asia.b64](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn-asia.b64) | v2rayN 亚洲 | 港、日、新、韩、台、澳节点 |

订阅条目数与当前节点状态会变化。请以[运行状态](https://github.com/lemonnova/free-clash-nodes/blob/main/status.json)、[实测清单](https://github.com/lemonnova/free-clash-nodes/blob/main/NODES.md)和网页显示为准。

---

## 如何抓取与测试

每天约 07:30（北京时间）尝试运行更新。执行更新的电脑需要开机并联网。任务失败时会保留上一版，并在状态文件标注情况。节点可能在两次检测之间失效。

普通节点距上次检测满 4 小时后，在下一次成功的 Gemini 定时更新后尝试复核 Google 204 和首页。复核覆盖最近一次完整测速的全部合格节点，恢复连通的线路可以重新入选。下载速度和出口地区保留原测量时间，复核时间与数量见 [运行状态](https://github.com/lemonnova/free-clash-nodes/blob/main/status.json) 的 `google_recheck`。

测试在杭州移动网络完成。每个候选节点须通过双 HTTPS 目标连通检查，五次连接至少成功四次，并通过连续三轮下载测速。最低速度为 0.5 MB/s，高速组门槛为 2.0 MB/s。详细结果见 [实测清单](https://github.com/lemonnova/free-clash-nodes/blob/main/NODES.md)。

本机抓取订阅源时可以使用本地代理，节点测速不经该上游代理。出口地区依据实测结果，来自中国大陆的节点会排除。

来源仓库、解析结果及单个节点的出处均见[来源审计](https://github.com/lemonnova/free-clash-nodes/blob/main/SOURCES.md)。节点由各上游作者或其上游维护者发布，本站只做收集、筛选、测速和整理。本轮从公开订阅源抓取候选。

---

## 路由与安全说明

YAML 配置包含 OpenAI、Telegram、YouTube 等服务规则。常规流量按本地直连、中国直连及手动选择策略分流。共享域名、ASN 和进程规则可能匹配到相关服务以外的流量。Mihomo 首次使用 ASN 或 GEOIP 规则时可能下载数据库。

所有节点须经自身线路访问 Google。实测要求 `https://www.google.com/generate_204` 返回 204，且 Google 首页正常打开。地区自动切换也使用这个 204 地址。Gemini 专项另行检查应用页面和长连接。

节点链接只包含节点信息，不包含分流规则。HTTPS 网站内容仍由 TLS 加密，但节点可能看到连接目标、时间和流量大小。请避免在免费节点上使用敏感账号。

VLESS 或 VMess 若依赖跳过 TLS 证书校验才可连接，不会被导出为分享链接，以免降低客户端的证书安全设置。

节点名称采用「中文地区 + 速度档 + 稳定身份」，例如 `香港 1-3MB/s 20d737`。速度档为 <1、1-3、3-6、6-10、10+ MB/s，按下限含、上限不含的区间划分。同一档内重测不会改名。精确中位速度见实测清单的「中位 MB/s」列。

规则来源与修改记录见 [规则来源](https://github.com/lemonnova/free-clash-nodes/blob/main/rules/SOURCES.md)、[派生配置说明](https://github.com/lemonnova/free-clash-nodes/blob/main/rules/DERIVED_CONFIGS.md)。GPL-2.0 文本见 [许可文本](https://github.com/lemonnova/free-clash-nodes/blob/main/rules/LICENSE)。

## 国内网络备用入口

GitHub 原始订阅优先。网络无法访问时可尝试第三方转发地址。转发服务可能不可用、限速或缓存旧内容，实际状态以网页和原始订阅为准。

<details>
<summary>查看备用地址和测速筛选细则</summary>

| 文件 | 备用地址 |
|---|---|
| `clash.yaml` | [备用地址](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/clash.yaml) |
| `sub/auto.yaml` | [备用地址](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/auto.yaml) |
| `sub/asia.yaml` | [备用地址](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/asia.yaml) |
| `sub/asia-fast.yaml` | [备用地址](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/asia-fast.yaml) |
| `sub/nodes.yaml` | [备用地址](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.yaml) |
| `sub/nodes.txt` | [备用地址](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.txt) |
| `sub/nodes.b64` | [备用地址](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.b64) |
| `sub/v2rayn.b64` | [备用地址](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn.b64) |
| `sub/v2rayn-asia.b64` | [备用地址](https://gh-proxy.com/https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/v2rayn-asia.b64) |

备用地址格式为 `https://gh-proxy.com/` 加上对应 GitHub 原始订阅地址。

### 优选分组的筛选标准

主配置内的优选组会综合连接成功率、Google 可达性、HTTPS 响应和下载表现。亚洲精选范围为港、日、新、韩、台、澳。每次检测的分组数量和节点情况以实测清单为准。

### 来源与节点名称

节点可能同时出现在多个公开来源中。逐条来源记录见来源审计表，「上代复测」表示节点来自上一轮已发布池，并在本轮重新测试后继续保留。

测速速度以三轮结果的中位数记录。节点名称中的速度档为便于识别的区间值，精确值见实测清单。

## 规则与许可

五份 YAML 配置包含规则的派生内容。修改与再分发说明见 [派生配置说明](https://github.com/lemonnova/free-clash-nodes/blob/main/rules/DERIVED_CONFIGS.md)，上游规则来源见 [规则来源](https://github.com/lemonnova/free-clash-nodes/blob/main/rules/SOURCES.md)，许可文本见 [GPL-2.0](https://github.com/lemonnova/free-clash-nodes/blob/main/rules/LICENSE)。

</details>

<!-- dsh-gemini-v1 -->
## Gemini 独立选线

主订阅 `clash.yaml` 内含 Gemini 专项分流。Gemini 网页、AI Studio、生成式 API、Antigravity 和 Cloud Code 的核心请求走「🚀 Gemini」。普通 Google 搜索、账号登录、YouTube 和 ChatGPT 继续使用主配置的常规规则。

通过专项复核时，Gemini 默认使用「🔄 Gemini 故障切换」。可改为手选单条线路，也可切回「手动选择」。配置使用时约每 3 分钟检查健康状态。备用线路供手动挑选，不计入专项合格线路数量。

如果本轮没有专项合格线路，Gemini 会跟随主配置的手动选择。可选线路此时尚未通过 Gemini 专项确认。测试只验证匿名连通与性能，不能保证登录后的账号或服务可用。

普通节点及测速证据见 `sub/nodes.yaml`、`alive.json` 和 `NODES.md`。主订阅 `clash.yaml` 和自动选线版 `sub/auto.yaml` 均收录专项新增线路，供 Gemini 独立选线。另有独立订阅 `gemini/gemini.yaml`。
