# 当日节点测试结果

完整测速开始于 2026-12-28T19:40:01+08:00（北京时间）。
完整测速完成于 2026-12-28T21:27:06+08:00。
Google 复核完成时间为 2026-12-29T00:35:39+08:00。下载速度和出口地区沿用原测量结果。
晚间共复核 86 条，首轮通过 72 条，两轮均通过 71 条。谷歌耗时取两轮中较慢的一次。
上一版 77 条普通线路中，本轮保留 71 条，另有 0 条恢复。
本轮未通过 15 条，按每条线路最后一次检查统计，TLS 连接失败 12 条、超时 3 条。
速度为三轮含失败零值的中位下行；HTTPS 耗时包含连接和读取，不是 Ping。
来源一栏列出抓到该节点的公开订阅仓库；完整链接见 [SOURCES.md](SOURCES.md)。

谷歌一栏记录经对应节点访问 Google 的结果。仅发布连通检查通过的节点。

同一实测出口保留一条。去重前 71 条，合并 0 条，最终 71 条。缺少出口证据时不合并。
公开报告用 `exit_group` 标记同一轮实测中的相同出口。不同轮次的编号各自独立。

四个手动优选组都要求双目标连接 5/5、谷歌检查通过，且三轮下载均达标。网页优先要求 HTTPS 中位耗时、谷歌响应都不超过 1 秒，每轮至少 0.5 MB/s。视频优先要求两项耗时都不超过 1.5 秒，每轮至少 2 MB/s。亚洲优选取港、日、新、韩、台、澳，两项耗时都不超过 1.5 秒，每轮至少 0.5 MB/s。美国优选只看实测美国出口，两项耗时都不超过 1.5 秒，每轮至少 1 MB/s，优先稳定的高速线路。各优选组内同一已知出口只取一条。没有符合条件的节点时隐藏该组。这些结果只反映检测时的网络表现，视频平台和 AI 服务可用性需另行确认。

| 节点 | 实测地区 | 谷歌 | 中位 MB/s | 三轮 MB/s | 连接成功 | HTTPS ms | 谷歌 ms | 优选组 | 来源 |
|---|---|---|---:|---|---:|---:|---:|---|---|
| 新加坡 1-3MB/s df9b4b | SG | 可用 | 1.369 | 1.502 / 1.354 / 1.369 | 5/5 | 875 | 1077 | 亚洲优选 | recent_pool_retest |
| 新加坡 1-3MB/s 4694af | SG | 可用 | 1.153 | 1.140 / 1.234 / 1.153 | 5/5 | 2328 | 2343 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s cfbd92 | SG | 可用 | 1.148 | 1.153 / 1.148 / 1.054 | 5/5 | 2375 | 2327 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 331a11 | SG | 可用 | 1.118 | 0.966 / 1.118 / 1.210 | 5/5 | 2359 | 2391 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s c1acf5 | SG | 可用 | 1.106 | 0.952 / 1.106 / 1.128 | 5/5 | 2437 | 2406 | — | ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s d59570 | SG | 可用 | 1.087 | 1.087 / 1.205 / 0.938 | 5/5 | 2469 | 2500 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 0e702e | SG | 可用 | 0.952 | 0.862 / 0.952 / 1.006 | 5/5 | 2375 | 2500 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 0b994a | SG | 可用 | 0.909 | 1.255 / 0.909 / 0.852 | 5/5 | 2281 | 2406 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 6db541 | SG | 可用 | 1.030 | 0.795 / 1.030 / 1.243 | 5/5 | 2422 | 2437 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s f4b990 | SG | 可用 | 1.128 | 1.099 / 1.161 / 1.128 | 5/5 | 2391 | 2625 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s ee4f34 | SG | 可用 | 1.106 | 1.049 / 1.106 / 1.108 | 5/5 | 2360 | 2531 | — | ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 2881ac | SG | 可用 | 1.125 | 1.164 / 1.125 / 1.039 | 5/5 | 2390 | 2688 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 2d12c7 | SG | 可用 | 1.133 | 1.016 / 1.133 / 1.182 | 5/5 | 2360 | 2531 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s e6f1f4 | SG | 可用 | 1.002 | 1.174 / 1.002 / 0.869 | 5/5 | 2516 | 2531 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 99af79 | SG | 可用 | 1.006 | 0.866 / 1.133 / 1.006 | 5/5 | 2406 | 2515 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 0d1a93 | SG | 可用 | 1.120 | 1.014 / 1.120 / 1.191 | 5/5 | 2359 | 2843 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 9bba17 | SG | 可用 | 1.014 | 1.014 / 1.103 / 0.461 | 5/5 | 2000 | 2235 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 23de07 | SG | 可用 | 0.909 | 0.909 / 0.182 / 0.981 | 5/5 | 2360 | 2452 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 53164c | SG | 可用 | 1.101 | 1.101 / 1.172 / 0.348 | 5/5 | 2515 | 2578 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 28ff68 | SG | 可用 | 1.103 | 1.103 / 0.000 / 1.125 | 5/5 | 2500 | 2875 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 巴西 1-3MB/s f28340 | BR | 可用 | 1.151 | 1.151 / 1.113 / 1.243 | 5/5 | 1843 | 4625 | — | 上代复测 |
| BY 1-3MB/s 7469cb | BY | 可用 | 1.869 | 2.255 / 1.778 / 1.869 | 5/5 | 1187 | 2468 | — | 0xRadikal/Free-v2ray-Configs、rekt0ro/ProxyRift/main/subscriptions/all.txt、Diversan313/apex-parser |
| 加拿大 3-6MB/s dcd378 | CA | 可用 | 4.614 | 2.296 / 4.614 / 5.118 | 5/5 | 640 | 1983 | — | Ruk1ng001/clash、peasoft/raw.txt、sakha1370/OpenRay |
| 德国 3-6MB/s caa269 | DE | 可用 | 5.887 | 3.390 / 5.887 / 6.098 | 5/5 | 547 | 1125 | 视频优先 | Ruk1ng001/clash、peasoft/raw.txt、looomix/Node-Configs/main/configs/protocols/AllProtocols.txt |
| 德国 1-3MB/s 82fa9d | DE | 可用 | 1.882 | 1.631 / 2.115 / 1.882 | 5/5 | 1031 | 1094 | — | looomix/Node-Configs/main/configs/clash/config.yaml、rekt0ro/ProxyRift/main/subscriptions/light.txt |
| 德国 1-3MB/s ac79fd | DE | 可用 | 1.547 | 1.673 / 1.547 / 1.199 | 5/5 | 1453 | 1359 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 德国 1-3MB/s b60256 | DE | 可用 | 1.615 | 2.226 / 0.698 / 1.615 | 5/5 | 1187 | 1297 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 德国 <1MB/s 1e985e | DE | 可用 | 0.753 | 0.864 / 0.753 / 0.447 | 5/5 | 985 | 1155 | — | Diversan313/apex-parser |
| 德国 <1MB/s c962fb | DE | 可用 | 0.943 | 0.124 / 1.087 / 0.943 | 5/5 | 1375 | 1422 | — | ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 爱沙尼亚 1-3MB/s 37fd93 | EE | 可用 | 1.631 | 1.373 / 1.631 / 1.869 | 5/5 | 1156 | 1188 | — | 上代复测、Barabama/merged、cgp/list.txt、peasoft/raw.txt、snakem982/source、looomix/Node-Configs/main/configs/clash/config.yaml、rekt0ro/ProxyRift/main/subscriptions/all.txt、sakha1370/OpenRay |
| 法国 1-3MB/s ea1d6f | FR | 可用 | 1.641 | 1.520 / 1.641 / 1.684 | 5/5 | 1156 | 1281 | — | Ruk1ng001/clash |
| 法国 1-3MB/s adc915 | FR | 可用 | 1.679 | 1.679 / 1.380 / 1.962 | 5/5 | 1641 | 1655 | — | recent_pool_retest |
| 法国 1-3MB/s 67b649 | FR | 可用 | 1.605 | 1.605 / 0.062 / 1.646 | 5/5 | 1250 | 1234 | — | 上代复测 |
| 法国 1-3MB/s 13a3cb | FR | 可用 | 1.822 | 1.822 / 0.322 / 2.115 | 5/5 | 1437 | 1422 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 英国 1-3MB/s 641d95 | GB | 可用 | 1.542 | 1.467 / 1.542 / 1.547 | 5/5 | 1500 | 1516 | — | 上代复测 |
| 英国 1-3MB/s eea57d | GB | 可用 | 1.946 | 1.946 / 1.442 / 1.977 | 5/5 | 1484 | 1640 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 以色列 1-3MB/s b92f39 | IL | 可用 | 1.533 | 1.657 / 1.166 / 1.533 | 5/5 | 1672 | 3093 | — | 上代复测 |
| 荷兰 1-3MB/s 0f4ecb | NL | 可用 | 2.275 | 1.848 / 2.393 / 2.275 | 5/5 | 1000 | 1234 | — | ermaozi/get_subscribe、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、farshid78/all、snakem982/source、looomix/Node-Configs/main/configs/clash/config.yaml、sakha1370/OpenRay |
| 荷兰 1-3MB/s 7314a9 | NL | 可用 | 1.784 | 1.784 / 1.736 / 1.790 | 5/5 | 1375 | 1453 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s ca5afe | NL | 可用 | 1.646 | 1.646 / 1.506 / 1.707 | 5/5 | 1468 | 1484 | — | Ruk1ng001/clash |
| 荷兰 1-3MB/s 3653ec | NL | 可用 | 1.484 | 1.515 / 1.484 / 1.130 | 5/5 | 1453 | 1469 | — | ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s 71cff6 | NL | 可用 | 2.098 | 1.668 / 2.179 / 2.098 | 5/5 | 1594 | 1641 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s baf84e | NL | 可用 | 1.528 | 1.528 / 1.718 / 1.442 | 5/5 | 1578 | 1797 | — | 上代复测 |
| 荷兰 1-3MB/s b786f7 | NL | 可用 | 1.399 | 1.267 / 1.538 / 1.399 | 5/5 | 1766 | 1811 | — | 0xRadikal/Free-v2ray-Configs、sakha1370/OpenRay、Diversan313/apex-parser |
| 荷兰 1-3MB/s 30ba5a | NL | 可用 | 1.434 | 1.506 / 1.434 / 1.261 | 5/5 | 1500 | 1875 | — | recent_pool_retest |
| 荷兰 1-3MB/s f3dd62 | NL | 可用 | 1.380 | 1.380 / 0.710 / 1.384 | 5/5 | 1454 | 2000 | — | Ruk1ng001/clash |
| 荷兰 1-3MB/s f1c97a | NL | 可用 | 1.362 | 1.089 / 1.556 / 1.362 | 5/5 | 1672 | 2077 | — | recent_pool_retest |
| 荷兰 1-3MB/s 117e7e | NL | 可用 | 2.008 | 2.048 / 1.566 / 2.008 | 5/5 | 1406 | 2672 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 荷兰 6-10MB/s 6c9491 | NL | 可用 | 9.143 | 2.404 / 9.143 / 11.380 | 5/5 | 640 | 3437 | — | peasoft/raw.txt、farshid78/all |
| 荷兰 <1MB/s 9521c2 | NL | 可用 | 0.979 | 0.979 / 0.433 / 1.502 | 5/5 | 1656 | 1703 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 <1MB/s 24fc3c | NL | 可用 | 0.624 | 1.326 / 0.624 / 0.266 | 5/5 | 1625 | 1672 | — | 上代复测 |
| 荷兰 1-3MB/s 0b85c0 | NL | 可用 | 1.463 | 1.566 / 0.098 / 1.463 | 5/5 | 1578 | 1702 | — | 上代复测 |
| 荷兰 1-3MB/s 3930a7 | NL | 可用 | 1.028 | 1.028 / 0.403 / 1.174 | 5/5 | 1703 | 2702 | — | 上代复测 |
| 荷兰 <1MB/s e23b21 | NL | 可用 | 0.881 | 0.881 / 0.302 / 1.467 | 5/5 | 1438 | 3296 | — | 上代复测 |
| 波兰 <1MB/s ef4b81 | PL | 可用 | 0.668 | 0.714 / 0.668 / 0.645 | 5/5 | 1891 | 2983 | — | 0xRadikal/Free-v2ray-Configs、rekt0ro/ProxyRift/main/subscriptions/all.txt |
| 波兰 <1MB/s 4e251a | PL | 可用 | 0.632 | 0.226 / 0.632 / 0.666 | 5/5 | 1813 | 2250 | — | 0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、rekt0ro/ProxyRift/main/subscriptions/all.txt、Diversan313/apex-parser |
| 罗马尼亚 1-3MB/s 5e9331 | RO | 可用 | 1.910 | 1.855 / 1.917 / 1.910 | 5/5 | 1407 | 1437 | — | recent_pool_retest |
| 罗马尼亚 1-3MB/s 887841 | RO | 可用 | 1.742 | 2.179 / 1.742 / 1.620 | 5/5 | 1453 | 1452 | — | Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 665def | RO | 可用 | 2.143 | 2.349 / 2.143 / 1.896 | 5/5 | 1485 | 1594 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 2dabf2 | RO | 可用 | 2.081 | 2.081 / 2.207 / 1.835 | 5/5 | 1594 | 1608 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 046224 | RO | 可用 | 1.772 | 2.040 / 1.772 / 1.571 | 5/5 | 1500 | 1733 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 204edc | RO | 可用 | 1.538 | 1.538 / 1.403 / 1.809 | 5/5 | 1969 | 1718 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 880ce6 | RO | 可用 | 1.216 | 0.652 / 1.216 / 1.467 | 5/5 | 1453 | 1891 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 1-3MB/s b4fbd6 | US | 可用 | 2.151 | 1.962 / 2.327 / 2.151 | 5/5 | 1032 | 1062 | 美国优选 | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 1-3MB/s 5ce3a1 | US | 可用 | 1.939 | 1.939 / 1.778 / 2.217 | 5/5 | 1203 | 1296 | 美国优选 | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 1-3MB/s ef7a22 | US | 可用 | 1.875 | 1.875 / 1.896 / 1.712 | 5/5 | 1266 | 1343 | 美国优选 | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 1-3MB/s fcb9f6 | US | 可用 | 1.580 | 1.488 / 1.580 / 1.585 | 5/5 | 1187 | 1437 | 美国优选 | recent_pool_retest |
| 美国 1-3MB/s 1a9ffd | US | 可用 | 1.407 | 1.369 / 1.407 / 1.422 | 5/5 | 2297 | 3172 | — | Barabama/merged、Barabama/cfmem、Ruk1ng001/clash |
| 美国 1-3MB/s 0a48ea | US | 可用 | 1.337 | 1.277 / 1.376 / 1.337 | 5/5 | 3110 | 2625 | — | Barabama/merged、Barabama/cfmem、Ruk1ng001/clash |
| 美国 1-3MB/s c5b25b | US | 可用 | 1.240 | 1.264 / 1.177 / 1.240 | 5/5 | 2297 | 5562 | — | Barabama/merged、Barabama/cfmem、Ruk1ng001/clash |
| 美国 <1MB/s daa6ad | US | 可用 | 0.863 | 0.863 / 1.323 / 0.097 | 5/5 | 1157 | 1155 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |

## 淘汰统计

{"google_unreachable": 20, "google_precheck_failed": 287, "slow_or_download_unstable": 32, "duplicate_exit": 16, "download_connection_failed": 2, "final_recheck_failed": 2, "download_source_unavailable": 1, "download_timeout": 1, "invalid_config": 41, "prescreen_skipped_dead_endpoint": 8261, "prescreen_failed": 12597, "connection_or_region_failed": 41, "exit_in_excluded_region": 3}

下载测试累计读取 2698833567 字节。
URI 保守导出 6 个，无法无损表达 65 个；完整节点以 YAML 为准。
其中 v2rayN 可导入 6 个（亚洲 0 个）；http 类节点 v2rayN 不支持该协议，只保留在 YAML 中。
本轮按出口地区排除 0 个（排除地区：CN）。
