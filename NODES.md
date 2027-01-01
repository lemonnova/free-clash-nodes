# 当日节点测试结果

完整测速开始于 2027-01-01T19:40:01+08:00（北京时间）。
完整测速完成于 2027-01-01T21:26:34+08:00。
Google 复核完成时间为 2027-01-02T04:49:01+08:00。下载速度和出口地区沿用原测量结果。
上次晚间两轮均通过的 67 条线路中，本轮有 60 条再次通过。
上一版 67 条普通线路中，本轮保留 60 条，另有 0 条恢复。
本轮未通过 7 条，按每条线路最后一次检查统计，TLS 连接失败 6 条、超时 1 条。
速度为三轮含失败零值的中位下行；HTTPS 耗时包含连接和读取，不是 Ping。
来源一栏列出抓到该节点的公开订阅仓库；完整链接见 [SOURCES.md](SOURCES.md)。

谷歌一栏记录经对应节点访问 Google 的结果。仅发布连通检查通过的节点。

同一实测出口保留一条。去重前 60 条，合并 0 条，最终 60 条。缺少出口证据时不合并。
公开报告用 `exit_group` 标记同一轮实测中的相同出口。不同轮次的编号各自独立。

四个手动优选组都要求双目标连接 5/5、谷歌检查通过，且三轮下载均达标。网页优先要求 HTTPS 中位耗时、谷歌响应都不超过 1 秒，每轮至少 0.5 MB/s。视频优先要求两项耗时都不超过 1.5 秒，每轮至少 2 MB/s。亚洲优选取港、日、新、韩、台、澳，两项耗时都不超过 1.5 秒，每轮至少 0.5 MB/s。美国优选只看实测美国出口，两项耗时都不超过 1.5 秒，每轮至少 1 MB/s，优先稳定的高速线路。各优选组内同一已知出口只取一条。没有符合条件的节点时隐藏该组。这些结果只反映检测时的网络表现，视频平台和 AI 服务可用性需另行确认。

| 节点 | 实测地区 | 谷歌 | 中位 MB/s | 三轮 MB/s | 连接成功 | HTTPS ms | 谷歌 ms | 优选组 | 来源 |
|---|---|---|---:|---|---:|---:|---:|---|---|
| 韩国 10+MB/s dbf518 | KR | 可用 | 16.529 | 8.979 / 17.660 / 16.529 | 5/5 | 250 | 422 | 网页优先、视频优先、亚洲优选 | sakha1370/OpenRay |
| 新加坡 1-3MB/s 28675e | SG | 可用 | 1.249 | 1.083 / 1.267 / 1.249 | 5/5 | 1906 | 1968 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 9bba17 | SG | 可用 | 1.089 | 1.169 / 0.833 / 1.089 | 5/5 | 2047 | 2109 | — | ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 2881ac | SG | 可用 | 1.130 | 1.234 / 1.130 / 1.115 | 5/5 | 2359 | 2452 | — | ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 53164c | SG | 可用 | 1.130 | 1.133 / 1.130 / 1.101 | 5/5 | 2375 | 2311 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 2d12c7 | SG | 可用 | 1.062 | 0.979 / 1.062 / 1.089 | 5/5 | 2454 | 2390 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 0dd74f | SG | 可用 | 1.099 | 1.115 / 1.099 / 0.936 | 5/5 | 2375 | 2484 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 0b994a | SG | 可用 | 1.166 | 0.898 / 1.166 / 1.172 | 5/5 | 2391 | 2468 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s d59570 | SG | 可用 | 1.030 | 0.865 / 1.078 / 1.030 | 5/5 | 2406 | 2500 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s ee4f34 | SG | 可用 | 1.014 | 1.014 / 0.851 / 1.018 | 5/5 | 2469 | 2328 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 <1MB/s 28ff68 | SG | 可用 | 0.992 | 0.992 / 0.848 / 1.130 | 5/5 | 2406 | 2438 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 0e702e | SG | 可用 | 1.043 | 0.839 / 1.054 / 1.043 | 5/5 | 2359 | 2360 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 <1MB/s cfbd92 | SG | 可用 | 0.829 | 0.743 / 0.948 / 0.829 | 5/5 | 2359 | 2405 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s c1acf5 | SG | 可用 | 1.140 | 1.140 / 1.153 / 1.069 | 5/5 | 2532 | 2328 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 <1MB/s 4694af | SG | 可用 | 0.909 | 1.111 / 0.863 / 0.909 | 5/5 | 2563 | 2328 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s e25a1b | SG | 可用 | 1.028 | 1.101 / 0.707 / 1.028 | 5/5 | 2609 | 2594 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 99af79 | SG | 可用 | 1.006 | 1.148 / 1.004 / 1.006 | 5/5 | 2500 | 2797 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 <1MB/s a3a115 | SG | 可用 | 0.716 | 1.043 / 0.261 / 0.716 | 5/5 | 2407 | 2500 | — | ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 4d3ae2 | SG | 可用 | 1.036 | 1.064 / 1.036 / 0.236 | 5/5 | 2453 | 2390 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 1-3MB/s 8846f9 | SG | 可用 | 1.103 | 1.222 / 0.166 / 1.103 | 5/5 | 2344 | 2313 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 新加坡 <1MB/s 0d1a93 | SG | 可用 | 0.903 | 0.903 / 1.156 / 0.484 | 5/5 | 2484 | 2688 | — | ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 德国 1-3MB/s fdc36b | DE | 可用 | 1.896 | 2.349 / 1.896 / 1.463 | 5/5 | 984 | 1062 | — | farshid78/all |
| 德国 1-3MB/s ac79fd | DE | 可用 | 1.575 | 1.730 / 1.510 / 1.575 | 5/5 | 1297 | 1327 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 芬兰 1-3MB/s 681c9d | FI | 可用 | 1.442 | 2.235 / 1.442 / 0.746 | 5/5 | 1188 | 3640 | — | Surfboardv2ray/tg、FreeHarbor/all、farshid78/all、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、sakha1370/OpenRay |
| 英国 1-3MB/s 641d95 | GB | 可用 | 1.454 | 1.538 / 1.454 / 0.766 | 5/5 | 1500 | 1515 | — | 上代复测 |
| 英国 <1MB/s 078f17 | GB | 可用 | 0.577 | 0.577 / 0.568 / 1.954 | 5/5 | 1390 | 2015 | — | 上代复测、Surfboardv2ray/tg、farshid78/all、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、rekt0ro/ProxyRift/main/subscriptions/all.txt、sakha1370/OpenRay、Diversan313/apex-parser、discovered:lemonnova/free-clash-nodes |
| 以色列 1-3MB/s b92f39 | IL | 可用 | 1.542 | 1.488 / 1.641 / 1.542 | 5/5 | 1672 | 1687 | — | 上代复测 |
| 拉脱维亚 1-3MB/s de146c | LV | 可用 | 2.586 | 2.586 / 2.404 / 2.695 | 5/5 | 1094 | 1188 | 视频优先 | 0xRadikal/Free-v2ray-Configs |
| 荷兰 3-6MB/s 1b83ca | NL | 可用 | 4.785 | 2.612 / 5.070 / 4.785 | 5/5 | 547 | 1047 | 视频优先 | SoulBoy/free-nodes-clash |
| 荷兰 1-3MB/s 3653ec | NL | 可用 | 1.552 | 1.552 / 1.600 / 1.533 | 5/5 | 1437 | 1483 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s a1920f | NL | 可用 | 1.202 | 1.202 / 1.651 / 1.002 | 5/5 | 1468 | 1452 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s 71cff6 | NL | 可用 | 2.040 | 2.090 / 2.040 / 1.954 | 5/5 | 1406 | 1750 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 荷兰 1-3MB/s 117e7e | NL | 可用 | 1.706 | 1.533 / 1.706 / 1.766 | 5/5 | 1609 | 1609 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 3930a7 | NL | 可用 | 1.571 | 1.410 / 1.571 / 1.636 | 5/5 | 1688 | 1719 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s f1c97a | NL | 可用 | 1.330 | 1.283 / 1.330 / 1.384 | 5/5 | 1437 | 1608 | — | 上代复测 |
| 荷兰 1-3MB/s 0b85c0 | NL | 可用 | 1.261 | 1.463 / 1.249 / 1.261 | 5/5 | 1359 | 1641 | — | 上代复测 |
| 荷兰 1-3MB/s e23b21 | NL | 可用 | 1.316 | 1.422 / 1.240 / 1.316 | 5/5 | 1391 | 1890 | — | 上代复测 |
| 荷兰 1-3MB/s 30ba5a | NL | 可用 | 1.524 | 0.813 / 1.718 / 1.524 | 5/5 | 1688 | 1890 | — | 上代复测 |
| 荷兰 1-3MB/s f3dd62 | NL | 可用 | 1.373 | 0.558 / 1.615 / 1.373 | 5/5 | 1469 | 1890 | — | 上代复测 |
| 荷兰 1-3MB/s 9521c2 | NL | 可用 | 1.542 | 1.566 / 1.542 / 1.493 | 5/5 | 1437 | 3172 | — | 上代复测 |
| 荷兰 <1MB/s baf84e | NL | 可用 | 0.547 | 0.547 / 1.561 / 0.398 | 5/5 | 1688 | 1780 | — | 上代复测 |
| 波兰 1-3MB/s 681896 | PL | 可用 | 1.140 | 1.140 / 1.277 / 1.125 | 5/5 | 1422 | 1750 | — | 上代复测 |
| 波兰 1-3MB/s c8b5bb | PL | 可用 | 1.992 | 1.992 / 2.143 / 1.772 | 5/5 | 1172 | 2891 | — | Surfboardv2ray/tg、farshid78/all、MohammadBahemmat/all、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、sakha1370/OpenRay、Diversan313/apex-parser |
| 罗马尼亚 1-3MB/s 046224 | RO | 可用 | 1.932 | 1.977 / 1.803 / 1.932 | 5/5 | 1469 | 1452 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 665def | RO | 可用 | 2.064 | 2.064 / 1.796 / 2.348 | 5/5 | 1421 | 1093 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 681ab6 | RO | 可用 | 1.754 | 1.754 / 2.245 / 1.718 | 5/5 | 1359 | 1391 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 887841 | RO | 可用 | 1.829 | 2.217 / 0.805 / 1.829 | 5/5 | 1469 | 1250 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 <1MB/s 076c6e | RO | 可用 | 0.887 | 2.000 / 0.887 / 0.789 | 5/5 | 1406 | 1438 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 罗马尼亚 1-3MB/s 204edc | RO | 可用 | 1.869 | 1.939 / 1.657 / 1.869 | 5/5 | 1391 | 1530 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 693ea8 | RO | 可用 | 1.595 | 1.690 / 1.399 / 1.595 | 5/5 | 1422 | 1578 | — | recent_pool_retest |
| 瑞典 1-3MB/s 8e807d | SE | 可用 | 1.882 | 1.803 / 2.048 / 1.882 | 5/5 | 1110 | 1186 | — | 0xRadikal/Free-v2ray-Configs、Diversan313/apex-parser |
| 瑞典 1-3MB/s 1852f5 | SE | 可用 | 1.790 | 2.040 / 1.790 / 1.575 | 5/5 | 1125 | 1172 | — | Surfboardv2ray/tg、farshid78/all、0xRadikal/Free-v2ray-Configs、Diversan313/apex-parser |
| 美国 1-3MB/s b4fbd6 | US | 可用 | 1.552 | 1.610 / 1.552 / 1.344 | 5/5 | 1047 | 1030 | 美国优选 | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 1-3MB/s fcb9f6 | US | 可用 | 1.316 | 1.270 / 1.316 / 1.528 | 5/5 | 1140 | 1202 | 美国优选 | 上代复测 |
| 美国 1-3MB/s ef7a22 | US | 可用 | 1.323 | 1.164 / 1.657 / 1.323 | 5/5 | 1265 | 1297 | 美国优选 | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 3-6MB/s 557445 | US | 可用 | 3.121 | 2.327 / 3.711 / 3.121 | 5/5 | 703 | 1561 | — | Surfboardv2ray/tg、FreeHarbor/all、farshid78/all、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、sakha1370/OpenRay |
| 美国 1-3MB/s 82d236 | US | 可用 | 2.207 | 2.143 / 2.207 / 2.266 | 5/5 | 1047 | 1702 | — | peasoft/NoMoreWalls、ermaozi/get_subscribe、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、farshid78/all、snakem982/source、rekt0ro/ProxyRift/main/subscriptions/all.txt |
| 美国 <1MB/s 5315ec | US | 可用 | 0.959 | 0.898 / 0.990 / 0.959 | 5/5 | 1313 | 1672 | — | 上代复测、Barabama/merged、Ruk1ng001/clash、discovered:lemonnova/free-clash-nodes |
| 美国 <1MB/s fdb177 | US | 可用 | 0.684 | 0.796 / 0.643 / 0.684 | 5/5 | 1750 | 1750 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、snakem982/source、discovered:lemonnova/free-clash-nodes |
| 美国 <1MB/s 522448 | US | 可用 | 0.957 | 1.032 / 0.957 / 0.583 | 5/5 | 1750 | 1688 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、discovered:lemonnova/free-clash-nodes |

## 淘汰统计

{"slow_or_download_unstable": 28, "evening_not_qualified": 13, "google_unreachable": 12, "google_precheck_failed": 402, "download_timeout": 1, "download_connection_failed": 13, "duplicate_exit": 8, "download_source_unavailable": 1, "invalid_config": 19, "prescreen_skipped_dead_endpoint": 9288, "prescreen_failed": 12611, "connection_or_region_failed": 66}

下载测试累计读取 2288655348 字节。
URI 保守导出 5 个，无法无损表达 55 个；完整节点以 YAML 为准。
其中 v2rayN 可导入 5 个（亚洲 1 个）；http 类节点 v2rayN 不支持该协议，只保留在 YAML 中。
本轮按出口地区排除 0 个（排除地区：CN）。
