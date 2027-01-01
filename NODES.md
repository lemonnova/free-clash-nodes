# 当日节点测试结果

完整测速开始于 2027-01-01T19:40:01+08:00（北京时间）。
完整测速完成于 2027-01-01T21:26:34+08:00。
Google 复核完成时间为 2027-01-01T21:43:48+08:00。下载速度和出口地区沿用原测量结果。
晚间共复核 80 条，首轮通过 75 条，两轮均通过 74 条。谷歌耗时取两轮中较慢的一次。
上一版 80 条普通线路中，本轮保留 74 条，另有 0 条恢复。
本轮未通过 6 条，按每条线路最后一次检查统计，TLS 连接失败 5 条、超时 1 条。
速度为三轮含失败零值的中位下行；HTTPS 耗时包含连接和读取，不是 Ping。
来源一栏列出抓到该节点的公开订阅仓库；完整链接见 [SOURCES.md](SOURCES.md)。

谷歌一栏记录经对应节点访问 Google 的结果。仅发布连通检查通过的节点。

同一实测出口保留一条。去重前 74 条，合并 0 条，最终 74 条。缺少出口证据时不合并。
公开报告用 `exit_group` 标记同一轮实测中的相同出口。不同轮次的编号各自独立。

四个手动优选组都要求双目标连接 5/5、谷歌检查通过，且三轮下载均达标。网页优先要求 HTTPS 中位耗时、谷歌响应都不超过 1 秒，每轮至少 0.5 MB/s。视频优先要求两项耗时都不超过 1.5 秒，每轮至少 2 MB/s。亚洲优选取港、日、新、韩、台、澳，两项耗时都不超过 1.5 秒，每轮至少 0.5 MB/s。美国优选只看实测美国出口，两项耗时都不超过 1.5 秒，每轮至少 1 MB/s，优先稳定的高速线路。各优选组内同一已知出口只取一条。没有符合条件的节点时隐藏该组。这些结果只反映检测时的网络表现，视频平台和 AI 服务可用性需另行确认。

| 节点 | 实测地区 | 谷歌 | 中位 MB/s | 三轮 MB/s | 连接成功 | HTTPS ms | 谷歌 ms | 优选组 | 来源 |
|---|---|---|---:|---|---:|---:|---:|---|---|
| 日本 1-3MB/s 45737f | JP | 可用 | 1.497 | 1.497 / 1.442 / 2.040 | 5/5 | 547 | 594 | 网页优先、亚洲优选 | Diversan313/apex-parser |
| 日本 6-10MB/s 41f8e7 | JP | 可用 | 8.830 | 4.785 / 8.830 / 12.800 | 5/5 | 360 | 827 | 网页优先、视频优先、亚洲优选 | Diversan313/apex-parser |
| 韩国 10+MB/s dbf518 | KR | 可用 | 16.529 | 8.979 / 17.660 / 16.529 | 5/5 | 250 | 390 | 网页优先、视频优先、亚洲优选 | sakha1370/OpenRay |
| 新加坡 1-3MB/s 2881ac | SG | 可用 | 1.130 | 1.234 / 1.130 / 1.115 | 5/5 | 2359 | 2484 | — | ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 53164c | SG | 可用 | 1.130 | 1.133 / 1.130 / 1.101 | 5/5 | 2375 | 2405 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 28675e | SG | 可用 | 1.249 | 1.083 / 1.267 / 1.249 | 5/5 | 1906 | 2390 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 99af79 | SG | 可用 | 1.006 | 1.148 / 1.004 / 1.006 | 5/5 | 2500 | 2375 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s d59570 | SG | 可用 | 1.030 | 0.865 / 1.078 / 1.030 | 5/5 | 2406 | 2437 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 <1MB/s 28ff68 | SG | 可用 | 0.992 | 0.992 / 0.848 / 1.130 | 5/5 | 2406 | 2422 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 0e702e | SG | 可用 | 1.043 | 0.839 / 1.054 / 1.043 | 5/5 | 2359 | 2469 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 <1MB/s cfbd92 | SG | 可用 | 0.829 | 0.743 / 0.948 / 0.829 | 5/5 | 2359 | 2187 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 <1MB/s f4b990 | SG | 可用 | 0.964 | 0.599 / 0.964 / 1.120 | 5/5 | 2391 | 2468 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 2d12c7 | SG | 可用 | 1.062 | 0.979 / 1.062 / 1.089 | 5/5 | 2454 | 2562 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 0dd74f | SG | 可用 | 1.099 | 1.115 / 1.099 / 0.936 | 5/5 | 2375 | 2547 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 0b994a | SG | 可用 | 1.166 | 0.898 / 1.166 / 1.172 | 5/5 | 2391 | 2625 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 <1MB/s 4694af | SG | 可用 | 0.909 | 1.111 / 0.863 / 0.909 | 5/5 | 2563 | 2594 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s e25a1b | SG | 可用 | 1.028 | 1.101 / 0.707 / 1.028 | 5/5 | 2609 | 2546 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 9bba17 | SG | 可用 | 1.089 | 1.169 / 0.833 / 1.089 | 5/5 | 2047 | 2797 | — | ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 6-10MB/s bde15c | SG | 可用 | 6.324 | 6.740 / 0.073 / 6.324 | 4/5 | 382.5 | 359 | — | farshid78/all、0xRadikal/Free-v2ray-Configs、sakha1370/OpenRay、Diversan313/apex-parser |
| 新加坡 <1MB/s 0d1a93 | SG | 可用 | 0.903 | 0.903 / 1.156 / 0.484 | 5/5 | 2484 | 2484 | — | ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 <1MB/s a3a115 | SG | 可用 | 0.716 | 1.043 / 0.261 / 0.716 | 5/5 | 2407 | 2391 | — | ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 4d3ae2 | SG | 可用 | 1.036 | 1.064 / 1.036 / 0.236 | 5/5 | 2453 | 2375 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 8846f9 | SG | 可用 | 1.103 | 1.222 / 0.166 / 1.103 | 5/5 | 2344 | 2375 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 台湾 1-3MB/s 17eeb6 | TW | 可用 | 2.485 | 2.535 / 2.485 / 2.416 | 5/5 | 719 | 1000 | 网页优先、视频优先、亚洲优选 | Diversan313/apex-parser |
| 保加利亚 1-3MB/s 235a7e | BG | 可用 | 2.169 | 1.947 / 2.207 / 2.169 | 5/5 | 1250 | 1280 | — | cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、farshid78/all、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、rekt0ro/ProxyRift/main/subscriptions/all.txt |
| 德国 1-3MB/s ac79fd | DE | 可用 | 1.575 | 1.730 / 1.510 / 1.575 | 5/5 | 1297 | 1468 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 德国 1-3MB/s fdc36b | DE | 可用 | 1.896 | 2.349 / 1.896 / 1.463 | 5/5 | 984 | 1515 | — | farshid78/all |
| 德国 1-3MB/s 71b7e8 | DE | 可用 | 1.580 | 1.258 / 1.580 / 2.099 | 5/5 | 2266 | 2953 | — | Diversan313/apex-parser |
| 芬兰 1-3MB/s 681c9d | FI | 可用 | 1.442 | 2.235 / 1.442 / 0.746 | 5/5 | 1188 | 1187 | — | Surfboardv2ray/tg、FreeHarbor/all、farshid78/all、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、sakha1370/OpenRay |
| 英国 1-3MB/s 641d95 | GB | 可用 | 1.454 | 1.538 / 1.454 / 0.766 | 5/5 | 1500 | 1500 | — | 上代复测 |
| 英国 <1MB/s 078f17 | GB | 可用 | 0.577 | 0.577 / 0.568 / 1.954 | 5/5 | 1390 | 1858 | — | 上代复测、Surfboardv2ray/tg、farshid78/all、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、rekt0ro/ProxyRift/main/subscriptions/all.txt、sakha1370/OpenRay、Diversan313/apex-parser、discovered:lemonnova/free-clash-nodes |
| 以色列 1-3MB/s b92f39 | IL | 可用 | 1.542 | 1.488 / 1.641 / 1.542 | 5/5 | 1672 | 1797 | — | 上代复测 |
| 拉脱维亚 6-10MB/s 6d05aa | LV | 可用 | 8.122 | 3.368 / 8.122 / 9.479 | 5/5 | 469 | 1171 | 视频优先 | SoulBoy/free-nodes-clash、looomix/Node-Configs/main/configs/protocols/AllProtocols.txt、rekt0ro/ProxyRift/main/subscriptions/light.txt |
| 拉脱维亚 1-3MB/s de146c | LV | 可用 | 2.586 | 2.586 / 2.404 / 2.695 | 5/5 | 1094 | 1108 | 视频优先 | 0xRadikal/Free-v2ray-Configs |
| 墨西哥 1-3MB/s e46637 | MX | 可用 | 1.816 | 1.790 / 2.509 / 1.816 | 5/5 | 1250 | 1296 | — | sakha1370/OpenRay |
| 荷兰 1-3MB/s 8475a0 | NL | 可用 | 1.992 | 1.992 / 2.170 / 1.765 | 5/5 | 1156 | 1155 | — | anaer/Sub、cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、FreeHarbor/all、farshid78/all、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、rekt0ro/ProxyRift/main/subscriptions/all.txt |
| 荷兰 3-6MB/s 1b83ca | NL | 可用 | 4.785 | 2.612 / 5.070 / 4.785 | 5/5 | 547 | 1422 | 视频优先 | SoulBoy/free-nodes-clash |
| 荷兰 1-3MB/s 3653ec | NL | 可用 | 1.552 | 1.552 / 1.600 / 1.533 | 5/5 | 1437 | 1452 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s f1c97a | NL | 可用 | 1.330 | 1.283 / 1.330 / 1.384 | 5/5 | 1437 | 1405 | — | 上代复测 |
| 荷兰 1-3MB/s a1920f | NL | 可用 | 1.202 | 1.202 / 1.651 / 1.002 | 5/5 | 1468 | 1452 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s 71cff6 | NL | 可用 | 2.040 | 2.090 / 2.040 / 1.954 | 5/5 | 1406 | 1625 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 荷兰 1-3MB/s 117e7e | NL | 可用 | 1.706 | 1.533 / 1.706 / 1.766 | 5/5 | 1609 | 1641 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 3930a7 | NL | 可用 | 1.571 | 1.410 / 1.571 / 1.636 | 5/5 | 1688 | 1655 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 0b85c0 | NL | 可用 | 1.261 | 1.463 / 1.249 / 1.261 | 5/5 | 1359 | 1655 | — | 上代复测 |
| 荷兰 1-3MB/s e23b21 | NL | 可用 | 1.316 | 1.422 / 1.240 / 1.316 | 5/5 | 1391 | 1563 | — | 上代复测 |
| 荷兰 1-3MB/s f3dd62 | NL | 可用 | 1.373 | 0.558 / 1.615 / 1.373 | 5/5 | 1469 | 1671 | — | 上代复测 |
| 荷兰 1-3MB/s 9521c2 | NL | 可用 | 1.542 | 1.566 / 1.542 / 1.493 | 5/5 | 1437 | 1921 | — | 上代复测 |
| 荷兰 1-3MB/s 30ba5a | NL | 可用 | 1.524 | 0.813 / 1.718 / 1.524 | 5/5 | 1688 | 1827 | — | 上代复测 |
| 荷兰 <1MB/s baf84e | NL | 可用 | 0.547 | 0.547 / 1.561 / 0.398 | 5/5 | 1688 | 2297 | — | 上代复测 |
| 波兰 1-3MB/s 681896 | PL | 可用 | 1.140 | 1.140 / 1.277 / 1.125 | 5/5 | 1422 | 1421 | — | 上代复测 |
| 波兰 1-3MB/s c8b5bb | PL | 可用 | 1.992 | 1.992 / 2.143 / 1.772 | 5/5 | 1172 | 3077 | — | Surfboardv2ray/tg、farshid78/all、MohammadBahemmat/all、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、sakha1370/OpenRay、Diversan313/apex-parser |
| 罗马尼亚 1-3MB/s 046224 | RO | 可用 | 1.932 | 1.977 / 1.803 / 1.932 | 5/5 | 1469 | 1469 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 887841 | RO | 可用 | 1.829 | 2.217 / 0.805 / 1.829 | 5/5 | 1469 | 1358 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 <1MB/s 076c6e | RO | 可用 | 0.887 | 2.000 / 0.887 / 0.789 | 5/5 | 1406 | 1280 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 罗马尼亚 1-3MB/s 665def | RO | 可用 | 2.064 | 2.064 / 1.796 / 2.348 | 5/5 | 1421 | 1625 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 681ab6 | RO | 可用 | 1.754 | 1.754 / 2.245 / 1.718 | 5/5 | 1359 | 1734 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 693ea8 | RO | 可用 | 1.595 | 1.690 / 1.399 / 1.595 | 5/5 | 1422 | 1577 | — | recent_pool_retest |
| 罗马尼亚 1-3MB/s 204edc | RO | 可用 | 1.869 | 1.939 / 1.657 / 1.869 | 5/5 | 1391 | 1844 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 俄罗斯 <1MB/s e4bd0e | RU | 可用 | 0.917 | 0.810 / 0.917 / 1.191 | 4/5 | 2218.5 | 4359 | — | 上代复测、ermaozi/get_subscribe、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、FreeHarbor/all、Pawdroid/sub、farshid78/all、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、rekt0ro/ProxyRift/main/subscriptions/all.txt、sakha1370/OpenRay、Diversan313/apex-parser、discovered:lemonnova/free-clash-nodes |
| 瑞典 1-3MB/s 8e807d | SE | 可用 | 1.882 | 1.803 / 2.048 / 1.882 | 5/5 | 1110 | 1155 | — | 0xRadikal/Free-v2ray-Configs、Diversan313/apex-parser |
| 瑞典 1-3MB/s 1852f5 | SE | 可用 | 1.790 | 2.040 / 1.790 / 1.575 | 5/5 | 1125 | 1172 | — | Surfboardv2ray/tg、farshid78/all、0xRadikal/Free-v2ray-Configs、Diversan313/apex-parser |
| 美国 1-3MB/s dae17f | US | 可用 | 2.152 | 2.151 / 2.152 / 2.179 | 5/5 | 812 | 781 | 网页优先、视频优先、美国优选 | MohammadBahemmat/all、Telegram/vpnine1、Telegram/soskeynet、discovered:lemonnova/free-clash-nodes |
| 美国 1-3MB/s fbc755 | US | 可用 | 2.286 | 2.198 / 2.286 / 2.381 | 5/5 | 1016 | 1078 | 视频优先、美国优选 | Barabama/merged.txt、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、sakha1370/OpenRay、Diversan313/apex-parser、discovered:lemonnova/free-clash-nodes |
| 美国 1-3MB/s 82d236 | US | 可用 | 2.207 | 2.143 / 2.207 / 2.266 | 5/5 | 1047 | 1047 | 视频优先、美国优选 | peasoft/NoMoreWalls、ermaozi/get_subscribe、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、farshid78/all、snakem982/source、rekt0ro/ProxyRift/main/subscriptions/all.txt |
| 美国 1-3MB/s b4fbd6 | US | 可用 | 1.552 | 1.610 / 1.552 / 1.344 | 5/5 | 1047 | 1062 | 美国优选 | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 1-3MB/s fcb9f6 | US | 可用 | 1.316 | 1.270 / 1.316 / 1.528 | 5/5 | 1140 | 1187 | 美国优选 | 上代复测 |
| 美国 1-3MB/s ef7a22 | US | 可用 | 1.323 | 1.164 / 1.657 / 1.323 | 5/5 | 1265 | 1264 | 美国优选 | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 3-6MB/s 557445 | US | 可用 | 3.121 | 2.327 / 3.711 / 3.121 | 5/5 | 703 | 1687 | — | Surfboardv2ray/tg、FreeHarbor/all、farshid78/all、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、sakha1370/OpenRay |
| 美国 <1MB/s 6f0187 | US | 可用 | 0.790 | 0.612 / 0.790 / 0.886 | 5/5 | 704 | 1702 | — | looomix/Node-Configs/main/configs/clash/config.yaml、sakha1370/OpenRay、discovered:lemonnova/free-clash-nodes |
| 美国 1-3MB/s edff3b | US | 可用 | 1.249 | 1.161 / 1.283 / 1.249 | 5/5 | 1954 | 1172 | — | farshid78/all、0xRadikal/Free-v2ray-Configs、rekt0ro/ProxyRift/main/subscriptions/light.txt、sakha1370/OpenRay |
| 美国 <1MB/s 522448 | US | 可用 | 0.957 | 1.032 / 0.957 / 0.583 | 5/5 | 1750 | 2156 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、discovered:lemonnova/free-clash-nodes |
| 美国 <1MB/s fdb177 | US | 可用 | 0.684 | 0.796 / 0.643 / 0.684 | 5/5 | 1750 | 3202 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、snakem982/source、discovered:lemonnova/free-clash-nodes |
| 美国 <1MB/s 5315ec | US | 可用 | 0.959 | 0.898 / 0.990 / 0.959 | 5/5 | 1313 | 4312 | — | 上代复测、Barabama/merged、Ruk1ng001/clash、discovered:lemonnova/free-clash-nodes |
| 美国 1-3MB/s 8d9c97 | US | 可用 | 2.522 | 2.586 / 2.522 / 0.063 | 5/5 | 1219 | 3327 | — | farshid78/all、0xRadikal/Free-v2ray-Configs、sakha1370/OpenRay |

## 淘汰统计

{"slow_or_download_unstable": 28, "google_precheck_failed": 402, "download_timeout": 1, "google_unreachable": 11, "download_connection_failed": 13, "duplicate_exit": 8, "download_source_unavailable": 1, "invalid_config": 19, "prescreen_skipped_dead_endpoint": 9288, "prescreen_failed": 12611, "connection_or_region_failed": 66}

下载测试累计读取 2288655348 字节。
URI 保守导出 15 个，无法无损表达 59 个；完整节点以 YAML 为准。
其中 v2rayN 可导入 15 个（亚洲 5 个）；http 类节点 v2rayN 不支持该协议，只保留在 YAML 中。
本轮按出口地区排除 0 个（排除地区：CN）。
