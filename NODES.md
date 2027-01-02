# 当日节点测试结果

完整测速开始于 2027-01-02T19:40:02+08:00（北京时间）。
完整测速完成于 2027-01-02T21:17:27+08:00。
Google 复核完成时间为 2027-01-02T23:33:26+08:00。下载速度和出口地区沿用原测量结果。
晚间共复核 70 条，首轮通过 64 条，两轮均通过 64 条。谷歌耗时取两轮中较慢的一次。
上一版 61 条普通线路中，本轮保留 57 条，另有 7 条恢复。
本轮未通过 6 条，按每条线路最后一次检查统计，TLS 连接失败 6 条。
速度为三轮含失败零值的中位下行；HTTPS 耗时包含连接和读取，不是 Ping。
来源一栏列出抓到该节点的公开订阅仓库；完整链接见 [SOURCES.md](SOURCES.md)。

谷歌一栏记录经对应节点访问 Google 的结果。仅发布连通检查通过的节点。

同一实测出口保留一条。去重前 64 条，合并 0 条，最终 64 条。缺少出口证据时不合并。
公开报告用 `exit_group` 标记同一轮实测中的相同出口。不同轮次的编号各自独立。

四个手动优选组都要求双目标连接 5/5、谷歌检查通过，且三轮下载均达标。网页优先要求 HTTPS 中位耗时、谷歌响应都不超过 1 秒，每轮至少 0.5 MB/s。视频优先要求两项耗时都不超过 1.5 秒，每轮至少 2 MB/s。亚洲优选取港、日、新、韩、台、澳，两项耗时都不超过 1.5 秒，每轮至少 0.5 MB/s。美国优选只看实测美国出口，两项耗时都不超过 1.5 秒，每轮至少 1 MB/s，优先稳定的高速线路。各优选组内同一已知出口只取一条。没有符合条件的节点时隐藏该组。这些结果只反映检测时的网络表现，视频平台和 AI 服务可用性需另行确认。

| 节点 | 实测地区 | 谷歌 | 中位 MB/s | 三轮 MB/s | 连接成功 | HTTPS ms | 谷歌 ms | 优选组 | 来源 |
|---|---|---|---:|---|---:|---:|---:|---|---|
| 日本 6-10MB/s c842c9 | JP | 可用 | 8.979 | 8.979 / 17.058 / 1.679 | 5/5 | 157 | 422 | 网页优先、亚洲优选 | snakem982/source |
| 日本 10+MB/s 27f5f0 | JP | 可用 | 15.534 | 8.256 / 15.534 / 17.660 | 5/5 | 750 | 578 | 网页优先、视频优先、亚洲优选 | snakem982/source |
| 新加坡 1-3MB/s 28675e | SG | 可用 | 1.185 | 1.185 / 1.237 / 1.151 | 5/5 | 2718 | 2266 | — | 上代复测、Ruk1ng001/clash |
| 新加坡 1-3MB/s 0b994a | SG | 可用 | 1.140 | 1.172 / 1.140 / 1.089 | 5/5 | 2703 | 2469 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 <1MB/s 0d1a93 | SG | 可用 | 0.772 | 1.174 / 0.698 / 0.772 | 5/5 | 2796 | 2938 | — | 上代复测、Ruk1ng001/clash |
| 新加坡 <1MB/s ee4f34 | SG | 可用 | 0.753 | 0.753 / 0.675 / 0.788 | 5/5 | 2406 | 2969 | — | 上代复测、Ruk1ng001/clash |
| 新加坡 <1MB/s 4d3ae2 | SG | 可用 | 0.877 | 0.829 / 0.877 / 0.941 | 5/5 | 2469 | 3015 | — | 上代复测、Ruk1ng001/clash |
| 新加坡 <1MB/s c1acf5 | SG | 可用 | 0.716 | 0.669 / 0.716 / 1.064 | 5/5 | 2437 | 3109 | — | 上代复测、Ruk1ng001/clash |
| 新加坡 1-3MB/s 2881ac | SG | 可用 | 1.113 | 1.018 / 1.145 / 1.113 | 5/5 | 2750 | 3859 | — | 上代复测、Ruk1ng001/clash |
| 新加坡 <1MB/s cfbd92 | SG | 可用 | 0.964 | 0.964 / 1.030 / 0.917 | 5/5 | 2469 | 3781 | — | 上代复测、Ruk1ng001/clash |
| 新加坡 1-3MB/s 99af79 | SG | 可用 | 1.080 | 1.014 / 1.080 / 1.128 | 5/5 | 2672 | 4312 | — | 上代复测、Ruk1ng001/clash |
| 新加坡 <1MB/s 8846f9 | SG | 可用 | 0.849 | 0.849 / 0.985 / 0.721 | 5/5 | 2594 | 4343 | — | 上代复测、Ruk1ng001/clash |
| 新加坡 <1MB/s df9b4b | SG | 可用 | 0.936 | 0.936 / 0.924 / 1.506 | 4/5 | 1203.5 | 1671 | — | recent_pool_retest |
| 新加坡 <1MB/s 331a11 | SG | 可用 | 0.735 | 1.080 / 0.735 / 0.228 | 5/5 | 2391 | 2391 | — | ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 <1MB/s d59570 | SG | 可用 | 0.777 | 0.165 / 0.777 / 0.819 | 5/5 | 2390 | 2686 | — | 上代复测、Ruk1ng001/clash |
| 新加坡 <1MB/s 0e702e | SG | 可用 | 0.844 | 0.890 / 0.461 / 0.844 | 5/5 | 2781 | 3280 | — | 上代复测、Ruk1ng001/clash |
| 新加坡 <1MB/s 0dd74f | SG | 可用 | 0.865 | 0.865 / 0.321 / 1.041 | 5/5 | 2734 | 3969 | — | 上代复测、Ruk1ng001/clash |
| 新加坡 <1MB/s 2d12c7 | SG | 可用 | 0.777 | 0.280 / 0.777 / 0.872 | 5/5 | 4140 | 2468 | — | 上代复测、Ruk1ng001/clash |
| 新加坡 <1MB/s e25a1b | SG | 可用 | 0.577 | 0.180 / 0.577 / 0.773 | 5/5 | 3125 | 5969 | — | 上代复测、Ruk1ng001/clash |
| 奥地利 6-10MB/s 29622c | AT | 可用 | 6.483 | 2.510 / 7.874 / 6.483 | 5/5 | 687 | 1500 | 视频优先 | looomix/Node-Configs/main/configs/protocols/AllProtocols.txt、Diversan313/apex-parser |
| 德国 1-3MB/s c962fb | DE | 可用 | 1.115 | 0.866 / 1.355 / 1.115 | 5/5 | 1375 | 1437 | — | Ruk1ng001/clash |
| 德国 1-3MB/s ac79fd | DE | 可用 | 1.515 | 1.610 / 1.515 / 1.347 | 5/5 | 1469 | 2109 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 德国 1-3MB/s e68aa4 | DE | 可用 | 2.639 | 2.639 / 0.303 / 3.200 | 5/5 | 734 | 702 | — | farshid78/all、0xRadikal/Free-v2ray-Configs |
| 西班牙 1-3MB/s 80c740 | ES | 可用 | 2.040 | 1.778 / 2.090 / 2.040 | 5/5 | 1234 | 1797 | — | 0xRadikal/Free-v2ray-Configs、rekt0ro/ProxyRift/main/subscriptions/all.txt、sakha1370/OpenRay、Diversan313/apex-parser |
| 法国 1-3MB/s 13a3cb | FR | 可用 | 2.072 | 2.032 / 2.160 / 2.072 | 5/5 | 1547 | 1547 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 法国 <1MB/s 1382f2 | FR | 可用 | 0.621 | 0.516 / 0.674 / 0.621 | 5/5 | 1016 | 1688 | — | Surfboardv2ray/tg、farshid78/all、MohammadBahemmat/all、Telegram/ex_proxies、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、sakha1370/OpenRay |
| 法国 1-3MB/s 11ce87 | FR | 可用 | 1.556 | 1.556 / 1.556 / 1.538 | 5/5 | 1860 | 2484 | — | Barabama/merged、Ruk1ng001/clash、snakem982/source |
| 英国 1-3MB/s 641d95 | GB | 可用 | 1.657 | 1.673 / 1.566 / 1.657 | 5/5 | 1485 | 1531 | — | 上代复测 |
| 英国 1-3MB/s ffbfa2 | GB | 可用 | 1.384 | 1.480 / 1.384 / 0.690 | 5/5 | 1750 | 2188 | — | farshid78/all、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml |
| 以色列 1-3MB/s b92f39 | IL | 可用 | 1.561 | 1.036 / 1.712 / 1.561 | 5/5 | 1672 | 1672 | — | 上代复测 |
| 荷兰 1-3MB/s 85f681 | NL | 可用 | 2.612 | 2.612 / 2.152 / 2.626 | 5/5 | 1000 | 1000 | 网页优先、视频优先 | farshid78/all、Alirewa/config、MohammadBahemmat/all、Telegram/vpnine1、Telegram/soskeynet、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml |
| 荷兰 10+MB/s 1b83ca | NL | 可用 | 10.038 | 3.221 / 11.127 / 10.038 | 5/5 | 516 | 1062 | 视频优先 | 上代复测、SoulBoy/free-nodes-clash、discovered:lemonnova/free-clash-nodes |
| 荷兰 1-3MB/s 1dc585 | NL | 可用 | 2.286 | 2.450 / 2.286 / 2.133 | 5/5 | 1172 | 1202 | 视频优先 | Barabama/merged、cgp/list.txt、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、FreeHarbor/all、FreeHarbor/best、farshid78/all、Alirewa/config、MohammadBahemmat/all、Telegram/vpnine1、Telegram/soskeynet、0xRadikal/Free-v2ray-Configs |
| 荷兰 1-3MB/s a1920f | NL | 可用 | 1.556 | 1.551 / 1.724 / 1.556 | 5/5 | 1454 | 1438 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s 3653ec | NL | 可用 | 1.561 | 1.561 / 1.502 / 1.730 | 5/5 | 1453 | 1500 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s 71cff6 | NL | 可用 | 1.977 | 1.977 / 2.143 / 1.735 | 5/5 | 1594 | 1639 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s e23b21 | NL | 可用 | 1.506 | 1.506 / 1.451 / 1.528 | 5/5 | 1625 | 1641 | — | 上代复测 |
| 荷兰 1-3MB/s f3dd62 | NL | 可用 | 1.358 | 1.358 / 1.641 / 1.316 | 5/5 | 1625 | 1719 | — | 上代复测 |
| 荷兰 1-3MB/s baf84e | NL | 可用 | 1.580 | 0.866 / 1.580 / 1.695 | 5/5 | 1687 | 1686 | — | 上代复测 |
| 荷兰 1-3MB/s 0b85c0 | NL | 可用 | 1.296 | 0.582 / 1.296 / 1.515 | 5/5 | 1625 | 1671 | — | 上代复测 |
| 荷兰 6-10MB/s 459ec8 | NL | 可用 | 7.533 | 2.639 / 7.533 / 7.641 | 5/5 | 547 | 1860 | — | snakem982/source |
| 荷兰 1-3MB/s 9521c2 | NL | 可用 | 1.442 | 1.216 / 1.442 / 1.533 | 5/5 | 1640 | 2000 | — | 上代复测 |
| 荷兰 1-3MB/s 117e7e | NL | 可用 | 1.736 | 1.835 / 1.471 / 1.736 | 5/5 | 1406 | 2296 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 85367d | NL | 可用 | 2.695 | 3.103 / 2.695 / 0.272 | 5/5 | 1687 | 1422 | — | 上代复测 |
| 荷兰 <1MB/s 30ba5a | NL | 可用 | 0.727 | 0.124 / 0.727 / 1.000 | 5/5 | 1766 | 1718 | — | 上代复测 |
| 荷兰 1-3MB/s f1c97a | NL | 可用 | 1.344 | 1.347 / 1.344 / 0.256 | 5/5 | 1657 | 2280 | — | 上代复测 |
| 荷兰 1-3MB/s 33e124 | NL | 可用 | 1.741 | 0.151 / 2.814 / 1.741 | 5/5 | 1219 | 2702 | — | snakem982/source、Telegram/vpnine1、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml |
| 葡萄牙 1-3MB/s 00626d | PT | 可用 | 1.947 | 1.947 / 1.815 / 1.962 | 5/5 | 1297 | 1311 | — | peasoft/NoMoreWalls、Barabama/merged、cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、farshid78/all、snakem982/source、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、rekt0ro/ProxyRift/main/subscriptions/all.txt |
| 罗马尼亚 1-3MB/s 046224 | RO | 可用 | 1.939 | 1.848 / 1.939 / 2.040 | 5/5 | 1453 | 1484 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 621c19 | RO | 可用 | 2.016 | 2.016 / 2.160 / 1.790 | 5/5 | 1266 | 1343 | — | snakem982/source、Telegram/vpnine1、0xRadikal/Free-v2ray-Configs、rekt0ro/ProxyRift/main/subscriptions/all.txt、sakha1370/OpenRay、Diversan313/apex-parser |
| 罗马尼亚 1-3MB/s 693ea8 | RO | 可用 | 2.098 | 2.098 / 2.317 / 2.064 | 5/5 | 1454 | 1561 | — | 上代复测 |
| 罗马尼亚 1-3MB/s 887841 | RO | 可用 | 1.875 | 1.803 / 1.962 / 1.875 | 5/5 | 1359 | 1688 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 罗马尼亚 1-3MB/s 076c6e | RO | 可用 | 2.031 | 2.064 / 2.031 / 1.848 | 5/5 | 1453 | 4233 | — | 上代复测、Ruk1ng001/clash |
| 瑞典 1-3MB/s 691484 | SE | 可用 | 1.985 | 2.073 / 1.985 / 1.939 | 5/5 | 860 | 983 | 网页优先 | snakem982/source、Telegram/vpnine1 |
| 美国 1-3MB/s 557471 | US | 可用 | 2.348 | 2.370 / 2.348 / 2.246 | 5/5 | 828 | 781 | 网页优先、视频优先、美国优选 | sakha1370/OpenRay |
| 美国 1-3MB/s 9d14c9 | US | 可用 | 1.730 | 1.556 / 1.730 / 2.170 | 5/5 | 1047 | 1156 | 美国优选 | node-sub-zixf、Barabama/merged.txt、farshid78/all、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、sakha1370/OpenRay |
| 美国 1-3MB/s 5ce3a1 | US | 可用 | 1.925 | 1.480 / 1.925 / 2.255 | 5/5 | 1203 | 1250 | 美国优选 | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 1-3MB/s 7c5e94 | US | 可用 | 1.414 | 1.111 / 1.662 / 1.414 | 5/5 | 1063 | 1000 | 美国优选 | snakem982/source、Telegram/vpnine1 |
| 美国 <1MB/s 050548 | US | 可用 | 0.977 | 0.977 / 0.784 / 1.344 | 5/5 | 812 | 1781 | — | 0xRadikal/Free-v2ray-Configs、discovered:lemonnova/free-clash-nodes |
| 美国 1-3MB/s e17164 | US | 可用 | 2.207 | 2.207 / 2.266 / 2.081 | 5/5 | 1062 | 4890 | — | snakem982/source、Telegram/vpnine1 |
| 美国 <1MB/s 522448 | US | 可用 | 0.588 | 0.000 / 0.588 / 0.808 | 5/5 | 2078 | 3828 | — | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash |
| 美国 <1MB/s 5315ec | US | 可用 | 0.570 | 0.236 / 0.658 / 0.570 | 5/5 | 2000 | 4187 | — | 上代复测、Barabama/merged、Ruk1ng001/clash、discovered:lemonnova/free-clash-nodes |
| 美国 <1MB/s b4d008 | US | 可用 | 0.719 | 0.251 / 0.735 / 0.719 | 5/5 | 1313 | 5000 | — | Barabama/merged、Ruk1ng001/clash |
| 南非 1-3MB/s f4b75c | ZA | 可用 | 1.249 | 1.249 / 1.225 / 1.358 | 5/5 | 1797 | 1952 | — | farshid78/all、snakem982/source、Telegram/vpnine1、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、sakha1370/OpenRay、Diversan313/apex-parser |

## 淘汰统计

{"google_precheck_failed": 245, "download_connection_failed": 7, "slow_or_download_unstable": 42, "google_unreachable": 9, "duplicate_exit": 8, "invalid_config": 20, "prescreen_skipped_dead_endpoint": 8720, "prescreen_failed": 12660, "connection_or_region_failed": 37, "exit_in_excluded_region": 7}

下载测试累计读取 2076824396 字节。
URI 保守导出 16 个，无法无损表达 48 个；完整节点以 YAML 为准。
其中 v2rayN 可导入 16 个（亚洲 2 个）；http 类节点 v2rayN 不支持该协议，只保留在 YAML 中。
本轮按出口地区排除 0 个（排除地区：CN）。
