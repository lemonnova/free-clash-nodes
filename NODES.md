# 当日节点测试结果

检测时间：2026-12-25T19:40:01+08:00（北京时间）。
速度为三轮含失败零值的中位下行；HTTPS 耗时包含连接和读取，不是 Ping。
来源一栏列出抓到该节点的公开订阅仓库；完整链接见 [SOURCES.md](SOURCES.md)。

谷歌一栏记录经对应节点访问 Google 的结果。仅发布连通检查通过的节点。

同一实测出口保留一条。去重前 114 条，合并 3 条，最终 111 条。缺少出口证据时不合并。

四个手动优选组都要求双目标连接 5/5、谷歌检查通过，且三轮下载均达标。网页优先要求 HTTPS 中位耗时、谷歌响应都不超过 1 秒，每轮至少 0.5 MB/s。视频优先要求两项耗时都不超过 1.5 秒，每轮至少 2 MB/s。亚洲优选取港、日、新、韩、台、澳，两项耗时都不超过 1.5 秒，每轮至少 0.5 MB/s。美国优选只看实测美国出口，两项耗时都不超过 1.5 秒，每轮至少 1 MB/s，优先稳定的高速线路。各优选组内同一已知出口只取一条。没有符合条件的节点时隐藏该组。这些结果只反映检测时的网络表现，视频平台和 AI 服务可用性需另行确认。

| 节点 | 实测地区 | 谷歌 | 中位 MB/s | 三轮 MB/s | 连接成功 | HTTPS ms | 谷歌 ms | 优选组 | 来源 |
|---|---|---|---:|---|---:|---:|---:|---|---|
| 香港 3-6MB/s 1691b3 | HK | 可用 | 3.658 | 3.556 / 3.820 / 3.658 | 5/5 | 219 | 203 | 网页优先、视频优先、亚洲优选 | SoulBoy/free-nodes-clash |
| 新加坡 1-3MB/s 02661c | SG | 可用 | 2.814 | 2.709 / 3.029 / 2.814 | 5/5 | 687 | 672 | 网页优先、视频优先、亚洲优选 | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、peasoft/raw.txt、zhangkai/passcro、farshid78/all、snakem982/source |
| 新加坡 <1MB/s 37d604 | SG | 可用 | 0.914 | 1.138 / 0.914 / 0.906 | 5/5 | 2031 | 2094 | — | 上代复测、zhangkai/passcro |
| 新加坡 3-6MB/s df9b4b | SG | 可用 | 3.325 | 3.325 / 3.658 / 3.303 | 5/5 | 2375 | 1140 | — | 上代复测 |
| 新加坡 1-3MB/s 76317e | SG | 可用 | 1.237 | 1.216 / 1.237 / 1.261 | 5/5 | 2469 | 2484 | — | Ruk1ng001/clash、zhangkai/passcro |
| 新加坡 1-3MB/s 53164c | SG | 可用 | 1.172 | 1.177 / 1.172 / 1.161 | 5/5 | 2500 | 2359 | — | 上代复测、zhangkai/passcro |
| 新加坡 1-3MB/s e6f1f4 | SG | 可用 | 1.228 | 1.153 / 1.231 / 1.228 | 5/5 | 2406 | 2452 | — | 上代复测、zhangkai/passcro |
| 新加坡 <1MB/s e25a1b | SG | 可用 | 0.987 | 0.893 / 0.987 / 1.255 | 5/5 | 2375 | 2343 | — | zhangkai/passcro |
| 新加坡 <1MB/s 87895b | SG | 可用 | 0.859 | 0.844 / 0.859 / 0.989 | 5/5 | 2375 | 2469 | — | 上代复测、zhangkai/passcro |
| 新加坡 1-3MB/s 0d1a93 | SG | 可用 | 1.166 | 1.166 / 0.819 / 1.313 | 5/5 | 2437 | 2359 | — | zhangkai/passcro |
| 新加坡 1-3MB/s 0b994a | SG | 可用 | 1.111 | 0.811 / 1.111 / 1.199 | 5/5 | 2422 | 2359 | — | 上代复测、zhangkai/passcro |
| 新加坡 1-3MB/s 24d91a | SG | 可用 | 1.145 | 1.145 / 1.296 / 0.594 | 5/5 | 2359 | 2390 | — | Ruk1ng001/clash、zhangkai/passcro |
| 新加坡 1-3MB/s 4694af | SG | 可用 | 1.106 | 1.106 / 1.094 / 1.196 | 5/5 | 2594 | 2483 | — | zhangkai/passcro |
| 新加坡 <1MB/s ee4f34 | SG | 可用 | 0.988 | 1.365 / 0.762 / 0.988 | 5/5 | 2703 | 2438 | — | zhangkai/passcro |
| 新加坡 1-3MB/s cfbd92 | SG | 可用 | 1.243 | 1.243 / 0.722 / 1.258 | 5/5 | 2641 | 2515 | — | zhangkai/passcro |
| 新加坡 1-3MB/s 331a11 | SG | 可用 | 1.274 | 1.274 / 1.287 / 0.977 | 5/5 | 2375 | 2905 | — | zhangkai/passcro |
| 新加坡 1-3MB/s 23de07 | SG | 可用 | 1.188 | 1.188 / 1.208 / 0.875 | 5/5 | 2797 | 2296 | — | 上代复测、zhangkai/passcro |
| 新加坡 1-3MB/s 0e702e | SG | 可用 | 1.240 | 1.240 / 1.258 / 0.675 | 5/5 | 2406 | 3343 | — | zhangkai/passcro |
| 新加坡 1-3MB/s 2881ac | SG | 可用 | 1.191 | 1.358 / 1.191 / 0.401 | 5/5 | 2313 | 2406 | — | zhangkai/passcro |
| 新加坡 1-3MB/s 8846f9 | SG | 可用 | 1.258 | 1.258 / 1.316 / 0.172 | 5/5 | 2375 | 2202 | — | zhangkai/passcro |
| 新加坡 1-3MB/s 2d12c7 | SG | 可用 | 1.153 | 0.395 / 1.153 / 1.293 | 5/5 | 2390 | 2672 | — | zhangkai/passcro |
| 新加坡 <1MB/s 28ff68 | SG | 可用 | 0.564 | 1.267 / 0.290 / 0.564 | 5/5 | 2562 | 2500 | — | 上代复测、Ruk1ng001/clash、zhangkai/passcro |
| 巴西 1-3MB/s e1fca5 | BR | 可用 | 1.101 | 1.101 / 1.067 / 1.735 | 5/5 | 1125 | 1125 | — | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、peasoft/raw.txt、farshid78/all、snakem982/source |
| 巴西 1-3MB/s df230b | BR | 可用 | 1.547 | 0.919 / 1.754 / 1.547 | 5/5 | 1125 | 1140 | — | peasoft/NoMoreWalls、ermaozi/get_subscribe、Ruk1ng001/clash、Ruk1ng001/v2ray、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、zhangkai/passcro、node-sub-zixf、Pawdroid/sub、farshid78/all、snakem982/source、mahdibland/merged |
| 巴西 1-3MB/s dc1c93 | BR | 可用 | 1.741 | 1.741 / 0.501 / 1.778 | 5/5 | 1110 | 1125 | — | ermaozi/get_subscribe、Ruk1ng001/clash、Ruk1ng001/v2ray、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ermaozi/v2ray、zhangkai/passcro、node-sub-zixf、farshid78/all、snakem982/source、MohammadBahemmat/all、mahdibland/merged |
| 巴西 1-3MB/s 287093 | BR | 可用 | 1.646 | 0.392 / 1.662 / 1.646 | 5/5 | 1484 | 1531 | — | cgp/list.yml、cgp/list.txt、zhangkai/passcro、snakem982/source、Telegram/vpnine1 |
| 巴西 1-3MB/s e693cf | BR | 可用 | 1.641 | 1.657 / 0.202 / 1.641 | 5/5 | 1468 | 1515 | — | peasoft/NoMoreWalls、Surfboardv2ray/tg、ALIILAPRO/v2ray、peasoft/raw.txt、zhangkai/passcro、farshid78/all |
| 巴西 1-3MB/s f28340 | BR | 可用 | 1.290 | 1.290 / 1.323 / 0.086 | 5/5 | 1843 | 2093 | — | recent_pool_retest |
| 加拿大 1-3MB/s 63ac50 | CA | 可用 | 2.626 | 2.626 / 2.612 / 2.798 | 5/5 | 1484 | 1469 | 视频优先 | MohammadBahemmat/all、Telegram/ShareCentrePro |
| 德国 1-3MB/s f39bed | DE | 可用 | 2.462 | 2.169 / 2.462 / 2.535 | 5/5 | 782 | 858 | 网页优先、视频优先 | cgp/list.yml、cgp/list.txt、snakem982/source、Telegram/vpnine1 |
| 德国 1-3MB/s de2fa1 | DE | 可用 | 2.107 | 2.107 / 2.509 / 2.107 | 5/5 | 1140 | 1186 | 视频优先 | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、zhangkai/passcro、snakem982/source、MohammadBahemmat/all、Telegram/vpnine1 |
| 德国 1-3MB/s 61aee7 | DE | 可用 | 1.293 | 1.293 / 1.610 / 0.564 | 5/5 | 1219 | 1186 | — | 上代复测 |
| 德国 1-3MB/s ac79fd | DE | 可用 | 1.551 | 1.551 / 1.766 / 1.510 | 5/5 | 1469 | 1265 | — | 上代复测、zhangkai/passcro |
| 德国 <1MB/s c962fb | DE | 可用 | 0.540 | 0.540 / 0.601 / 0.058 | 5/5 | 1485 | 1405 | — | zhangkai/passcro |
| 法国 1-3MB/s adc915 | FR | 可用 | 1.862 | 1.862 / 1.377 / 1.969 | 5/5 | 1547 | 1547 | — | 上代复测 |
| 法国 1-3MB/s 4898e2 | FR | 可用 | 1.320 | 1.180 / 1.492 / 1.320 | 5/5 | 1750 | 2187 | — | ermaozi/get_subscribe、Ruk1ng001/clash |
| 法国 1-3MB/s cba865 | FR | 可用 | 1.869 | 1.869 / 0.095 / 2.142 | 5/5 | 1438 | 1577 | — | 上代复测 |
| 英国 1-3MB/s eea57d | GB | 可用 | 1.199 | 1.199 / 1.954 / 1.076 | 5/5 | 1500 | 1578 | — | zhangkai/passcro |
| 英国 1-3MB/s 38a6c4 | GB | 可用 | 1.277 | 0.872 / 1.418 / 1.277 | 5/5 | 1516 | 1516 | — | 上代复测 |
| 英国 1-3MB/s 641d95 | GB | 可用 | 1.459 | 0.273 / 1.459 / 1.748 | 5/5 | 1469 | 1468 | — | 上代复测 |
| 以色列 1-3MB/s b92f39 | IL | 可用 | 1.556 | 1.736 / 1.556 / 1.502 | 5/5 | 1719 | 1577 | — | recent_pool_retest |
| 墨西哥 1-3MB/s 7c151e | MX | 可用 | 1.903 | 1.848 / 1.903 / 2.426 | 5/5 | 1000 | 1233 | — | zhangkai/passcro |
| 荷兰 1-3MB/s ead290 | NL | 可用 | 1.947 | 0.973 / 1.947 / 2.107 | 5/5 | 1172 | 1014 | — | zhangkai/passcro |
| 荷兰 1-3MB/s a1920f | NL | 可用 | 1.747 | 1.662 / 1.822 / 1.747 | 5/5 | 1454 | 1266 | — | zhangkai/passcro |
| 荷兰 1-3MB/s 588d51 | NL | 可用 | 1.556 | 1.575 / 1.556 / 1.502 | 5/5 | 1468 | 1484 | — | 上代复测、zhangkai/passcro |
| 荷兰 1-3MB/s 927e73 | NL | 可用 | 1.438 | 1.451 / 1.438 / 1.036 | 5/5 | 1438 | 1468 | — | 上代复测 |
| 荷兰 1-3MB/s d468f4 | NL | 可用 | 1.369 | 1.463 / 0.823 / 1.369 | 5/5 | 1407 | 1483 | — | 上代复测、Ruk1ng001/clash、zhangkai/passcro |
| 荷兰 1-3MB/s bbcb8f | NL | 可用 | 1.073 | 1.497 / 0.526 / 1.073 | 5/5 | 1297 | 1484 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s a54afb | NL | 可用 | 1.939 | 1.962 / 1.630 / 1.939 | 5/5 | 1578 | 1609 | — | 上代复测、Ruk1ng001/clash、zhangkai/passcro |
| 荷兰 1-3MB/s baf84e | NL | 可用 | 1.542 | 1.575 / 1.510 / 1.542 | 5/5 | 1593 | 1390 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 71890a | NL | 可用 | 1.528 | 1.528 / 1.467 / 1.809 | 5/5 | 1485 | 1547 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s e23b21 | NL | 可用 | 1.426 | 1.426 / 1.376 / 1.651 | 5/5 | 1672 | 1672 | — | Ruk1ng001/clash |
| 荷兰 1-3MB/s 771b97 | NL | 可用 | 1.426 | 1.835 / 1.286 / 1.426 | 5/5 | 1688 | 1406 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 24fc3c | NL | 可用 | 1.422 | 1.566 / 1.067 / 1.422 | 5/5 | 1500 | 1639 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 <1MB/s 30ba5a | NL | 可用 | 0.674 | 0.750 / 0.609 / 0.674 | 5/5 | 1641 | 1438 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s f1c97a | NL | 可用 | 1.222 | 1.222 / 0.536 / 1.369 | 5/5 | 1687 | 1672 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 71cff6 | NL | 可用 | 1.754 | 1.803 / 1.754 / 1.741 | 5/5 | 1578 | 2015 | — | 上代复测、zhangkai/passcro |
| 荷兰 1-3MB/s 3930a7 | NL | 可用 | 1.547 | 1.067 / 1.547 / 1.652 | 5/5 | 2421 | 1718 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s f3dd62 | NL | 可用 | 1.502 | 1.502 / 0.400 / 1.652 | 5/5 | 1453 | 1422 | — | Ruk1ng001/clash |
| 荷兰 <1MB/s 9521c2 | NL | 可用 | 0.681 | 0.681 / 0.368 / 1.446 | 5/5 | 1375 | 1469 | — | Ruk1ng001/clash |
| 荷兰 1-3MB/s 0b85c0 | NL | 可用 | 1.306 | 1.585 / 0.066 / 1.306 | 5/5 | 1610 | 1343 | — | recent_pool_retest |
| 罗马尼亚 1-3MB/s 046224 | RO | 可用 | 2.116 | 2.116 / 2.116 / 2.265 | 5/5 | 1468 | 1327 | 视频优先 | zhangkai/passcro |
| 罗马尼亚 1-3MB/s ab27eb | RO | 可用 | 2.072 | 2.359 / 1.970 / 2.072 | 5/5 | 1438 | 1313 | — | 上代复测、Ruk1ng001/clash、zhangkai/passcro |
| 罗马尼亚 1-3MB/s 92a1c8 | RO | 可用 | 2.082 | 2.415 / 2.082 / 1.962 | 5/5 | 1328 | 1422 | — | 上代复测、Ruk1ng001/clash、zhangkai/passcro |
| 罗马尼亚 1-3MB/s 472368 | RO | 可用 | 2.000 | 2.275 / 2.000 / 1.911 | 5/5 | 1391 | 1391 | — | 上代复测、Ruk1ng001/clash、zhangkai/passcro |
| 罗马尼亚 1-3MB/s 693ea8 | RO | 可用 | 1.925 | 2.082 / 1.925 / 1.742 | 5/5 | 1484 | 1297 | — | 上代复测 |
| 罗马尼亚 1-3MB/s 26d5d5 | RO | 可用 | 1.772 | 1.869 / 0.814 / 1.772 | 5/5 | 1343 | 1047 | — | 上代复测、Ruk1ng001/clash、zhangkai/passcro |
| 罗马尼亚 1-3MB/s 7139ea | RO | 可用 | 2.098 | 1.992 / 2.098 / 2.143 | 5/5 | 1360 | 1640 | — | Ruk1ng001/clash、zhangkai/passcro |
| 罗马尼亚 1-3MB/s 5e9331 | RO | 可用 | 2.032 | 2.032 / 2.048 / 1.977 | 5/5 | 1469 | 1734 | — | 上代复测 |
| 罗马尼亚 1-3MB/s 9d7779 | RO | 可用 | 1.962 | 1.962 / 1.882 / 2.073 | 5/5 | 1406 | 1656 | — | 上代复测、zhangkai/passcro |
| 罗马尼亚 1-3MB/s 57048d | RO | 可用 | 1.969 | 2.133 / 1.969 / 1.869 | 5/5 | 1453 | 1625 | — | zhangkai/passcro |
| 罗马尼亚 1-3MB/s 0bc3a4 | RO | 可用 | 2.000 | 2.000 / 2.255 / 1.829 | 5/5 | 1454 | 1531 | — | 上代复测、Ruk1ng001/clash、zhangkai/passcro |
| 罗马尼亚 1-3MB/s 204edc | RO | 可用 | 1.962 | 1.822 / 1.962 / 2.510 | 5/5 | 1500 | 1656 | — | zhangkai/passcro |
| 罗马尼亚 1-3MB/s a1103f | RO | 可用 | 2.090 | 1.778 / 2.090 / 2.169 | 5/5 | 1406 | 1593 | — | Ruk1ng001/clash、zhangkai/passcro |
| 罗马尼亚 1-3MB/s 1174d8 | RO | 可用 | 1.862 | 1.862 / 1.772 / 2.024 | 5/5 | 1532 | 1562 | — | 上代复测、zhangkai/passcro |
| 罗马尼亚 1-3MB/s 2dabf2 | RO | 可用 | 2.064 | 1.646 / 2.349 / 2.064 | 5/5 | 1453 | 1563 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 35f7c2 | RO | 可用 | 2.107 | 2.107 / 2.124 / 1.538 | 5/5 | 1437 | 1516 | — | 上代复测 |
| 罗马尼亚 1-3MB/s df4d88 | RO | 可用 | 1.646 | 1.219 / 1.646 / 2.438 | 5/5 | 1422 | 1563 | — | Ruk1ng001/clash、zhangkai/passcro |
| 罗马尼亚 <1MB/s a070db | RO | 可用 | 0.862 | 0.614 / 0.862 / 1.108 | 5/5 | 1469 | 1561 | — | 上代复测、zhangkai/passcro |
| 罗马尼亚 1-3MB/s 4bb5c6 | RO | 可用 | 1.228 | 0.000 / 1.228 / 2.072 | 5/5 | 1422 | 1515 | — | 上代复测、Ruk1ng001/clash、zhangkai/passcro |
| 泰国 <1MB/s cbf7a1 | TH | 可用 | 0.530 | 0.530 / 1.695 / 0.053 | 5/5 | 1688 | 2844 | — | Ruk1ng001/clash |
| 美国 1-3MB/s 5882b4 | US | 可用 | 2.107 | 2.057 / 2.107 / 2.116 | 5/5 | 1047 | 1030 | 视频优先、美国优选 | 上代复测、zhangkai/passcro |
| 美国 1-3MB/s 55e5dd | US | 可用 | 2.072 | 2.359 / 1.992 / 2.072 | 5/5 | 1047 | 1061 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash、zhangkai/passcro |
| 美国 1-3MB/s 8c441a | US | 可用 | 1.992 | 1.992 / 2.000 / 1.985 | 5/5 | 1062 | 1077 | 美国优选 | 上代复测 |
| 美国 1-3MB/s 724ad1 | US | 可用 | 1.977 | 1.977 / 2.048 / 1.954 | 5/5 | 1047 | 1109 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash、zhangkai/passcro |
| 美国 1-3MB/s 8510c0 | US | 可用 | 2.040 | 2.133 / 2.040 / 1.917 | 5/5 | 1062 | 1063 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash、zhangkai/passcro |
| 美国 1-3MB/s b91c8c | US | 可用 | 2.016 | 2.133 / 2.016 / 1.911 | 5/5 | 1078 | 1125 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash、zhangkai/passcro |
| 美国 1-3MB/s 6d6f02 | US | 可用 | 2.151 | 1.882 / 2.217 / 2.151 | 5/5 | 1000 | 1078 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s ded36b | US | 可用 | 1.889 | 1.889 / 2.090 / 1.748 | 5/5 | 1047 | 1140 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash、zhangkai/passcro |
| 美国 1-3MB/s 6b31c0 | US | 可用 | 1.977 | 1.977 / 2.125 / 1.741 | 5/5 | 1047 | 1077 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash、zhangkai/passcro |
| 美国 1-3MB/s 48fa67 | US | 可用 | 2.170 | 2.170 / 1.706 / 2.307 | 5/5 | 1031 | 1062 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash、zhangkai/passcro |
| 美国 1-3MB/s 73572c | US | 可用 | 1.889 | 1.889 / 1.684 / 2.179 | 5/5 | 1047 | 1077 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash、zhangkai/passcro |
| 美国 1-3MB/s 12a108 | US | 可用 | 1.889 | 1.590 / 2.016 / 1.889 | 5/5 | 1078 | 1077 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash、zhangkai/passcro |
| 美国 1-3MB/s 0d2d7a | US | 可用 | 1.707 | 1.538 / 1.875 / 1.707 | 5/5 | 1078 | 1125 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s e3bc1e | US | 可用 | 2.099 | 2.317 / 2.099 / 1.492 | 5/5 | 1062 | 1063 | 美国优选 | zhangkai/passcro |
| 美国 1-3MB/s 518e03 | US | 可用 | 1.679 | 1.679 / 2.040 / 1.446 | 5/5 | 1047 | 1047 | 美国优选 | 上代复测、zhangkai/passcro |
| 美国 1-3MB/s e4d245 | US | 可用 | 1.784 | 2.125 / 1.438 / 1.784 | 5/5 | 1063 | 1016 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash、zhangkai/passcro |
| 美国 1-3MB/s 7406cb | US | 可用 | 1.620 | 1.395 / 1.620 / 2.024 | 5/5 | 1047 | 1016 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash、zhangkai/passcro |
| 美国 1-3MB/s 92bc2e | US | 可用 | 1.641 | 1.380 / 2.016 / 1.641 | 5/5 | 1062 | 1140 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s fb5e2f | US | 可用 | 1.280 | 1.020 / 1.280 / 1.875 | 5/5 | 1078 | 1077 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash、zhangkai/passcro |
| 美国 <1MB/s e738c4 | US | 可用 | 0.756 | 0.756 / 1.903 / 0.638 | 5/5 | 1062 | 1047 | — | 上代复测、Barabama/merged、Ruk1ng001/clash、zhangkai/passcro |
| 美国 1-3MB/s 43d723 | US | 可用 | 1.939 | 1.939 / 1.889 / 2.217 | 5/5 | 1204 | 1281 | 美国优选 | zhangkai/passcro |
| 美国 1-3MB/s 4bc1d6 | US | 可用 | 1.741 | 1.760 / 1.741 / 1.673 | 5/5 | 1297 | 1265 | 美国优选 | zhangkai/passcro |
| 美国 <1MB/s 5315ec | US | 可用 | 0.895 | 0.895 / 1.030 / 0.762 | 5/5 | 1531 | 1750 | — | Barabama/merged、Ruk1ng001/clash |
| 美国 <1MB/s 522448 | US | 可用 | 0.699 | 0.699 / 0.953 / 0.627 | 5/5 | 1531 | 1500 | — | Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s fcb9f6 | US | 可用 | 1.571 | 1.556 / 1.571 / 1.706 | 5/5 | 1188 | 2297 | — | 上代复测、Ruk1ng001/clash |
| 美国 <1MB/s fdb177 | US | 可用 | 0.811 | 0.916 / 0.707 / 0.811 | 5/5 | 1265 | 2811 | — | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash |
| 美国 1-3MB/s faf754 | US | 可用 | 1.351 | 0.343 / 1.538 / 1.351 | 5/5 | 1078 | 1125 | — | 上代复测、Barabama/merged、Ruk1ng001/clash、zhangkai/passcro |
| 美国 1-3MB/s b59586 | US | 可用 | 1.333 | 0.207 / 1.333 / 1.822 | 5/5 | 1047 | 1093 | — | 上代复测、Barabama/merged、Ruk1ng001/clash、zhangkai/passcro |
| 美国 1-3MB/s e3a32f | US | 可用 | 1.384 | 0.112 / 1.992 / 1.384 | 5/5 | 1047 | 1031 | — | 上代复测、Barabama/merged、Ruk1ng001/clash、zhangkai/passcro |
| 美国 <1MB/s 57cf89 | US | 可用 | 0.597 | 1.330 / 0.000 / 0.597 | 5/5 | 829 | 3031 | — | ermaozi/get_subscribe、Surfboardv2ray/tg、ermaozi/v2ray、node-sub-zixf、farshid78/all、MohammadBahemmat/all、mahdibland/merged、Telegram/soskeynet |

## 淘汰统计

{"google_unreachable": 28, "slow_or_download_unstable": 45, "final_recheck_failed": 2, "runtime_untested": 199, "prescreen_unavailable": 4, "invalid_config": 35, "prescreen_skipped_dead_endpoint": 6044, "prescreen_failed": 12631, "connection_or_region_failed": 40, "exit_in_excluded_region": 5}

下载测试累计读取 3491683280 字节。
URI 保守导出 10 个，无法无损表达 101 个；完整节点以 YAML 为准。
其中 v2rayN 可导入 10 个（亚洲 2 个）；http 类节点 v2rayN 不支持该协议，只保留在 YAML 中。
本轮按出口地区排除 0 个（排除地区：CN）。
