# 免费订阅源清单（实测可抓取的 27 个）

本仓库的节点全部来自下面这些公开源。**源本身不代表节点能用**——下表 nodes 是抓到的条目数，
实际存活率普遍在 0.1%–2% 之间（9157 条里最终只有 125 个通过真实出网+带宽双重验证）。

| # | 源 | 条目 | 地址 |
|---|---|---|---|
| 1 | a42-barifar-ss | 2129 | https://raw.githubusercontent.com/barry-far/V2ray-Config/main/Splitted-By-Protocol/ss.txt |
| 2 | a15-anaer2 | 1796 | https://raw.githubusercontent.com/anaer/Sub/main/clash.yaml |
| 3 | a40-barifar-vmess | 677 | https://raw.githubusercontent.com/barry-far/V2ray-Config/main/Splitted-By-Protocol/vmess.txt |
| 4 | a57-youfoundamin2 | 552 | https://raw.githubusercontent.com/youfoundamin/V2rayCollector/main/mixed_iran.txt |
| 5 | a12-w1770-jp | 542 | https://raw.githubusercontent.com/w1770946466/Auto_proxy/main/Long_term_subscription_num |
| 6 | a26-barabama-clashmeta | 515 | https://raw.githubusercontent.com/Barabama/FreeNodes/main/nodes/clashmeta.yaml |
| 7 | a11-ermaozi-jp | 406 | https://raw.githubusercontent.com/ermaozi/get_subscribe/main/subscribe/v2ray.txt |
| 8 | a41-barifar-trojan | 323 | https://raw.githubusercontent.com/barry-far/V2ray-Config/main/Splitted-By-Protocol/trojan.txt |
| 9 | a3-au1rxx-sg-clash | 270 | https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/clash-SG.yaml |
| 10 | a30-mahdi-eternity-yml | 201 | https://raw.githubusercontent.com/mahdibland/V2RayAggregator/master/Eternity.yml |
| 11 | a16-ts-sf-2 | 200 | https://raw.githubusercontent.com/ts-sf/fly/main/addition/clash_2 |
| 12 | a17-ts-sf-3 | 200 | https://raw.githubusercontent.com/ts-sf/fly/main/addition/clash_3 |
| 13 | a18-ts-sf-4 | 200 | https://raw.githubusercontent.com/ts-sf/fly/main/addition/clash_4 |
| 14 | a19-ts-sf-5 | 200 | https://raw.githubusercontent.com/ts-sf/fly/main/addition/clash_5 |
| 15 | a56-mahdi-ssagg-eternity | 200 | https://raw.githubusercontent.com/mahdibland/ShadowsocksAggregator/master/Eternity.txt |
| 16 | a43-matin-mix | 175 | https://raw.githubusercontent.com/MatinGhanbari/v2ray-configs/main/subscriptions/v2ray/subs/sub1.txt |
| 17 | a1-au1rxx-jp-clash | 137 | https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/clash-JP.yaml |
| 18 | a10-au1rxx-jp-b64 | 137 | https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/v2ray-base64-JP.txt |
| 19 | a2-au1rxx-hk-clash | 122 | https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/clash-HK.yaml |
| 20 | a4-au1rxx-kr-clash | 34 | https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/clash-KR.yaml |
| 21 | a5-au1rxx-tw-clash | 32 | https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/clash-TW.yaml |
| 22 | a52-passcro2 | 27 | https://raw.githubusercontent.com/zhangkaiitugithub/passcro/main/speednodes.yaml |
| 23 | a14-ripao-clash2 | 22 | https://raw.githubusercontent.com/ripaojiedian/freenode/main/clash |
| 24 | a53-pawdroid-ja | 19 | https://raw.githubusercontent.com/Pawdroid/Free-servers/main/static/sub_ja |
| 25 | a54-pawdroid-kr | 19 | https://raw.githubusercontent.com/Pawdroid/Free-servers/main/static/sub_ko-KR |
| 26 | a59-freefq2 | 15 | https://raw.githubusercontent.com/freefq/free/master/v2 |
| 27 | a58-ruking2 | 7 | https://raw.githubusercontent.com/Ruk1ng001/freeSub/main/v2ray |

## 只想要亚洲源

按国家切好的现成源（Au1rxx 的 by-country 输出，最适合直接当池子用）：

- **HK** 122 条 — https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/clash-HK.yaml
- **JP** 137 条 — https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/clash-JP.yaml
- **JP** 137 条 — https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/v2ray-base64-JP.txt
- **SG** 270 条 — https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/clash-SG.yaml
- **KR** 34 条 — https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/clash-KR.yaml
- **TW** 32 条 — https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/clash-TW.yaml

## 存活率实测（2026-12-06）

| 阶段 | 数量 |
|---|---|
| 27 个源抓到的原始条目 | 9157 |
| 合并去重（含第二轮追加池，共 2308 unique） | 2308 |
| mihomo 解析校验通过 | 2249 |
| TCP/延迟预筛可达 | 88 |
| 真实 HTTPS 出网验证 | 69 |
| 3 轮 8MB 下载达标（≥0.1MB/s 且 ≥2 轮） | 125（含前一批 94） |
