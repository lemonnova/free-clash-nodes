# 当日节点测试结果

完整测速开始于 2026-12-29T19:40:01+08:00（北京时间）。
完整测速完成于 2026-12-29T21:24:18+08:00。
速度为三轮含失败零值的中位下行；HTTPS 耗时包含连接和读取，不是 Ping。
来源一栏列出抓到该节点的公开订阅仓库；完整链接见 [SOURCES.md](SOURCES.md)。

谷歌一栏记录经对应节点访问 Google 的结果。仅发布连通检查通过的节点。

同一实测出口保留一条。去重前 106 条，合并 15 条，最终 91 条。缺少出口证据时不合并。
公开报告用 `exit_group` 标记同一轮实测中的相同出口。不同轮次的编号各自独立。

四个手动优选组都要求双目标连接 5/5、谷歌检查通过，且三轮下载均达标。网页优先要求 HTTPS 中位耗时、谷歌响应都不超过 1 秒，每轮至少 0.5 MB/s。视频优先要求两项耗时都不超过 1.5 秒，每轮至少 2 MB/s。亚洲优选取港、日、新、韩、台、澳，两项耗时都不超过 1.5 秒，每轮至少 0.5 MB/s。美国优选只看实测美国出口，两项耗时都不超过 1.5 秒，每轮至少 1 MB/s，优先稳定的高速线路。各优选组内同一已知出口只取一条。没有符合条件的节点时隐藏该组。这些结果只反映检测时的网络表现，视频平台和 AI 服务可用性需另行确认。

| 节点 | 实测地区 | 谷歌 | 中位 MB/s | 三轮 MB/s | 连接成功 | HTTPS ms | 谷歌 ms | 优选组 | 来源 |
|---|---|---|---:|---|---:|---:|---:|---|---|
| 香港 1-3MB/s 10b6a7 | HK | 可用 | 1.835 | 1.835 / 1.234 / 3.579 | 5/5 | 500 | 531 | 网页优先、亚洲优选 | ripaojiedian/clash、cgp/list.txt、peasoft/raw.txt、ripaojiedian/sub、Diversan313/apex-parser |
| 日本 1-3MB/s a0cb29 | JP | 可用 | 1.410 | 1.410 / 2.415 / 1.180 | 5/5 | 328 | 640 | 网页优先、亚洲优选 | Diversan313/apex-parser |
| 新加坡 6-10MB/s 4b5822 | SG | 可用 | 6.914 | 7.874 / 2.573 / 6.914 | 5/5 | 360 | 750 | 网页优先、视频优先、亚洲优选 | ripaojiedian/clash、cgp/list.txt、Surfboardv2ray/tg、peasoft/raw.txt、node-sub-zixf、ripaojiedian/sub、farshid78/all、snakem982/source、MohammadBahemmat/all、Telegram/vpnine1 |
| 新加坡 1-3MB/s fcb59f | SG | 可用 | 2.709 | 2.474 / 2.709 / 2.860 | 5/5 | 547 | 547 | 网页优先、视频优先、亚洲优选 | rekt0ro/ProxyRift/main/subscriptions/all.txt、rekt0ro/ProxyRift/main/subscriptions/light.txt |
| 新加坡 1-3MB/s df9b4b | SG | 可用 | 1.707 | 1.748 / 1.707 / 1.407 | 5/5 | 562 | 1094 | 亚洲优选 | 上代复测 |
| 新加坡 1-3MB/s 2881ac | SG | 可用 | 1.118 | 1.138 / 1.118 / 1.111 | 5/5 | 2422 | 2343 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 2d12c7 | SG | 可用 | 1.092 | 1.083 / 1.092 / 1.111 | 5/5 | 2391 | 2469 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 331a11 | SG | 可用 | 1.208 | 1.208 / 1.213 / 1.043 | 5/5 | 2391 | 2422 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 0dd74f | SG | 可用 | 1.073 | 1.030 / 1.130 / 1.073 | 5/5 | 2390 | 2421 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 28ff68 | SG | 可用 | 1.169 | 1.169 / 1.026 / 1.180 | 5/5 | 2485 | 2375 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s c1acf5 | SG | 可用 | 1.094 | 1.140 / 1.094 / 1.024 | 5/5 | 2485 | 2391 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 23de07 | SG | 可用 | 1.012 | 1.012 / 1.014 / 0.955 | 5/5 | 2406 | 2375 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s ee4f34 | SG | 可用 | 0.994 | 0.994 / 0.919 / 1.101 | 5/5 | 2484 | 2375 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 0e702e | SG | 可用 | 0.963 | 0.811 / 0.963 / 1.054 | 5/5 | 2454 | 2375 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 8846f9 | SG | 可用 | 0.906 | 0.906 / 0.979 / 0.697 | 5/5 | 2391 | 2359 | — | ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 4d3ae2 | SG | 可用 | 1.041 | 0.598 / 1.047 / 1.041 | 5/5 | 2422 | 2406 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s cfbd92 | SG | 可用 | 1.089 | 1.243 / 1.089 / 1.064 | 5/5 | 2531 | 2452 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s f4b990 | SG | 可用 | 1.056 | 1.039 / 1.056 / 1.073 | 5/5 | 2625 | 2375 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 6db541 | SG | 可用 | 0.972 | 0.941 / 0.972 / 1.300 | 5/5 | 2625 | 2469 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 0d1a93 | SG | 可用 | 1.115 | 1.225 / 0.927 / 1.115 | 5/5 | 2422 | 2562 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 4694af | SG | 可用 | 0.981 | 0.788 / 1.115 / 0.981 | 5/5 | 2625 | 2406 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 99af79 | SG | 可用 | 1.148 | 1.123 / 1.148 / 1.151 | 5/5 | 3391 | 2358 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 0b994a | SG | 可用 | 0.751 | 0.751 / 0.217 / 0.957 | 5/5 | 2390 | 2391 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 9bba17 | SG | 可用 | 0.996 | 0.366 / 0.998 / 0.996 | 5/5 | 3250 | 3438 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 53164c | SG | 可用 | 1.058 | 1.058 / 1.069 / 0.431 | 5/5 | 4265 | 2577 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 台湾 <1MB/s 0de50c | TW | 可用 | 0.996 | 0.713 / 0.996 / 1.047 | 5/5 | 547 | 563 | 网页优先、亚洲优选 | rekt0ro/ProxyRift/main/subscriptions/light.txt |
| 台湾 3-6MB/s dfdf6f | TW | 可用 | 4.923 | 4.611 / 4.972 / 4.923 | 5/5 | 609 | 1125 | 视频优先、亚洲优选 | ripaojiedian/clash、cgp/list.txt、peasoft/raw.txt、ripaojiedian/sub |
| 亚美尼亚 1-3MB/s d32575 | AM | 可用 | 1.730 | 1.690 / 1.730 / 1.736 | 5/5 | 1422 | 1375 | — | 0xRadikal/Free-v2ray-Configs |
| 巴西 1-3MB/s f28340 | BR | 可用 | 1.123 | 1.166 / 1.045 / 1.123 | 5/5 | 1859 | 1875 | — | 上代复测 |
| 巴西 1-3MB/s 986f4d | BR | 可用 | 1.344 | 1.362 / 0.218 / 1.344 | 5/5 | 1657 | 1547 | — | rekt0ro/ProxyRift/main/subscriptions/light.txt |
| BY 1-3MB/s 7469cb | BY | 可用 | 1.754 | 1.848 / 1.510 / 1.754 | 5/5 | 1203 | 1265 | — | 上代复测、0xRadikal/Free-v2ray-Configs、rekt0ro/ProxyRift/main/subscriptions/all.txt、Diversan313/apex-parser |
| 加拿大 <1MB/s 44c499 | CA | 可用 | 0.822 | 0.822 / 0.686 / 2.107 | 5/5 | 1188 | 1156 | — | ripaojiedian/clash、cgp/list.txt、Surfboardv2ray/tg、peasoft/raw.txt、node-sub-zixf、ripaojiedian/sub、snakem982/source、Telegram/vpnine1 |
| 加拿大 1-3MB/s dcd378 | CA | 可用 | 1.022 | 0.577 / 1.022 / 1.418 | 5/5 | 1203 | 608 | — | 上代复测、Ruk1ng001/clash、cgp/list.txt、peasoft/raw.txt、Telegram/mfvpnmfjd、looomix/Node-Configs/main/configs/protocols/AllProtocols.txt、sakha1370/OpenRay |
| 加拿大 1-3MB/s b27bad | CA | 可用 | 2.652 | 2.652 / 2.064 / 2.845 | 5/5 | 1375 | 1453 | 视频优先 | Telegram/ShareCentrePro |
| 德国 <1MB/s 9549c0 | DE | 可用 | 0.546 | 0.519 / 2.089 / 0.546 | 5/5 | 937 | 750 | 网页优先 | Surfboardv2ray/tg、farshid78/all、snakem982/source、Telegram/vpnine1、0xRadikal/Free-v2ray-Configs |
| 德国 1-3MB/s 8e9781 | DE | 可用 | 1.600 | 1.566 / 1.600 / 1.778 | 5/5 | 1469 | 1484 | — | ermaozi/get_subscribe |
| 德国 1-3MB/s 61aee7 | DE | 可用 | 1.816 | 2.032 / 0.793 / 1.816 | 5/5 | 1219 | 1264 | — | recent_pool_retest |
| 德国 1-3MB/s 07055a | DE | 可用 | 2.024 | 1.889 / 2.024 / 2.296 | 5/5 | 1750 | 1609 | — | 0xRadikal/Free-v2ray-Configs |
| 德国 1-3MB/s 080247 | DE | 可用 | 1.246 | 2.198 / 1.246 / 0.705 | 5/5 | 2250 | 1266 | — | ripaojiedian/clash、cgp/list.txt、peasoft/raw.txt、ripaojiedian/sub |
| 德国 <1MB/s a2a3bc | DE | 可用 | 0.589 | 0.163 / 0.589 / 2.327 | 5/5 | 1187 | 843 | — | Surfboardv2ray/tg、farshid78/all |
| 德国 <1MB/s 86e627 | DE | 可用 | 0.961 | 2.474 / 0.191 / 0.961 | 5/5 | 781 | 1577 | — | Surfboardv2ray/tg、snakem982/source、Telegram/vpnine1 |
| 爱沙尼亚 3-6MB/s dc66b6 | EE | 可用 | 5.280 | 2.473 / 5.280 / 5.882 | 5/5 | 515 | 594 | 网页优先、视频优先 | rekt0ro/ProxyRift/main/subscriptions/light.txt |
| 法国 1-3MB/s 13a3cb | FR | 可用 | 1.784 | 0.858 / 1.784 / 1.848 | 5/5 | 1422 | 1421 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 法国 <1MB/s 38de42 | FR | 可用 | 0.845 | 0.755 / 0.845 / 1.636 | 5/5 | 1406 | 1235 | — | looomix/Node-Configs/main/configs/clash/config.yaml |
| 法国 1-3MB/s d7e602 | FR | 可用 | 1.561 | 1.605 / 1.556 / 1.561 | 5/5 | 1703 | 1718 | — | ermaozi/get_subscribe |
| 法国 1-3MB/s adc915 | FR | 可用 | 1.600 | 0.687 / 1.600 / 1.766 | 5/5 | 2093 | 1546 | — | 上代复测、ermaozi/get_subscribe、mahdibland/merged |
| 法国 1-3MB/s ea1d6f | FR | 可用 | 1.600 | 1.600 / 0.053 / 1.759 | 5/5 | 1282 | 2187 | — | 上代复测、Ruk1ng001/clash |
| 英国 1-3MB/s eea57d | GB | 可用 | 1.742 | 2.000 / 1.742 / 1.673 | 5/5 | 1578 | 1547 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 英国 1-3MB/s a7b8a4 | GB | 可用 | 1.002 | 1.002 / 2.090 / 0.826 | 5/5 | 1656 | 1218 | — | ripaojiedian/clash、cgp/list.txt、Surfboardv2ray/tg、peasoft/raw.txt、roosterkid/vless、ripaojiedian/sub、farshid78/all、MohammadBahemmat/all、Telegram/soskeynet |
| 英国 1-3MB/s 078f17 | GB | 可用 | 1.962 | 1.962 / 2.031 / 0.938 | 5/5 | 1375 | 1766 | — | 0xRadikal/Free-v2ray-Configs、Diversan313/apex-parser |
| 英国 <1MB/s 641d95 | GB | 可用 | 0.979 | 0.979 / 1.662 / 0.881 | 5/5 | 2453 | 2218 | — | 上代复测 |
| 以色列 1-3MB/s b92f39 | IL | 可用 | 1.330 | 1.006 / 1.330 / 1.547 | 5/5 | 1687 | 1734 | — | 上代复测 |
| 意大利 1-3MB/s 63d100 | IT | 可用 | 2.265 | 2.338 / 1.985 / 2.265 | 5/5 | 1218 | 1078 | — | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ALIILAPRO/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、farshid78/all、MohammadBahemmat/all、0xRadikal/Free-v2ray-Configs、rekt0ro/ProxyRift/main/subscriptions/all.txt |
| 拉脱维亚 1-3MB/s 1bb905 | LV | 可用 | 2.099 | 2.099 / 2.216 / 1.690 | 5/5 | 1375 | 1000 | — | 0xRadikal/Free-v2ray-Configs、Diversan313/apex-parser |
| 荷兰 1-3MB/s 30889a | NL | 可用 | 2.560 | 2.560 / 2.599 / 2.415 | 5/5 | 1188 | 1234 | 视频优先 | ermaozi/get_subscribe、cgp/list.txt、Surfboardv2ray/tg、ermaozi/v2ray、node-sub-zixf、rekt0ro/ProxyRift/main/subscriptions/all.txt、Diversan313/apex-parser |
| 荷兰 1-3MB/s a25e0b | NL | 可用 | 2.116 | 2.197 / 2.116 / 1.759 | 5/5 | 1359 | 1328 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s e9b681 | NL | 可用 | 1.724 | 1.724 / 1.848 / 1.724 | 5/5 | 1297 | 1202 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s 3653ec | NL | 可用 | 1.571 | 1.471 / 1.784 / 1.571 | 5/5 | 1500 | 1437 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s f1c97a | NL | 可用 | 1.264 | 1.246 / 1.467 / 1.264 | 5/5 | 1453 | 1484 | — | 上代复测 |
| 荷兰 1-3MB/s 71cff6 | NL | 可用 | 2.115 | 2.152 / 2.115 / 2.057 | 5/5 | 1390 | 1610 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s e23b21 | NL | 可用 | 1.467 | 1.580 / 1.333 / 1.467 | 5/5 | 1672 | 1436 | — | 上代复测 |
| 荷兰 1-3MB/s 0b85c0 | NL | 可用 | 1.094 | 1.264 / 1.028 / 1.094 | 5/5 | 1641 | 1375 | — | 上代复测 |
| 荷兰 1-3MB/s baf84e | NL | 可用 | 1.414 | 1.556 / 0.968 / 1.414 | 5/5 | 1656 | 1375 | — | 上代复测 |
| 荷兰 1-3MB/s ca5afe | NL | 可用 | 1.078 | 1.730 / 0.844 / 1.078 | 5/5 | 1453 | 1514 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 荷兰 1-3MB/s 24fc3c | NL | 可用 | 1.442 | 0.841 / 1.442 / 1.615 | 5/5 | 1437 | 1608 | — | 上代复测 |
| 荷兰 1-3MB/s 30ba5a | NL | 可用 | 1.166 | 1.166 / 1.533 / 0.801 | 5/5 | 1422 | 1593 | — | 上代复测 |
| 荷兰 1-3MB/s f3dd62 | NL | 可用 | 1.646 | 1.730 / 0.783 / 1.646 | 5/5 | 1750 | 1655 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 3930a7 | NL | 可用 | 1.454 | 1.471 / 1.454 / 1.403 | 5/5 | 1640 | 2937 | — | 上代复测 |
| 荷兰 1-3MB/s 0f4ecb | NL | 可用 | 1.730 | 2.048 / 1.480 / 1.730 | 5/5 | 2312 | 4516 | — | 上代复测、ermaozi/get_subscribe、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、snakem982/source、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、rekt0ro/ProxyRift/main/subscriptions/all.txt、sakha1370/OpenRay |
| 荷兰 <1MB/s 9521c2 | NL | 可用 | 0.577 | 1.580 / 0.476 / 0.577 | 5/5 | 1610 | 1436 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 117e7e | NL | 可用 | 1.180 | 1.225 / 0.230 / 1.180 | 5/5 | 1594 | 3202 | — | 上代复测、Ruk1ng001/clash |
| 波兰 <1MB/s 4a66fd | PL | 可用 | 0.766 | 0.532 / 0.799 / 0.766 | 5/5 | 1875 | 1500 | — | ermaozi/get_subscribe、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、farshid78/all、0xRadikal/Free-v2ray-Configs |
| 罗马尼亚 1-3MB/s 076c6e | RO | 可用 | 2.090 | 2.090 / 2.090 / 1.903 | 5/5 | 1391 | 1453 | — | ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 693ea8 | RO | 可用 | 1.932 | 1.932 / 2.081 / 1.875 | 5/5 | 1359 | 1485 | — | recent_pool_retest |
| 罗马尼亚 1-3MB/s 665def | RO | 可用 | 1.815 | 2.057 / 1.391 / 1.815 | 5/5 | 1437 | 1452 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 887841 | RO | 可用 | 1.585 | 1.803 / 1.585 / 0.941 | 5/5 | 1391 | 1063 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 046224 | RO | 可用 | 1.848 | 2.064 / 1.848 / 1.326 | 5/5 | 1375 | 1625 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 937480 | RO | 可用 | 1.701 | 0.766 / 1.701 / 1.882 | 5/5 | 1438 | 1609 | — | ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 204edc | RO | 可用 | 1.784 | 1.277 / 1.784 / 1.822 | 5/5 | 1625 | 2016 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 瑞典 1-3MB/s 424b77 | SE | 可用 | 1.213 | 1.213 / 1.115 / 1.962 | 5/5 | 1531 | 1766 | — | ripaojiedian/clash、cgp/list.txt、Surfboardv2ray/tg、peasoft/raw.txt、ripaojiedian/sub、snakem982/source、Telegram/vpnine1 |
| 美国 1-3MB/s fe79bb | US | 可用 | 2.681 | 2.695 / 2.681 / 2.680 | 5/5 | 313 | 297 | 网页优先、视频优先、美国优选 | Diversan313/apex-parser |
| 美国 3-6MB/s 3de188 | US | 可用 | 3.325 | 1.730 / 3.391 / 3.325 | 5/5 | 640 | 735 | 网页优先、美国优选 | rekt0ro/ProxyRift/main/subscriptions/light.txt、Diversan313/apex-parser |
| 美国 1-3MB/s b4fbd6 | US | 可用 | 2.032 | 2.107 / 1.992 / 2.032 | 5/5 | 1062 | 1061 | 美国优选 | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 1-3MB/s 5ce3a1 | US | 可用 | 2.169 | 2.255 / 1.911 / 2.169 | 5/5 | 1188 | 1219 | 美国优选 | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 1-3MB/s 11c7d1 | US | 可用 | 2.116 | 2.116 / 2.151 / 1.889 | 5/5 | 1156 | 1172 | 美国优选 | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 美国 1-3MB/s fcb9f6 | US | 可用 | 1.399 | 1.280 / 1.600 / 1.399 | 5/5 | 1125 | 1171 | 美国优选 | 上代复测 |
| 美国 1-3MB/s 1af870 | US | 可用 | 2.124 | 2.236 / 2.124 / 2.056 | 5/5 | 1328 | 1484 | 视频优先、美国优选 | ripaojiedian/clash、cgp/list.txt、peasoft/raw.txt、node-sub-zixf、ripaojiedian/sub、snakem982/source |
| 美国 1-3MB/s ef7a22 | US | 可用 | 1.657 | 1.657 / 1.164 / 1.673 | 5/5 | 1265 | 1297 | 美国优选 | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 <1MB/s 522448 | US | 可用 | 0.743 | 0.743 / 0.877 / 0.633 | 5/5 | 2657 | 2780 | — | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash |
| 美国 <1MB/s fdb177 | US | 可用 | 0.592 | 0.592 / 0.560 / 0.650 | 5/5 | 3031 | 2515 | — | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash |
| 美国 <1MB/s 1a9ffd | US | 可用 | 0.546 | 0.000 / 0.546 / 1.049 | 5/5 | 2593 | 1515 | — | 上代复测、Barabama/merged、Barabama/cfmem、ermaozi/get_subscribe、Ruk1ng001/clash、Telegram/mfvpnmfjd |

## 淘汰统计

{"google_precheck_failed": 242, "download_timeout": 2, "slow_or_download_unstable": 39, "google_unreachable": 3, "download_connection_failed": 3, "download_source_unavailable": 1, "invalid_config": 34, "prescreen_skipped_dead_endpoint": 8095, "prescreen_failed": 12563, "exit_in_excluded_region": 7, "connection_or_region_failed": 28}

下载测试累计读取 2800366738 字节。
URI 保守导出 10 个，无法无损表达 81 个；完整节点以 YAML 为准。
其中 v2rayN 可导入 10 个（亚洲 1 个）；http 类节点 v2rayN 不支持该协议，只保留在 YAML 中。
本轮按出口地区排除 0 个（排除地区：CN）。
