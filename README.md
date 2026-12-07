# free-clash-nodes

免费 Clash / mihomo 节点，**每个都实测过真实出网和真实带宽**，不按节点名里的地区或速度相信任何东西。

- 节点数：**125**（亚洲 16 个：香港 6、新加坡 2、日本 2、韩国 2、台湾 4）
- 测速：真实下载 3 轮取中位数，淘汰没有真实出网、3 轮里少于 2 轮真下到字节、或中位下行 < 0.1 MB/s 的节点
- 出口国：由 `cloudflare.com/cdn-cgi/trace` 的 `loc=` 实测得出，与节点名一致
- 最后更新：2026-12-07（北京时间）

## 直接订阅

| 客户端 | 地址 |
|---|---|
| Clash / mihomo / Verge / FlClash | `https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/clash.yaml` |
| Clash（纯订阅） | `https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.yaml` |
| v2rayN / Shadowrocket / NekoBox | `https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.b64` |
| 明文 URI 列表 | `https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/nodes.txt` |
| 机器可读实测数据 | `https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/alive.json` |
| **只要亚洲（16 个）** | `https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/asia.yaml` |
| 免费源清单（27 个） | `https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/SOURCES.md` |

`clash.yaml` 自带分流规则（CN 直连、其余走代理）和 10 个策略组；`sub/nodes.yaml` 只含节点与策略组，适合当第二个订阅叠加进现有配置。

## 策略组

| 组 | 类型 | 说明 |
|---|---|---|
| 🇭🇰 香港 / 🇸🇬 新加坡 / 🇯🇵 日本 / 🇰🇷 韩国 / 🇹🇼 台湾 | url-test | 该地区内自动选延迟最低的 |
| 🚀 亚洲自动 | url-test | 亚洲全部节点里自动选 |
| ⚡ 极速精选 | url-test | 按实测下行最快的 6 个 |
| 🔐 加密节点 | url-test | 排除 socks5 / http 明文传输 |
| ♻️ 全部自动 | url-test | 所有节点 |
| 🔯 手动选择 | select | 手动指定，含 DIRECT |

## 订阅源清单

27 个实测可抓取的公开源（含按国家切好的 HK / JP / SG / KR / TW 专用源）全部列在 [SOURCES.md](SOURCES.md)，
可以自己拿去当池子，也可以直接抓本仓库这一份已经验过的。

## 实测结果

见 [NODES.md](NODES.md)，含每个节点三轮的原始下行数字和被淘汰节点的原因。

## 使用方法

1. 复制上面的订阅地址，粘进客户端的「订阅 / 配置」页
2. 更新间隔建议 6 小时以内 —— 免费节点的生命周期常常只有几小时到几天
3. 连不上先点「更新订阅」，再在策略组里手动切一个节点试

## 必须说清楚的限制

- **这些是公开免费节点，随时会死。** 本仓库的更新只能保证「发布这一刻实测可用」，不能保证明天。
- **不要用它们登录任何重要账号。** 免费节点的运营者能看到你的流量元数据（目标域名、时间、流量大小），明文传输的 socks5/http 节点还能看到内容。银行、邮箱、公司 VPN 请走自建或付费线路。
- **速度会随时间剧烈波动。** 同一个节点在不同时段能差 10 倍以上。名字里的数字是中位数，不是承诺。
- 节点来源是公开订阅池的聚合去重，不包含任何私有或付费线路。

## 复现

整条链路只依赖 Python 3 与仓库自带的 `mihomo` 内核，七步全可复跑：

```bash
# 1 抓公开订阅源并合并去重（可按地区收窄，亚洲建议直接跑全量再筛）
python build.py --regions HK,JP,SG,KR,TW

# 2 用 mihomo 自己的解析器校验，剔掉字段非法/协议不支持的节点
python san_batch.py _pool.yaml _pool_clean.yaml 400

# 3 同名节点改名 —— mihomo 遇到重名会 fatal 退出，整池测速归零
python uniq_names.py _pool_clean.yaml _pool_uniq.yaml

# 4 延迟预筛：每个节点单独 GET /proxies/{name}/delay（不要用组级 delay，会严重低报）
python sweep.py _pool_uniq.yaml _sweep.json 32 4000 3
python alive.py _pool_uniq.yaml _sweep.json _alive.yaml --raw

# 5 真实出网：逐节点 PUT 切组，读 cloudflare trace 的 loc= 定真实出口国
python direct_probe.py _alive.yaml _egress.json 3

# 6 真实下行：8MB 下载 3 轮取中位数
python speed2.py _alive.yaml _egress.json _speed.json 6 3

# 7 按实测数据重建仓库文件（自动淘汰废节点、按出口国重命名、重算策略组）
CLASH_ALIVE=_alive.yaml CLASH_EGRESS=_egress.json CLASH_SPEED=_speed.json \
  python rebuild_v7.py repo
```
