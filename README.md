# free-clash-nodes · 本地实测免费节点

每次更新都在本机用真实 mihomo 内核逐个跑通 HTTPS，**地区按 cloudflare trace 返回的实际出口国判定，不看节点名**（实测中大量节点名字与实际出口不符，本次 21 个里也有名字标 US 实际落 HK 的）。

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
| `alive.json` | 每个节点的实测证据（真实出口国 / 出口 IP / 带宽 / 延迟 / 协议 / 原始节点名） |

**21 个节点**，10 个策略组：

`🇭🇰 香港`(2) / `🇸🇬 新加坡`(1) / `🇯🇵 日本`(2) / `🇰🇷 韩国`(2) / `🇹🇼 台湾`(3) / `🚀 亚洲自动` / `⚡ 极速精选` / `🔐 加密节点` / `♻️ 全部自动` / `🔯 手动选择`

> `🔐 加密节点` 只含加密协议（vless/trojan/ss/anytls/hysteria/vmess），不含裸 http/socks5。
> `♻️ 全部自动` 同样只含加密节点 —— 裸代理不能进默认路径。

## 2. 实测结果

本机直连基线 **2.79 MB/s (22.3 Mbps)**，超过 3 MB/s 的数值是多流并发抖动，别当承诺。

### 亚洲（10 个，全部真实出口已验证）

| 节点 | 真实出口 | 带宽 | 延迟 | 协议 | 出口 IP | colo |
|---|---|---|---|---|---|---|
| SG-01 | 🇸🇬 SG | 2.59 MB/s | 209ms | http | 178.171.23.238 | SIN |
| KR-01 | 🇰🇷 KR | 2.77 MB/s | 553ms | vless | 151.245.106.49 | NRT |
| JP-01 | 🇯🇵 JP | 2.38 MB/s | 896ms | socks5 | 103.248.150.238 | NRT |
| HK-01 | 🇭🇰 HK | 1.51 MB/s | 59ms | anytls | 203.218.76.22 | HKG |
| HK-02 | 🇭🇰 HK | 1.48 MB/s | 53ms | anytls | 112.118.37.232 | HKG |
| TW-01 | 🇹🇼 TW | 0.98 MB/s | 98ms | anytls | 220.130.58.136 | KHH |
| TW-02 | 🇹🇼 TW | 0.88 MB/s | 80ms | anytls | 211.22.180.127 | KHH |
| TW-03 | 🇹🇼 TW | 0.88 MB/s | 89ms | anytls | 60.249.85.31 | TPE |
| JP-02 | 🇯🇵 JP | 0.28 MB/s | 251ms | vless | 141.147.162.33 | NRT |
| KR-02 | 🇰🇷 KR | 0.26 MB/s | 2311ms | socks5 | 121.169.46.116 | ICN |

注意 `KR-01`：colo 显示 NRT 但 `loc=KR` —— Cloudflare 的 colo 是边缘节点位置，`loc` 才是出口国家，两者不一致时以 `loc` 为准。

### 端到端复验

不是只测本地生成的配置，而是把 `sub/nodes.yaml` **从本仓库下载回来**，重新包成 mihomo 配置再逐个起独立内核跑：

```
py -3 e2e_test.py e2e/sub_downloaded.yaml e2e_result.json
```

本次逐节点验证结果：**21/21 全部真实出网**，出口国与 `alive.json` 标注 100% 一致。

### 非亚洲（速度更快，做兜底）

| 节点 | 出口 | 带宽 | 协议 | 出口 IP |
|---|---|---|---|---|
| DE-01 | 🇩🇪 DE | 3.62 MB/s | ss | 163.123.193.23 |
| NL-01 | 🇳🇱 NL | 2.54 MB/s | vless | 82.22.146.190 |
| GB-01 | 🇬🇧 GB | 2.51 MB/s | vless | 89.125.212.188 |
| ES-01 | 🇪🇸 ES | 2.48 MB/s | vless | 76.164.203.38 |
| RU-01 | 🇷🇺 RU | 2.42 MB/s | vless | 2a09:bac5:5157:18fa::27d:112 |
| NL-02 | 🇳🇱 NL | 2.16 MB/s | vless | 2a00:b703:fff1:209::1 |
| US-01 | 🇺🇸 US | 1.64 MB/s | anytls | 172.245.106.236 |
| DE-02 | 🇩🇪 DE | 1.58 MB/s | ss | 163.123.193.24 |
| US-02 | 🇺🇸 US | 1.23 MB/s | trojan | 198.200.57.141 |
| US-03 | 🇺🇸 US | 1.13 MB/s | trojan | 198.200.57.141 |
| DE-03 | 🇩🇪 DE | 0.87 MB/s | hysteria | 185.255.115.58 |

## 3. 日本节点到底有没有

**有，但极少，而且几乎都不是加密协议。** 这是本次最花时间的部分，证据链完整列出：

1. 两批共 **81 个公开订阅源**全量抓取，本地缓存到 `cache/` `cache2/`。
2. 合并去重后 **16801 个全协议候选**（**刻意保留 http/socks5** —— 日本出口恰好是裸 socks5，通用池"剔除裸代理"的做法会直接把日本藏掉，这是上一版结论错误的原因）。
3. `mihomo -t` 分块校验，剔除配置非法的 2643 个，剩 14161 个。
4. 512 并发 per-node delay 探测（8 秒超时）→ **118 个可达**。
5. 逐个起独立内核做真实出网 → **79 个真的能出去**，其中 **JP 1 个、KR 1 个**。
6. 另对 151 个 JP/KR 专项候选做 **25 秒超时**复扫，仍只有 3 个可达 → 证明不是超时误判。
7. 换第二批 39 个源重抓，新增 **JP 2 个 / KR 2 个 / SG 1 个**。

其中 `KR-01`（vless + reality，2.77 MB/s）和 `SG-01`（2.59 MB/s）是目前亚洲最快的两个。

### 假节点识别（重要）

`official.tokyometropolis.*.ua:2053`、`official.seoulcityhall.com.ua:2053` 这一批 trojan 节点：

- 名字带 JP/KR，延迟探测**能通**（sweep 显示 8/105 可达）
- 真实出网 **0/8 全部 `SSL: WRONG_VERSION_NUMBER`**
- 判定为诱饵

**唯一可信的判定标准：能不能真的拉回 cloudflare trace。** 端口开着、延迟通，都不算数。

## 4. 免费源清单（本次实际抓到数据的）

| 源 | 本次产出 |
|---|---|
| `mahdibland/V2RayAggregator` (`Eternity.yml` / `sub_merge.txt`) | 4350 节点，量最大 |
| `anaer/Sub` | 1796 节点 |
| `solispirit/…` | 12238 节点 |
| `barry-far/V2ray-Configs` | 8724 节点 |
| `LalatinaHub/Mineral` | 8256 节点 |
| `Au1rxx/free-vpn-subscriptions` | `output/by-country/clash-{HK,JP,SG,KR,TW}.yaml` 按国家分文件，含 b64 版 |
| `ermaozi/get_subscribe` | 437 节点，亚洲占比高 |
| `MatinGhanbari/v2ray-configs` | 197 节点 |
| `Pawdroid/Free-servers` | 含 `static/sub_ja`、`static/sub_ko-KR` 分区 |
| `ripaojiedian/freenode` | `sub` / `clash` |
| `Barabama/FreeNodes` | `nodes/merged.yaml`、`cfmem.yaml` |
| `peasoft/NoMoreWalls` | 154 节点 |
| `free18/v2ray` | 246 节点 |

已死（404 / URLError）：`vveg26/get_proxy`、`mianfeifq/share`、`wx321627/ClashNode`、`Alvin9999/pac2`、`openrunner/clash-freenode`、`Flik6/getNode`、`mfuu/v2ray`、`aiboboxx/v2rayfree`、`aiboboxx/clashfree`、`snakem982/proxypool` 全系、`Epodonios/v2ray-configs` 全系、`patterniha`、`ebrasha`。

## 5. 自己重跑

```bash
cd D:\dsh-workspace\clash-pool

# 1) 并发抓源到本地缓存（磁盘缓存，重跑不重复下载）
py -3 harvest.py fetch sources.json cache 12
py -3 harvest.py fetch sources2.json cache2 14

# 2) 从缓存重建池（--raw 保留 http/socks5，找日本必须用）
py -3 harvest_all.py _all_raw.yaml --raw

# 3) 分块校验，剔除 mihomo 拒绝的非法节点
py -3 san_batch.py _all_raw.yaml _all_clean.yaml 400

# 4) 512 并发 per-node delay 探测
py -3 sweep.py _all_clean.yaml _sw.json 512 8000 8

# 5) 抽可达节点成独立配置
py -3 alive.py _all_clean.yaml _sw.json _alive.yaml --raw

# 6) 真实出网 + 真实出口国（这一步才算数）
py -3 direct_probe.py _alive.yaml _dp.json 3

# 7) 逐节点起独立内核复验 + 记出口 IP
py -3 nodetest_all.py config.v5.yaml _nt.json

# 8) 组装最终配置（组级策略）
py -3 build_v4.py config.v5

# 9) 组级验证：每组独占端口 + 等 now 就绪
py -3 group_test.py config.v5.yaml

# 10) 生成订阅格式 + 重建 repo 目录
py -3 make_repo.py repo config.v5
```

## 6. 六个必须知道的坑

1. **`mode: global` 会让所有节点测同一个出口** — PUT `/proxies/SEL` 在 global 模式下无效，必须 `mode: rule` + `rules: MATCH,SEL`。第一次测出 123 个节点全是 3–4 MB/s 就是这个 bug。

2. **TCP 端口开着 ≠ 能用** — 657 个候选 TCP 探活过 152 个，真实出网只有 22 个。免费池 443 端口大面积开着但连不上，是诱饵特征。

3. **`fallback` DNS 会掐死一半的组** — 这是本次最隐蔽的 bug。带 `fallback: [https://1.1.1.1/dns-query, https://dns.google/dns-query]` 的 fake-ip 配置下，HK/SG/TW/亚洲自动 全部 `SSL: UNEXPECTED_EOF_WHILE_READING`，而逐节点测试（临时配置没有 dns 段）却全部通过。5 个 DNS 变体 × 6 个亚洲组的矩阵测试结果：

   ```
   fakeip-doh-fallback    2/6   ← 有 fallback 就坏
   fakeip-udp             6/6
   fakeip-doh-only        6/6   ← 去掉 fallback 就好
   redirhost              6/6
   none                   6/6
   ```

   修复：删掉 `fallback` 整段。**单节点通过 ≠ 组能用，两边矛盾时先查 DNS。**

4. **组级验证要换内核，不能 PUT 组名** — url-test 组会自己挑节点，PUT `/proxies/<组名>` 一律 400，而 select 组的 `now` 也不代表流量真的走了它。正确做法是给每个组单独写一份 `rules: [MATCH,<组名>]` 的临时配置、**起一个全新内核、每组独占端口**，等 `now` 有值再打 trace。否则上一轮残留的内核会应答 `/version`，把结果记到错误的组上。

   ```
   py -3 group_test.py config.v5.yaml
   🇭🇰 香港     OK loc=HK ip=203.218.76.22    colo=HKG
   🇸🇬 新加坡   OK loc=SG ip=178.171.23.238   colo=SIN
   🇯🇵 日本     OK loc=JP ip=141.147.162.33   colo=NRT
   🇰🇷 韩国     OK loc=KR ip=121.169.46.116   colo=ICN
   🇹🇼 台湾     OK loc=TW ip=220.130.58.136   colo=KHH
   🚀 亚洲自动  OK loc=TW ip=220.130.58.136   colo=KHH
   ⚡ 极速精选  OK loc=KR ip=151.245.106.49   colo=NRT
   🔐 加密节点  OK loc=HK ip=112.118.37.232   colo=HKG
   ♻️ 全部自动  OK loc=HK ip=112.118.37.232   colo=HKG
   🔯 手动选择  OK loc=HK ip=112.118.37.232   colo=HKG
   working groups: 10 / 10
   ```

5. **忘了挂 ProxyHandler 会全部假通过** — `urllib.request.urlopen(url, context=ctx)` 不读系统代理，13 个节点全返回本机出口 IP，看起来 13/13 全通过。必须显式 `build_opener(ProxyHandler({"http": ..., "https": ...}))`，并在测之前轮询 `/proxies/SEL` 的 `now` 字段确认真的切过去了。

6. **`/group/{name}/delay` 在大组上会严重漏报** — 对 14102 个节点的一次 sweep 只报 1/882 存活，完全失真。只有 per-node `/proxies/{name}/delay` 可信。

## 7. 环境依赖

- mihomo 内核：`mihomo/mihomo-windows-amd64-compatible.exe`（v1.19.34）
- `geoip.metadb` 放在工作目录（内核首次启动会去 GitHub 下，直连必超时）
- Python 3.12 + pyyaml
- 本机代理 127.0.0.1:10809 用于拉 GitHub raw（直连全超时）

## 8. 免责

节点全部来自公开免费订阅源，本仓库只做**筛选与实测**，不托管、不运营任何节点。免费节点随时会失效，也可能被第三方记录流量 —— **不要用它们登录重要账号、不要传输敏感数据**。需要稳定与安全请自行购买正规服务。
