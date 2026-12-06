# free-clash-nodes · 本地实测免费节点

每次更新都在本机用真实 mihomo 内核逐个跑通 HTTPS，**地区按 cloudflare trace 返回的实际出口国判定，不看节点名**（本次 127 个候选里 106 个名字与实际出口不符）。

## 订阅地址

| 格式 | 链接 |
|---|---|
| Clash / mihomo | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.yaml |
| base64（v2rayN / Shadowrocket） | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.b64 |
| 明文 URI | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.txt |
| 完整配置 | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/clash.yaml |

节点明细见 [NODES.md](NODES.md)。

---

## 1. 文件清单

| 文件 | 用途 |
|---|---|
| `clash.yaml` | 完整 Clash/mihomo 配置，导入即用（mixed-port 7890，控制台 127.0.0.1:9090） |
| `sub/nodes.yaml` | 纯订阅文件，粘进客户端「订阅」栏 |
| `sub/nodes.b64` | base64 订阅，v2rayN / Shadowrocket / Clash Verge 通用 |
| `sub/nodes.txt` | 明文 URI 列表，自己挑 |
| `alive.json` | 每个节点的实测证据（真实出口国 / 出口 IP / 带宽 / 延迟 / 原始节点名） |

**54 个节点**，7 个策略组：`🇭🇰 香港` / `🇸🇬 新加坡` / `🇹🇼 台湾` / `🚀 亚洲自动` / `⚡ 极速精选` / `♻️ 全部自动` / `🔯 手动选择`。

## 2. 实测结果

本机直连基线 **2.79 MB/s (22.3 Mbps)**，所以超过 3 MB/s 的数值是并发抖动，别当承诺。

### 亚洲（8 个，全部真实出口已验证）

| 节点 | 真实出口 | 带宽 | 延迟 | 协议 | 出口 IP |
|---|---|---|---|---|---|
| SG-01 | 🇸🇬 SG | 3.0 MB/s | 265ms | trojan | 38.244.148.146 |
| HK-01 | 🇭🇰 HK | 1.5 MB/s | 59ms | anytls | 203.218.76.22 |
| HK-02 | 🇭🇰 HK | 1.5 MB/s | 53ms | anytls | 112.118.37.232 |
| SG-02 | 🇸🇬 SG | 1.5 MB/s | 403ms | vless | 2407:d840:51:1::20a |
| TW-01 | 🇹🇼 TW | 1.0 MB/s | 98ms | anytls | 220.130.58.136 |
| TW-02 | 🇹🇼 TW | 0.9 MB/s | 80ms | anytls | 211.22.180.127 |
| TW-03 | 🇹🇼 TW | 0.9 MB/s | 89ms | anytls | 111.247.41.5 |
| HK-03 | 🇭🇰 HK | 0.2 MB/s | 104ms | vless | 200.181.82.226 |

注意 `SG-01`：这个节点的原始名字是 `US-01`，实际出口在新加坡 —— 它同时也是全表最快的真实新加坡出口。这就是为什么本仓库的地区列一律以 trace 结果为准。

### 非亚洲（速度更快，做兜底）

US 11 / NL 9 / DE 8 / FR 3 / SE 3 / CH 2 / RU 2 / CN 2 / EE 1 / GB 1 / ES 1 / FI 1 / PL 1 / CA 1。

最快的几个：`DE-01` ss 3.62 MB/s / `FR-01` anytls 3.34 / `DE-02` ss 3.29 / `NL-01` vless 2.83 / `SE-01` vless 2.77 / `EE-01` vless 2.54 / `CH-01` vless 2.52 / `NL-03` trojan 2.51。

## 3. 日本 / 韩国：没有

这不是没找源，是当下公开免费池里真没有能用的。证据链：

- 抓了 **89 个 JP/KR 相关订阅 URL**，只有 6 个还能访问，凑出 **125 个日本/韩国候选**（JP 83 / KR 29）
- 逐个用 mihomo 真实出网 → **0/125 通**
- 单节点诊断 `3.0.111.82:12972` → `connect error: context deadline exceeded`，服务器本身不通
- Au1rxx 那批 443 端口是开着的，看起来"活着"，但对 reality+ws 做三种变体（原样 / 去 ws / 去 reality）测试，**各 0/8 全灭** → 蜜罐式诱饵
- 全量 5305 个候选里韩国只捞到 1 个 0.34 MB/s 的 hysteria2，严格复测时同样 TLS 握手被掐，已剔除

## 4. 免费源清单（还活着的）

这些是本次实际抓到数据的源，可以自己加进订阅定期拉：

| 源 | 状态 |
|---|---|
| `ermaozi/get_subscribe` | 498 节点，亚洲占比最高，本次 HK/SG/TW 主力 |
| `anaer/Sub` | 1796 节点，量最大 |
| `free18/v2ray` | 207 节点 |
| `mahdibland/V2RayAggregator` | 201 节点 |
| `peasoft/NoMoreWalls` | 154 节点 |
| `Pawdroid/Free-servers` | 含 `static/sub_ja`（日本分区）、`static/sub_ko-KR`（韩国分区） |
| `Au1rxx/free-vpn-subscriptions` | `output/by-country/clash-{HK,JP,SG,KR,TW}.yaml` 按国家分文件 |
| `Barabama/FreeNodes` | `nodes/merged.yaml`、`fxrj.yaml` |
| `ripaojiedian/freenode` | `sub` / `clash` |
| `Leechuihui/FreeHarbor` | `all.txt` / `best.txt` |
| `ts-sf/fly` | `clash` + `addition/clash_1..7` |

已死（404）：`vveg26/get_proxy`、`mianfeifq/share`、`wx321627/ClashNode`、`Alvin9999/pac2`、`openrunner/clash-freenode`、`Flik6/getNode`、`mfuu/v2ray`、`aiboboxx/v2rayfree`、`snakem982/proxypool` 全系。

## 5. 自己重跑

```bash
cd D:\dsh-workspace\clash-pool

# 1) 抓源 + 解析 + 去重 + 地区归类
py -3 build.py --proxy http://127.0.0.1:10809 --regions HK,JP,SG,KR,TW,US,OTHER --no-test

# 2) 剔除 mihomo 拒绝的非法节点（自动按报错下标 pop）
py -3 sanitize.py _pool.yaml _pool_clean.yaml

# 3) 真实延迟（多实例并行，一实例一线程）
py -3 test2.py 12000 200 _pool_clean.yaml t2.json

# 4) 带宽（真实下载 10MB，mode=rule 才走 SEL）
py -3 speed.py _pool_clean.yaml t2.json speed.json 8 10000000 12

# 5) 真实出口国（决定地区，不看名字）
py -3 probe_all.py _pool_clean.yaml probe.json 6

# 6) 出初版配置
py -3 make_final2.py _pool_clean.yaml probe.json egress.json speed.json config.v1 0.05

# 7) 严格逐节点复验：确认 SEL 真的切过去了再打 trace
py -3 strict_check.py config.v1.yaml _strict.json

# 8) 只保留严格验证通过的节点，按真实出口国重建配置
py -3 make_v2.py config.v1.yaml _strict.json config.v1.alive.json config.v2.yaml

# 9) 生成订阅格式
py -3 mk_sub.py config.v2.yaml sub
```

## 6. 四个必须知道的坑

1. **`mode: global` 会让所有节点测同一个出口** — PUT `/proxies/SEL` 在 global 模式下无效，必须 `mode: rule` + `rules: MATCH,SEL`。第一次测出 123 个节点全是 3–4 MB/s 就是这个 bug。
2. **TCP 端口开着 ≠ 能用** — 657 个候选 TCP 探活过 152 个，真实出网只有 22 个。免费池 443 端口大面积开着但连不上，是诱饵特征。
3. **组级验证不算数** — url-test 组会自己挑节点，PUT 组名验证出来全是同一个出口。地区必须逐节点打 trace。
4. **忘了挂 ProxyHandler 会全部假通过** — `urllib.request.urlopen(url, context=ctx)` 不读系统代理，13 个节点全返回本机出口 IP，看起来 13/13 全通过。必须显式 `build_opener(ProxyHandler({"http": ..., "https": ...}))`，并在测之前轮询 `/proxies/SEL` 的 `now` 字段确认真的切过去了。

## 7. 环境依赖

- mihomo 内核：`mihomo/mihomo-windows-amd64-compatible.exe`（v1.19.34）
- `geoip.metadb` 放在工作目录（内核首次启动会去 GitHub 下，直连必超时）
- Python 3.12 + pyyaml
- 本机代理 127.0.0.1:10809 用于拉 GitHub raw（直连全超时）
# free-clash-nodes · 本地实测免费节点

每次更新都在本机用真实 mihomo 内核逐个跑通 HTTPS，地区按 cloudflare trace 的实际出口国判定，不看节点名。

## 订阅地址

| 格式 | 链接 |
|---|---|
| Clash / mihomo | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.yaml |
| base64（v2rayN / Shadowrocket） | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.b64 |
| 明文 URI | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.txt |
| 完整配置 | https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/clash.yaml |

节点明细见 [NODES.md](NODES.md)。

---


> 全部节点在本机用真实 mihomo 内核逐个跑通 HTTPS，地区按 **cloudflare trace 的实际出口国** 判定，不看节点名（节点名 100% 不可信，本次 127 个候选里 106 个名字与实际出口不符）。

## 1. 直接能用的文件

| 文件 | 用途 |
|---|---|
| `config.v1.yaml` | 完整 Clash/mihomo 配置，导入即用（mixed-port 7890，控制台 127.0.0.1:9090） |
| `sub/nodes.yaml` | 纯订阅文件，粘进客户端「订阅」栏 |
| `sub/nodes.b64` | base64 订阅，v2rayN / Shadowrocket / Clash Verge 通用 |
| `sub/nodes.txt` | 明文 URI 列表，自己挑 |
| `config.v1.alive.json` | 每个节点的实测证据（带宽/延迟/出口 IP/证据等级） |

67 个节点，7 个策略组：`HK 香港` / `SG 新加坡` / `KR 韩国` / `TW 台湾` / `ASIA-AUTO` / `FAST` / `MANUAL`。

## 2. 实测结果（这是本次唯一可信的数据）

本机直连基线 **2.79 MB/s (22.3 Mbps)**，所以超过 3 MB/s 的节点值是并发抖动，别当承诺。

### 亚洲

| 节点 | 地区 | 带宽 | 延迟 | 协议 | 出口 IP |
|---|---|---|---|---|---|
| HK-01 | 🇭🇰 | 3.05 MB/s | 55ms | hysteria2 | 203.218.76.22 |
| HK-02 | 🇭🇰 | 1.51 MB/s | 59ms | anytls | 203.218.76.22 |
| HK-03 | 🇭🇰 | 1.48 MB/s | 53ms | anytls | 112.118.37.232 |
| HK-04 | 🇭🇰 | 0.24 MB/s | 134ms | vless | — |
| HK-05 | 🇭🇰 | 0.20 MB/s | 104ms | vless | 200.181.82.226 |
| SG-01 | 🇸🇬 | 3.52 MB/s | 190ms | trojan | 128.1.186.182 |
| SG-02 | 🇸🇬 | 1.47 MB/s | 403ms | vless | 2407:d840:51:1::20a |
| SG-03 | 🇸🇬 | 0.06 MB/s | 192ms | vless | — |
| KR-01 | 🇰🇷 | 0.34 MB/s | 102ms | hysteria2 | — |
| TW-01 | 🇹🇼 | 2.04 MB/s | 60ms | vless | — |
| TW-02 | 🇹🇼 | 0.98 MB/s | 98ms | anytls | 111.252.183.154 |
| TW-03 | 🇹🇼 | 0.88 MB/s | 80ms | anytls | 61.224.77.42 |
| TW-04 | 🇹🇼 | 0.88 MB/s | 89ms | anytls | 111.247.41.5 |

### 非亚洲（速度更快，做兜底）

DE-01 ss 3.62 / FR-01 anytls 3.34 / DE-02 ss 3.29 / DE-03 vless 3.12 / US-01 trojan 3.01 / NL-01 vless 2.83 / SE-01 vless 2.77 / CN-01 wireguard 2.46

## 3. 日本节点：没有

这不是没找到源，是**当下公开免费池里真没有能用的**。证据：

- 抓了 89 个 JP/KR 相关订阅 URL，只有 6 个还能访问，凑出 **125 个日本/韩国候选**（JP 83 / KR 29）
- 逐个用 mihomo 真实出网 → **0/125 通**
- 单节点诊断 `3.0.111.82:12972` → `connect error: context deadline exceeded`，服务器本身不通
- Au1rxx 那批 443 端口是开着的，看起来"活着"，但对 reality+ws 做三种变体（原样 / 去 ws / 去 reality）测试，**各 0/8 全灭** → 蜜罐式诱饵

韩国只捞到 1 个 0.34 MB/s 的小水管（KR-01），能用但别指望速度。

## 4. 免费源清单（还活着的）

这些是本次实际抓到数据的源，可自己加进订阅定期拉：

| 源 | 状态 |
|---|---|
| `ermaozi/get_subscribe` | 498 节点，亚洲占比最高，本次 HK/SG/TW 主力 |
| `anaer/Sub` | 1796 节点，量最大 |
| `free18/v2ray` | 207 节点 |
| `mahdibland/V2RayAggregator` | 201 节点 |
| `peasoft/NoMoreWalls` | 154 节点 |
| `Pawdroid/Free-servers` | 含 `static/sub_ja`（日本分区）、`static/sub_ko-KR`（韩国分区） |
| `Au1rxx/free-vpn-subscriptions` | `output/by-country/clash-{HK,JP,SG,KR,TW}.yaml` 按国家分文件 |
| `Barabama/FreeNodes` | `nodes/merged.yaml`、`fxrj.yaml` |
| `ripaojiedian/freenode` | `sub` / `clash` |
| `Leechuihui/FreeHarbor` | `all.txt` / `best.txt` |
| `ts-sf/fly` | `clash` + `addition/clash_1..7` |

已死（404）：`vveg26/get_proxy`、`mianfeifq/share`、`wx321627/ClashNode`、`Alvin9999/pac2`、`openrunner/clash-freenode`、`Flik6/getNode`、`mfuu/v2ray`、`aiboboxx/v2rayfree`、`snakem982/proxypool` 全系、`ripaojiedian` 的 raw 直链。

## 5. 自己重跑

```bash
cd D:\dsh-workspace\clash-pool

# 1) 抓源 + 解析 + 去重 + 地区归类
py -3 build.py --proxy http://127.0.0.1:10809 --regions HK,JP,SG,KR,TW,US,OTHER --no-test

# 2) 剔除 mihomo 拒绝的非法节点（自动按报错下标 pop）
py -3 sanitize.py _pool.yaml _pool_clean.yaml

# 3) 真实延迟（多实例并行，一实例一线程）
py -3 test2.py 12000 200 _pool_clean.yaml t2.json

# 4) 带宽（真实下载 10MB，mode=rule 才走 SEL）
py -3 speed.py _pool_clean.yaml t2.json speed.json 8 10000000 12

# 5) 真实出口国（决定地区，不看名字）
py -3 probe_all.py _pool_clean.yaml probe.json 6

# 6) 出最终配置
py -3 make_final2.py _pool_clean.yaml probe.json egress.json speed.json config.v1 0.05

# 7) 生成订阅格式
py -3 mk_sub.py config.v1.yaml sub
```

## 6. 三个必须知道的坑

1. **`mode: global` 会让所有节点测同一个出口** — PUT `/proxies/SEL` 在 global 模式下无效，必须 `mode: rule` + `rules: MATCH,SEL`。我第一次测出 123 个节点全是 3–4 MB/s 就是这个 bug。
2. **TCP 端口开着 ≠ 能用** — 657 个候选 TCP 探活过 152 个，真实出网只有 22 个。免费池 443 端口大面积开着但连不上，是诱饵特征。
3. **组级验证不算数** — url-test 组会自己挑节点，PUT 组名验证出来全是同一个出口。地区必须逐节点打 trace。

## 7. 环境依赖

- mihomo 内核：`mihomo/mihomo-windows-amd64-compatible.exe`（v1.19.34）
- `geoip.metadb` 已放在工作目录（内核首次启动会去 GitHub 下，直连必超时）
- Python 3.12 + pyyaml
- 本机代理 127.0.0.1:10809 用于拉 GitHub raw（直连全超时）
