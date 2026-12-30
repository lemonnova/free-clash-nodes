# 当日节点测试结果

完整测速开始于 2026-12-30T19:40:01+08:00（北京时间）。
完整测速完成于 2026-12-30T23:38:58+08:00。
速度为三轮含失败零值的中位下行；HTTPS 耗时包含连接和读取，不是 Ping。
来源一栏列出抓到该节点的公开订阅仓库；完整链接见 [SOURCES.md](SOURCES.md)。

谷歌一栏记录经对应节点访问 Google 的结果。仅发布连通检查通过的节点。

同一实测出口保留一条。去重前 64 条，合并 4 条，最终 60 条。缺少出口证据时不合并。
公开报告用 `exit_group` 标记同一轮实测中的相同出口。不同轮次的编号各自独立。

四个手动优选组都要求双目标连接 5/5、谷歌检查通过，且三轮下载均达标。网页优先要求 HTTPS 中位耗时、谷歌响应都不超过 1 秒，每轮至少 0.5 MB/s。视频优先要求两项耗时都不超过 1.5 秒，每轮至少 2 MB/s。亚洲优选取港、日、新、韩、台、澳，两项耗时都不超过 1.5 秒，每轮至少 0.5 MB/s。美国优选只看实测美国出口，两项耗时都不超过 1.5 秒，每轮至少 1 MB/s，优先稳定的高速线路。各优选组内同一已知出口只取一条。没有符合条件的节点时隐藏该组。这些结果只反映检测时的网络表现，视频平台和 AI 服务可用性需另行确认。

| 节点 | 实测地区 | 谷歌 | 中位 MB/s | 三轮 MB/s | 连接成功 | HTTPS ms | 谷歌 ms | 优选组 | 来源 |
|---|---|---|---:|---|---:|---:|---:|---|---|
| 新加坡 1-3MB/s 2881ac | SG | 可用 | 1.096 | 1.076 / 1.133 / 1.096 | 5/5 | 2500 | 2437 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 99af79 | SG | 可用 | 1.092 | 1.092 / 1.101 / 1.022 | 5/5 | 2406 | 2483 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 4694af | SG | 可用 | 1.039 | 1.041 / 1.039 / 0.996 | 5/5 | 2406 | 2390 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 4d3ae2 | SG | 可用 | 0.961 | 0.961 / 1.082 / 0.961 | 5/5 | 2250 | 2469 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 331a11 | SG | 可用 | 1.094 | 1.094 / 1.111 / 0.874 | 5/5 | 2422 | 2359 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s c1acf5 | SG | 可用 | 0.939 | 0.939 / 0.852 / 0.989 | 5/5 | 2453 | 2469 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 0b994a | SG | 可用 | 1.008 | 1.008 / 0.845 / 1.041 | 5/5 | 2484 | 2375 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s ee4f34 | SG | 可用 | 1.125 | 1.150 / 1.094 / 1.125 | 5/5 | 2531 | 2422 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 53164c | SG | 可用 | 1.123 | 1.060 / 1.123 / 1.182 | 5/5 | 2344 | 2547 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 9bba17 | SG | 可用 | 1.062 | 1.164 / 1.045 / 1.062 | 5/5 | 2672 | 2156 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s cfbd92 | SG | 可用 | 1.111 | 0.894 / 1.191 / 1.111 | 5/5 | 2344 | 2625 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 2d12c7 | SG | 可用 | 1.018 | 1.018 / 1.191 / 0.884 | 5/5 | 2485 | 2687 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 0e702e | SG | 可用 | 0.849 | 1.067 / 0.849 / 0.830 | 5/5 | 2657 | 2764 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 0dd74f | SG | 可用 | 0.715 | 0.676 / 0.715 / 0.772 | 5/5 | 2532 | 3655 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s df9b4b | SG | 可用 | 0.975 | 1.082 / 0.975 / 0.000 | 5/5 | 671 | 1296 | — | 上代复测 |
| 新加坡 <1MB/s 28ff68 | SG | 可用 | 0.887 | 1.078 / 0.322 / 0.887 | 5/5 | 2375 | 2406 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 23de07 | SG | 可用 | 0.632 | 0.000 / 0.632 / 0.740 | 5/5 | 2875 | 2312 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s e25a1b | SG | 可用 | 0.985 | 1.196 / 0.256 / 0.985 | 5/5 | 2609 | 3015 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 加拿大 1-3MB/s dcd378 | CA | 可用 | 1.816 | 1.316 / 2.016 / 1.816 | 5/5 | 938 | 2125 | — | 上代复测、Barabama/merged、Ruk1ng001/clash、cgp/list.txt、peasoft/raw.txt、Barabama/merged.txt、looomix/Node-Configs/main/configs/protocols/AllProtocols.txt、rekt0ro/ProxyRift/main/subscriptions/all.txt、sakha1370/OpenRay |
| 德国 1-3MB/s b60256 | DE | 可用 | 1.657 | 1.657 / 1.962 / 0.865 | 5/5 | 1234 | 1187 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 德国 1-3MB/s d4f108 | DE | 可用 | 2.073 | 2.072 / 2.438 / 2.073 | 5/5 | 1125 | 1406 | 视频优先 | FreeHarbor/all、FreeHarbor/best、0xRadikal/Free-v2ray-Configs、Diversan313/apex-parser |
| 德国 1-3MB/s 8e9781 | DE | 可用 | 1.528 | 1.410 / 1.528 / 1.679 | 5/5 | 1453 | 1484 | — | 上代复测 |
| 德国 1-3MB/s c962fb | DE | 可用 | 1.169 | 1.341 / 1.169 / 0.341 | 5/5 | 1422 | 1391 | — | ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 爱沙尼亚 1-3MB/s 541566 | EE | 可用 | 1.652 | 1.652 / 1.492 / 2.000 | 5/5 | 1125 | 1171 | — | snakem982/source、Telegram/vpnine1、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、rekt0ro/ProxyRift/main/subscriptions/all.txt、Diversan313/apex-parser |
| 爱沙尼亚 1-3MB/s c5292e | EE | 可用 | 1.300 | 1.300 / 0.349 / 1.822 | 5/5 | 1203 | 1155 | — | snakem982/source、Telegram/vpnine1、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、rekt0ro/ProxyRift/main/subscriptions/all.txt、Diversan313/apex-parser |
| 芬兰 1-3MB/s e1df5a | FI | 可用 | 1.030 | 1.463 / 1.030 / 1.012 | 5/5 | 1187 | 1250 | — | 0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、rekt0ro/ProxyRift/main/subscriptions/all.txt、Diversan313/apex-parser |
| 法国 1-3MB/s adc915 | FR | 可用 | 1.962 | 2.246 / 0.561 / 1.962 | 5/5 | 1593 | 1686 | — | 上代复测 |
| 法国 <1MB/s 13a3cb | FR | 可用 | 0.863 | 2.125 / 0.863 / 0.322 | 5/5 | 1562 | 1593 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 英国 1-3MB/s 641d95 | GB | 可用 | 1.552 | 1.646 / 1.552 / 1.454 | 5/5 | 1469 | 1516 | — | 上代复测 |
| 英国 1-3MB/s 078f17 | GB | 可用 | 1.140 | 2.276 / 1.140 / 0.795 | 5/5 | 1390 | 1811 | — | 上代复测、0xRadikal/Free-v2ray-Configs、rekt0ro/ProxyRift/main/subscriptions/all.txt |
| 英国 1-3MB/s eea57d | GB | 可用 | 1.778 | 1.889 / 1.778 / 1.636 | 5/5 | 1593 | 2718 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 以色列 1-3MB/s b92f39 | IL | 可用 | 1.446 | 1.399 / 1.471 / 1.446 | 5/5 | 1516 | 1766 | — | 上代复测 |
| 意大利 1-3MB/s ce70e5 | IT | 可用 | 2.099 | 2.099 / 2.317 / 2.016 | 5/5 | 1218 | 1109 | 视频优先 | peasoft/NoMoreWalls、Barabama/merged、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ALIILAPRO/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、farshid78/all、snakem982/source、Telegram/vpnine1、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、rekt0ro/ProxyRift/main/subscriptions/all.txt |
| 荷兰 1-3MB/s bccdd2 | NL | 可用 | 2.179 | 2.107 / 2.813 / 2.179 | 5/5 | 828 | 936 | 网页优先、视频优先 | peasoft/NoMoreWalls、Barabama/merged、ripaojiedian/clash、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、ripaojiedian/sub、snakem982/source、mahdibland/merged、Telegram/vpnine1、looomix/Node-Configs/main/configs/clash/config.yaml |
| 荷兰 1-3MB/s 85367d | NL | 可用 | 2.652 | 2.652 / 2.783 / 2.217 | 5/5 | 1282 | 1358 | 视频优先 | Ruk1ng001/clash |
| 荷兰 1-3MB/s 3930a7 | NL | 可用 | 1.384 | 1.533 / 0.838 / 1.384 | 5/5 | 1390 | 1436 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s a1920f | NL | 可用 | 1.355 | 1.355 / 0.544 / 1.438 | 5/5 | 1453 | 1469 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s 71cff6 | NL | 可用 | 1.772 | 1.772 / 1.556 / 2.040 | 5/5 | 1625 | 1375 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s f3dd62 | NL | 可用 | 1.261 | 1.362 / 1.261 / 1.108 | 5/5 | 1422 | 1655 | — | 上代复测 |
| 荷兰 1-3MB/s 117e7e | NL | 可用 | 1.261 | 1.039 / 1.387 / 1.261 | 5/5 | 1625 | 1405 | — | 上代复测 |
| 荷兰 1-3MB/s f1c97a | NL | 可用 | 1.096 | 1.096 / 1.344 / 0.998 | 5/5 | 1625 | 1640 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 9521c2 | NL | 可用 | 1.515 | 1.556 / 0.746 / 1.515 | 5/5 | 1672 | 1468 | — | 上代复测 |
| 荷兰 <1MB/s e23b21 | NL | 可用 | 0.652 | 0.914 / 0.585 / 0.652 | 5/5 | 1625 | 1719 | — | 上代复测 |
| 荷兰 1-3MB/s 30ba5a | NL | 可用 | 1.471 | 0.877 / 1.552 / 1.471 | 5/5 | 1625 | 1766 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s baf84e | NL | 可用 | 1.566 | 1.566 / 0.908 / 1.600 | 5/5 | 1672 | 3047 | — | 上代复测 |
| 荷兰 1-3MB/s 3653ec | NL | 可用 | 1.493 | 1.493 / 1.519 / 0.373 | 5/5 | 1437 | 1469 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s 24fc3c | NL | 可用 | 1.488 | 1.488 / 0.463 / 1.605 | 5/5 | 1594 | 1483 | — | 上代复测 |
| 荷兰 <1MB/s 0b85c0 | NL | 可用 | 0.895 | 1.497 / 0.247 / 0.895 | 5/5 | 1625 | 1625 | — | 上代复测、Ruk1ng001/clash |
| 波兰 1-3MB/s 681896 | PL | 可用 | 1.286 | 0.488 / 1.538 / 1.286 | 5/5 | 1438 | 1452 | — | ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 罗马尼亚 1-3MB/s 046224 | RO | 可用 | 1.736 | 2.048 / 1.736 / 1.615 | 5/5 | 1375 | 1593 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 <1MB/s 880ce6 | RO | 可用 | 0.968 | 0.968 / 0.911 / 2.008 | 5/5 | 1453 | 1594 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 <1MB/s 2dabf2 | RO | 可用 | 0.929 | 0.929 / 1.306 / 0.626 | 5/5 | 1422 | 1672 | — | Ruk1ng001/clash |
| 罗马尼亚 <1MB/s 076c6e | RO | 可用 | 0.940 | 0.940 / 1.002 / 0.354 | 5/5 | 1500 | 1594 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 瑞典 1-3MB/s fcb4e4 | SE | 可用 | 1.875 | 1.135 / 1.875 / 2.082 | 5/5 | 1172 | 1156 | — | snakem982/source、Telegram/vpnine1、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、sakha1370/OpenRay、Diversan313/apex-parser |
| 美国 1-3MB/s b4fbd6 | US | 可用 | 2.056 | 1.911 / 2.056 / 2.073 | 5/5 | 1047 | 1047 | 美国优选 | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 1-3MB/s fcb9f6 | US | 可用 | 1.684 | 1.684 / 1.575 / 1.701 | 5/5 | 1156 | 1187 | 美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s 5ce3a1 | US | 可用 | 1.955 | 1.101 / 1.955 / 1.992 | 5/5 | 1250 | 1280 | 美国优选 | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 1-3MB/s fdb177 | US | 可用 | 1.365 | 1.365 / 1.355 / 1.384 | 5/5 | 2047 | 3265 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash |
| 美国 1-3MB/s 5315ec | US | 可用 | 1.000 | 0.757 / 1.000 / 1.113 | 5/5 | 2031 | 3515 | — | Barabama/merged、Ruk1ng001/clash、snakem982/source |
| 美国 1-3MB/s 522448 | US | 可用 | 1.373 | 1.384 / 1.280 / 1.373 | 5/5 | 2031 | 3781 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |

## 淘汰统计

{"google_precheck_failed": 134, "resume_exit_unconfirmed": 6, "slow_or_download_unstable": 41, "google_unreachable": 20, "download_connection_failed": 6, "runtime_untested": 116, "prescreen_unavailable": 1, "invalid_config": 40, "prescreen_skipped_dead_endpoint": 7648, "prescreen_failed": 14112, "connection_or_region_failed": 33, "exit_in_excluded_region": 1}

下载测试累计读取 2369802718 字节。
URI 保守导出 3 个，无法无损表达 57 个；完整节点以 YAML 为准。
其中 v2rayN 可导入 3 个（亚洲 0 个）；http 类节点 v2rayN 不支持该协议，只保留在 YAML 中。
本轮按出口地区排除 0 个（排除地区：CN）。
