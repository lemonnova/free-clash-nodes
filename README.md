# free-clash-nodes

免费 Clash / mihomo 节点，**每个都实测过真实出网和真实带宽**，不按节点名里的地区或速度相信任何东西。

- 节点数：**117**（亚洲 9 个：香港 1、台湾 4、日本 2、新加坡 2）
- 亚洲实测下行（MB/s，3 轮中位数）：HK-01 **4.05** / TW-01 **2.42** / JP-01 **2.40** / TW-03 **2.03** / SG-02 **1.32** / TW-02 **0.96** / TW-04 **0.70** / JP-02 **0.44** / SG-01 **0.12**
- 测速线路：**杭州移动家宽直连**，mihomo 内核自己拨号（不走本机任何上游代理），数字就是浙江移动到该节点的真实下行
- 出口国：由 `cloudflare.com/cdn-cgi/trace` 的 `loc=` 实测得出，与节点名一致（原始订阅里写的地区经常是假的）
- 淘汰标准：没有真实出网，或 3 轮里少于 2 轮真的下载到字节，或中位下行 < 0.1 MB/s
- 最后更新：**2026-12-07 14:41（北京时间）**；全池 16078 条从 99 个源重新抓取后重测，发布前又对全部节点复测一轮真实出网，掉线的直接剔除
- 配置自带 DNS（`proxy-server-nameserver` 指境外 DNS）——删掉它会有相当一部分域名节点握手直接 EOF，原因见文末

## 直接订阅

| 客户端 | 地址 |
|---|---|
| Clash / mihomo / Verge / FlClash | `https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/clash.yaml` |
| Clash（纯订阅） | `https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.yaml` |
| v2rayN / Shadowrocket / NekoBox | `https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.b64` |
| 明文 URI 列表 | `https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.txt` |
| **只要亚洲（9 个）** | `https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/asia.yaml` |
| 亚洲 URI / base64 | `.../main/asia/nodes.txt`、`.../main/asia/nodes.b64` |
| 机器可读实测数据 | `https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/alive.json` |
| 源清单（55 可用 / 44 失效） | `https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/SOURCES.md` |

`clash.yaml` 自带分流（`GEOIP,CN` 直连，其余走代理）和策略组；`sub/nodes.yaml` 只含节点，适合当第二个订阅叠加进现有配置。

## 策略组

| 组 | 类型 | 说明 |
|---|---|---|
| `PROXY` | select | 总入口，默认指向 `AUTO` |
| `AUTO` | url-test | 全部 117 个里自动选延迟最低 |
| `ASIA` | url-test | 亚洲 9 个里自动选 |
| `HK` | url-test | 香港 1 个里自动选 |
| `TW` | url-test | 台湾 4 个里自动选 |
| `JP` | url-test | 日本 2 个里自动选 |
| `SG` | url-test | 新加坡 2 个里自动选 |
| `OTHER` | select | 其余 108 个 |

> 没有 `KR` 组：两轮抓取里进过实测的韩国节点全部在复测时掉线。

## 实测结果

见 [NODES.md](NODES.md)：每个节点的出口 IP、协议、各轮下行原始数字。

## 使用方法

1. 复制上面的订阅地址，粘进客户端的「订阅 / 配置」页
2. 更新间隔建议 6 小时以内 —— 免费节点生命周期常常只有几小时到几天
3. 连不上先「更新订阅」，再在策略组里手动切一个节点试

## 必须说清楚的限制

- **公开免费节点，随时会死。** 本仓库只保证「发布这一刻实测可用」，不保证明天。
- **别用它们登录重要账号。** 运营者能看到流量元数据；明文 socks5 / http 节点还能看到内容。银行、邮箱、公司 VPN 走自建或付费线路。
- **速度随时段剧烈波动。** 名字里的数字是中位数，不是承诺。
- 来源是公开订阅池的聚合去重，不含任何私有或付费线路。

## 一个必须知道的坑

部分节点（尤其 anytls 系列）**服务器地址是域名**，且域名被国内 DNS 污染。若配置的 `dns.nameserver` 只有 `223.5.5.5` / `119.29.29.29`，内核会拿污染结果去连，表现为：

```
URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol>
```

看起来像节点死了，其实节点好好的。本仓库配置固定带这段：

```yaml
dns:
  enable: true
  enhanced-mode: fake-ip
  nameserver: [https://1.1.1.1/dns-query, https://8.8.8.8/dns-query]
  proxy-server-nameserver: [1.1.1.1, 8.8.8.8]   # ← 关键
```

## 复现（七步全可跑）

```bash
# 1 抓公开源到缓存目录
python harvest.py fetch sources_fresh.json cache_f8 16

# 2 合并去重成池（丢 http/socks5 明文节点）
python harvest.py pool cache_f8 _pool.yaml sources_fresh.json

# 3 ss cipher 白名单预筛 —— 不做这步，一个非法 cipher 会让整个内核 fatal 退出
python cipher_filter.py _pool.yaml _pool2.yaml

# 4 用 mihomo 自己的解析器校验
python san_batch.py _pool2.yaml _pool_clean.yaml 300

# 5 延迟预筛：每节点单独 GET /proxies/<name>/delay（组级 delay 会严重低报）
python sweep.py _pool_clean.yaml _sweep.json 400 4000 8
python alive.py _pool_clean.yaml _sweep.json _alive.yaml --raw

# 6 真实出网：逐节点 PUT 切组，读 cloudflare trace 的 loc= 定真实出口国
python direct_probe.py _alive.yaml _egress.json 3

# 7 真实下行 8MB×3 轮，再按实测重建仓库
python speed2.py _alive.yaml _egress.json _speed.json 6 3
python mk7.py _alive.yaml _egress.json repo _speed.json
python mk_sub.py repo/clash.yaml repo/sub
python mk7_asia.py repo _egress.json
python mk8_docs.py repo _egress.json _speed.json
```
