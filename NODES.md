# 当日节点测试结果

检测时间：2026-12-22T07:30:01+08:00（北京时间）。
速度为三轮含失败零值的中位下行；HTTPS 耗时包含连接和读取，不是 Ping。
来源一栏列出抓到该节点的公开订阅仓库；完整链接见 [SOURCES.md](SOURCES.md)。

谷歌一栏记录经对应节点访问 Google 的结果。仅发布连通检查通过的节点。

同一实测出口保留一条。去重前 138 条，合并 13 条，最终 125 条。缺少出口证据时不合并。

四个手动优选组都要求双目标连接 5/5、谷歌检查通过，且三轮下载均达标。网页优先要求 HTTPS 中位耗时、谷歌响应都不超过 1 秒，每轮至少 0.5 MB/s。视频优先要求两项耗时都不超过 1.5 秒，每轮至少 2 MB/s。亚洲优选取港、日、新、韩、台、澳，两项耗时都不超过 1.5 秒，每轮至少 0.5 MB/s。美国优选只看实测美国出口，两项耗时都不超过 1.5 秒，每轮至少 1 MB/s，优先稳定的高速线路。各优选组内同一已知出口只取一条。没有符合条件的节点时隐藏该组。这些结果只反映检测时的网络表现，视频平台和 AI 服务可用性需另行确认。

| 节点 | 实测地区 | 谷歌 | 中位 MB/s | 三轮 MB/s | 连接成功 | HTTPS ms | 谷歌 ms | 优选组 | 来源 |
|---|---|---|---:|---|---:|---:|---:|---|---|
| 香港 10+MB/s a2d62b | HK | 可用 | 11.905 | 6.740 / 15.038 / 11.905 | 5/5 | 109 | 202 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged、ermaozi01/clash、Ruk1ng001/clash |
| 香港 6-10MB/s 9deaae | HK | 可用 | 6.324 | 5.450 / 7.752 / 6.324 | 5/5 | 109 | 187 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged、Barabama/datiya、ripaojiedian/clash、ermaozi/get_subscribe |
| 香港 10+MB/s 26505a | HK | 可用 | 11.922 | 8.256 / 11.922 / 14.625 | 5/5 | 563 | 594 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged、ripaojiedian/clash、ermaozi/get_subscribe、ermaozi01/clash |
| 日本 1-3MB/s f7132d | JP | 可用 | 1.407 | 3.048 / 1.407 / 0.853 | 5/5 | 235 | 468 | 网页优先、亚洲优选 | ermaozi/get_subscribe |
| 日本 1-3MB/s 680ace | JP | 可用 | 1.759 | 1.759 / 2.547 / 1.718 | 5/5 | 1047 | 1015 | 亚洲优选 | recent_pool_retest |
| 新加坡 3-6MB/s df9b4b | SG | 可用 | 5.626 | 2.392 / 5.626 / 6.024 | 5/5 | 1109 | 467 | 视频优先、亚洲优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 1-3MB/s 37d604 | SG | 可用 | 1.138 | 1.407 / 1.010 / 1.138 | 5/5 | 1969 | 1984 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 1-3MB/s d59570 | SG | 可用 | 1.249 | 1.249 / 1.313 / 1.026 | 5/5 | 2391 | 2359 | — | Barabama/merged、Ruk1ng001/clash |
| 新加坡 <1MB/s 53164c | SG | 可用 | 0.992 | 0.952 / 0.992 / 1.180 | 5/5 | 2438 | 2437 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 <1MB/s 0b994a | SG | 可用 | 0.852 | 0.945 / 0.852 / 0.136 | 5/5 | 2375 | 2390 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 台湾 3-6MB/s 788061 | TW | 可用 | 5.952 | 3.436 / 6.324 / 5.952 | 4/5 | 445.5 | 420 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 比利时 1-3MB/s 51fd3e | BE | 可用 | 2.133 | 2.115 / 2.170 / 2.133 | 5/5 | 1235 | 1219 | 视频优先 | ermaozi/get_subscribe、cgp/list.txt、ermaozi/v2ray、node-sub-zixf |
| 巴西 1-3MB/s f28340 | BR | 可用 | 1.303 | 1.330 / 1.303 / 1.135 | 5/5 | 1829 | 1875 | — | Barabama/merged |
| 加拿大 1-3MB/s 16dfaf | CA | 可用 | 2.152 | 2.040 / 2.236 / 2.152 | 5/5 | 781 | 765 | 网页优先、视频优先 | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、node-sub-zixf、farshid78/all、snakem982/source、mahdibland/merged |
| 加拿大 1-3MB/s 4fdbc7 | CA | 可用 | 1.822 | 1.790 / 2.056 / 1.822 | 5/5 | 735 | 765 | 网页优先 | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、node-sub-zixf、farshid78/all、snakem982/source、mahdibland/merged |
| 加拿大 1-3MB/s aa8726 | CA | 可用 | 1.977 | 1.663 / 2.169 / 1.977 | 5/5 | 750 | 765 | 网页优先 | farshid78/all |
| 加拿大 1-3MB/s ab8e4e | CA | 可用 | 1.610 | 1.630 / 1.369 / 1.610 | 5/5 | 1016 | 1077 | — | ermaozi/get_subscribe、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、node-sub-zixf |
| 德国 6-10MB/s f2f6ab | DE | 可用 | 8.000 | 2.142 / 8.000 / 9.313 | 5/5 | 656 | 657 | 网页优先、视频优先 | Barabama/merged.txt、SoulBoy/free-nodes-clash、farshid78/all |
| 德国 1-3MB/s 0d020c | DE | 可用 | 1.925 | 1.925 / 1.829 / 1.969 | 5/5 | 1203 | 1219 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 德国 1-3MB/s a72af6 | DE | 可用 | 1.736 | 1.625 / 1.736 / 1.848 | 5/5 | 1094 | 1140 | — | 上代复测、Surfboardv2ray/tg、peasoft/raw.txt、Barabama/merged.txt、farshid78/all |
| 德国 1-3MB/s 61aee7 | DE | 可用 | 1.533 | 1.533 / 1.673 / 1.290 | 5/5 | 1188 | 1046 | — | 上代复测、Barabama/merged |
| 德国 1-3MB/s fd2356 | DE | 可用 | 1.724 | 1.520 / 1.724 / 1.822 | 5/5 | 1360 | 1140 | — | Barabama/merged、Ruk1ng001/clash |
| 德国 1-3MB/s ac79fd | DE | 可用 | 1.520 | 1.454 / 1.542 / 1.520 | 5/5 | 1484 | 1484 | — | Barabama/merged |
| 德国 1-3MB/s a381a2 | DE | 可用 | 2.081 | 2.116 / 2.072 / 2.081 | 5/5 | 1531 | 1342 | — | 上代复测、anaer/Sub、Barabama/merged、cgp/list.txt、peasoft/raw.txt、Barabama/merged.txt、farshid78/all |
| 德国 1-3MB/s d10ac0 | DE | 可用 | 1.571 | 1.515 / 1.571 / 1.600 | 5/5 | 1547 | 1515 | — | farshid78/all、Telegram/proxy_online_net |
| 德国 <1MB/s e8375e | DE | 可用 | 0.558 | 0.220 / 0.880 / 0.558 | 5/5 | 1406 | 1390 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 西班牙 1-3MB/s 3429e3 | ES | 可用 | 1.706 | 0.509 / 1.862 / 1.706 | 5/5 | 1641 | 1907 | — | Barabama/merged.txt |
| 芬兰 3-6MB/s 627e9a | FI | 可用 | 3.325 | 2.056 / 3.325 / 6.245 | 5/5 | 484 | 530 | 网页优先、视频优先 | farshid78/all |
| 法国 1-3MB/s 03f798 | FR | 可用 | 1.646 | 1.735 / 1.646 / 1.620 | 5/5 | 1172 | 1250 | — | 上代复测、Ruk1ng001/clash |
| 法国 1-3MB/s 67b649 | FR | 可用 | 1.651 | 1.869 / 1.556 / 1.651 | 5/5 | 1203 | 1156 | — | 上代复测、Ruk1ng001/clash |
| 法国 1-3MB/s ea1d6f | FR | 可用 | 1.636 | 1.651 / 1.533 / 1.636 | 5/5 | 1234 | 1204 | — | 上代复测 |
| 法国 1-3MB/s 092651 | FR | 可用 | 1.753 | 1.754 / 1.753 / 1.467 | 5/5 | 1203 | 1250 | — | 上代复测、Ruk1ng001/clash |
| 法国 1-3MB/s cba865 | FR | 可用 | 2.040 | 2.427 / 2.040 / 1.889 | 5/5 | 1406 | 1625 | — | 上代复测、Barabama/merged |
| 法国 1-3MB/s adc915 | FR | 可用 | 1.962 | 1.130 / 1.985 / 1.962 | 5/5 | 1594 | 1625 | — | Barabama/merged、Ruk1ng001/clash |
| 法国 1-3MB/s 3539f1 | FR | 可用 | 1.547 | 1.395 / 1.556 / 1.547 | 5/5 | 1860 | 1858 | — | ermaozi/get_subscribe、Ruk1ng001/clash |
| 法国 <1MB/s a79e8b | FR | 可用 | 0.657 | 0.627 / 0.881 / 0.657 | 5/5 | 1875 | 1859 | — | Barabama/merged、Ruk1ng001/clash |
| 英国 1-3MB/s 641d95 | GB | 可用 | 1.476 | 1.410 / 1.476 / 1.690 | 5/5 | 1500 | 1515 | — | recent_pool_retest |
| 英国 1-3MB/s 38a6c4 | GB | 可用 | 1.296 | 1.600 / 1.051 / 1.296 | 5/5 | 1640 | 1593 | — | Barabama/merged |
| 印尼 1-3MB/s c44ce2 | ID | 可用 | 1.641 | 1.641 / 1.712 / 1.099 | 5/5 | 1454 | 890 | — | Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 以色列 1-3MB/s b92f39 | IL | 可用 | 1.566 | 1.566 / 1.580 / 1.519 | 5/5 | 1734 | 1702 | — | Barabama/merged |
| 墨西哥 1-3MB/s a14ff6 | MX | 可用 | 1.925 | 1.925 / 1.337 / 1.977 | 5/5 | 1515 | 1562 | — | Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 墨西哥 <1MB/s f14895 | MX | 可用 | 0.644 | 0.644 / 0.848 / 0.197 | 5/5 | 2172 | 1750 | — | Barabama/merged、Ruk1ng001/clash |
| 荷兰 6-10MB/s 8c0d18 | NL | 可用 | 8.979 | 2.382 / 8.979 / 9.662 | 5/5 | 547 | 1015 | 视频优先 | cgp/list.txt |
| 荷兰 1-3MB/s 700a02 | NL | 可用 | 1.082 | 1.073 / 1.391 / 1.082 | 5/5 | 657 | 1062 | — | 上代复测、Barabama/merged、Ruk1ng001/clash、Surfboardv2ray/tg、peasoft/raw.txt、Barabama/merged.txt、farshid78/all |
| 荷兰 1-3MB/s 0bc1f2 | NL | 可用 | 1.566 | 1.566 / 1.566 / 1.610 | 5/5 | 1453 | 1469 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s 71890a | NL | 可用 | 1.524 | 1.524 / 1.511 / 1.537 | 5/5 | 1468 | 1405 | — | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s 588d51 | NL | 可用 | 1.538 | 1.463 / 1.552 / 1.538 | 5/5 | 1437 | 1469 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s b20af3 | NL | 可用 | 1.947 | 2.024 / 1.947 / 1.848 | 5/5 | 1453 | 1530 | — | 上代复测 |
| 荷兰 1-3MB/s a54afb | NL | 可用 | 1.438 | 1.073 / 1.646 / 1.438 | 5/5 | 1594 | 1625 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s 0b85c0 | NL | 可用 | 1.219 | 1.330 / 1.219 / 1.067 | 5/5 | 1593 | 1609 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s 927e73 | NL | 可用 | 1.520 | 1.045 / 1.520 / 1.547 | 5/5 | 1453 | 1515 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s 71cff6 | NL | 可用 | 1.636 | 1.636 / 1.679 / 1.026 | 5/5 | 1609 | 1594 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s 771b97 | NL | 可用 | 1.476 | 1.476 / 1.547 / 0.924 | 5/5 | 1407 | 1891 | — | 上代复测、Barabama/merged |
| 荷兰 3-6MB/s 6ea051 | NL | 可用 | 5.387 | 2.188 / 5.387 / 6.245 | 5/5 | 1984 | 3156 | — | 上代复测、ermaozi/v2ray、node-sub-zixf、Barabama/merged.txt |
| 荷兰 1-3MB/s e9b681 | NL | 可用 | 1.502 | 1.724 / 1.502 / 1.414 | 5/5 | 1203 | 3015 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s d468f4 | NL | 可用 | 1.463 | 1.561 / 1.463 / 0.493 | 5/5 | 1469 | 1422 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s 24fc3c | NL | 可用 | 1.249 | 1.249 / 0.359 / 1.341 | 5/5 | 1625 | 1438 | — | 上代复测 |
| 菲律宾 1-3MB/s 18c7be | PH | 可用 | 2.560 | 2.626 / 2.560 / 2.349 | 5/5 | 1438 | 1265 | 视频优先 | Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 菲律宾 1-3MB/s 41892c | PH | 可用 | 2.151 | 2.151 / 2.125 / 2.348 | 5/5 | 1281 | 1312 | 视频优先 | Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 波兰 <1MB/s 81c355 | PL | 可用 | 0.752 | 0.458 / 0.752 / 1.108 | 5/5 | 1203 | 1281 | — | farshid78/all、Telegram/proxy_online_net |
| 波兰 <1MB/s 392be7 | PL | 可用 | 0.898 | 1.376 / 0.898 / 0.173 | 5/5 | 1625 | 1625 | — | 上代复测、Barabama/merged |
| 罗马尼亚 1-3MB/s 1f1225 | RO | 可用 | 2.073 | 1.932 / 2.081 / 2.073 | 5/5 | 1500 | 1327 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 472368 | RO | 可用 | 1.939 | 1.939 / 1.925 / 1.992 | 5/5 | 1438 | 1422 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s bed3e6 | RO | 可用 | 2.133 | 1.876 / 2.349 / 2.133 | 5/5 | 1485 | 1406 | — | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 4bb5c6 | RO | 可用 | 1.822 | 1.585 / 1.822 / 1.970 | 5/5 | 1469 | 1452 | — | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 罗马尼亚 1-3MB/s 35f7c2 | RO | 可用 | 1.662 | 1.662 / 1.542 / 1.910 | 5/5 | 1406 | 1469 | — | Barabama/merged |
| 罗马尼亚 1-3MB/s 1174d8 | RO | 可用 | 1.690 | 1.690 / 1.510 / 2.152 | 5/5 | 1438 | 1500 | — | 上代复测、Barabama/merged |
| 罗马尼亚 1-3MB/s 26d5d5 | RO | 可用 | 1.673 | 2.000 / 1.506 / 1.673 | 5/5 | 1391 | 1437 | — | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s dacb91 | RO | 可用 | 2.286 | 2.286 / 2.057 / 2.306 | 5/5 | 1515 | 1422 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 0bc3a4 | RO | 可用 | 1.969 | 1.947 / 1.969 / 2.073 | 5/5 | 1500 | 1625 | — | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s ab27eb | RO | 可用 | 2.024 | 1.735 / 2.143 / 2.024 | 5/5 | 1500 | 1530 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 2dabf2 | RO | 可用 | 1.947 | 2.116 / 1.947 / 1.071 | 5/5 | 1375 | 1547 | — | Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 0f4fe6 | RO | 可用 | 1.977 | 1.004 / 1.977 / 2.160 | 5/5 | 1641 | 1484 | — | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 5e9331 | RO | 可用 | 1.790 | 1.790 / 2.081 / 0.963 | 5/5 | 1546 | 1577 | — | Barabama/merged |
| 罗马尼亚 <1MB/s 6de6cd | RO | 可用 | 0.966 | 1.580 / 0.966 / 0.875 | 5/5 | 1359 | 1734 | — | Barabama/merged |
| 罗马尼亚 1-3MB/s dc46a9 | RO | 可用 | 1.903 | 1.903 / 0.785 / 2.008 | 5/5 | 1437 | 1750 | — | Barabama/merged |
| 罗马尼亚 1-3MB/s 2bd4fd | RO | 可用 | 1.438 | 1.939 / 1.438 / 0.712 | 5/5 | 1437 | 1515 | — | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 78cf50 | RO | 可用 | 1.293 | 1.293 / 2.090 / 0.708 | 5/5 | 1390 | 1577 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 9d7779 | RO | 可用 | 1.984 | 0.703 / 2.133 / 1.984 | 5/5 | 1609 | 1500 | — | Barabama/merged |
| 罗马尼亚 1-3MB/s 693ea8 | RO | 可用 | 1.283 | 0.683 / 2.064 / 1.283 | 5/5 | 1406 | 1547 | — | 上代复测、Barabama/merged |
| 罗马尼亚 <1MB/s a070db | RO | 可用 | 0.994 | 0.994 / 0.647 / 2.125 | 5/5 | 1438 | 1608 | — | Barabama/merged |
| 罗马尼亚 1-3MB/s 7354ec | RO | 可用 | 2.000 | 0.564 / 2.000 / 2.064 | 5/5 | 1422 | 1562 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 <1MB/s 0ba8a0 | RO | 可用 | 0.819 | 0.386 / 2.024 / 0.819 | 5/5 | 1469 | 1734 | — | Barabama/merged、Ruk1ng001/clash |
| 瑞典 1-3MB/s 315145 | SE | 可用 | 1.918 | 1.977 / 1.918 / 1.896 | 5/5 | 1266 | 1092 | — | 上代复测、anaer/Sub、peasoft/NoMoreWalls、ermaozi/get_subscribe、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ALIILAPRO/v2ray、ermaozi/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、farshid78/all、snakem982/source、MohammadBahemmat/all |
| 泰国 3-6MB/s 60ed4c | TH | 可用 | 4.657 | 4.301 / 4.657 / 5.019 | 5/5 | 703 | 640 | 网页优先、视频优先 | Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 泰国 3-6MB/s 0c181b | TH | 可用 | 3.240 | 3.200 / 3.240 / 3.507 | 5/5 | 765 | 858 | 网页优先、视频优先 | Barabama/merged |
| 泰国 3-6MB/s 6341e3 | TH | 可用 | 3.325 | 3.048 / 3.325 / 3.325 | 5/5 | 765 | 765 | 网页优先、视频优先 | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 泰国 1-3MB/s 3b6c1c | TH | 可用 | 2.709 | 1.533 / 2.709 / 3.303 | 5/5 | 766 | 1405 | — | longyang1233/clash、Ruk1ng001/clash |
| 土耳其 1-3MB/s c6689e | TR | 可用 | 1.547 | 1.641 / 1.547 / 1.488 | 5/5 | 1485 | 1452 | — | 上代复测、Ruk1ng001/clash |
| 美国 3-6MB/s ac0c40 | US | 可用 | 3.435 | 3.391 / 3.435 / 3.507 | 5/5 | 625 | 625 | 网页优先、视频优先、美国优选 | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、node-sub-zixf、farshid78/all、snakem982/source、MohammadBahemmat/all、mahdibland/merged |
| 美国 3-6MB/s a62bdc | US | 可用 | 3.346 | 3.346 / 3.200 / 3.391 | 5/5 | 578 | 609 | 网页优先、视频优先、美国优选 | peasoft/NoMoreWalls、ermaozi/get_subscribe、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、farshid78/all、mahdibland/merged |
| 美国 1-3MB/s 47e373 | US | 可用 | 2.197 | 2.197 / 2.286 / 1.970 | 5/5 | 672 | 733 | 网页优先、美国优选 | farshid78/all |
| 美国 1-3MB/s 8b453c | US | 可用 | 1.089 | 1.089 / 1.310 / 1.008 | 5/5 | 547 | 562 | 网页优先、美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s 5961aa | US | 可用 | 2.652 | 2.753 / 2.639 / 2.652 | 5/5 | 922 | 890 | 网页优先、视频优先、美国优选 | anaer/Sub、peasoft/NoMoreWalls、ermaozi/get_subscribe、cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、farshid78/all、go4sharing/sub |
| 美国 1-3MB/s a268ad | US | 可用 | 2.613 | 2.613 / 2.547 / 2.667 | 5/5 | 922 | 938 | 网页优先、视频优先、美国优选 | ALIILAPRO/v2ray、farshid78/all |
| 美国 1-3MB/s e9f346 | US | 可用 | 2.522 | 2.522 / 2.474 / 2.767 | 5/5 | 922 | 969 | 网页优先、视频优先、美国优选 | anaer/Sub、cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、roosterkid/vless、node-sub-zixf、farshid78/all、MohammadBahemmat/all |
| 美国 1-3MB/s d3e78b | US | 可用 | 1.829 | 2.360 / 1.829 / 1.803 | 5/5 | 921 | 922 | 网页优先、美国优选 | anaer/Sub、ALIILAPRO/v2ray、farshid78/all、go4sharing/sub |
| 美国 1-3MB/s 2d4030 | US | 可用 | 1.264 | 1.264 / 1.730 / 1.016 | 5/5 | 906 | 797 | 网页优先、美国优选 | anaer/Sub、cgp/list.txt、peasoft/raw.txt、node-sub-zixf、snakem982/source |
| 美国 1-3MB/s 48fa67 | US | 可用 | 2.133 | 2.133 / 2.160 / 2.133 | 5/5 | 1031 | 1030 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s b59586 | US | 可用 | 2.124 | 2.170 / 2.124 / 2.124 | 5/5 | 1047 | 1047 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s e738c4 | US | 可用 | 2.133 | 2.133 / 2.160 / 2.107 | 5/5 | 1015 | 1047 | 视频优先、美国优选 | Barabama/merged |
| 美国 1-3MB/s 6b31c0 | US | 可用 | 2.116 | 2.116 / 2.107 / 2.133 | 5/5 | 1047 | 1030 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 55e5dd | US | 可用 | 2.098 | 2.090 / 2.179 / 2.098 | 5/5 | 1015 | 1094 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 6d6f02 | US | 可用 | 2.160 | 2.236 / 2.160 / 2.057 | 5/5 | 1031 | 1047 | 视频优先、美国优选 | Barabama/merged |
| 美国 1-3MB/s 92bc2e | US | 可用 | 2.090 | 2.057 / 2.142 / 2.090 | 5/5 | 1015 | 1030 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s fb5e2f | US | 可用 | 2.286 | 2.032 / 2.296 / 2.286 | 5/5 | 1062 | 1045 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s ded36b | US | 可用 | 2.133 | 2.024 / 2.151 / 2.133 | 5/5 | 1063 | 1062 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 86eda7 | US | 可用 | 2.099 | 2.099 / 2.265 / 2.024 | 5/5 | 1063 | 1062 | 视频优先、美国优选 | Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 9c58d8 | US | 可用 | 2.133 | 2.188 / 2.133 / 2.007 | 5/5 | 1031 | 1047 | 视频优先、美国优选 | Barabama/merged |
| 美国 1-3MB/s b91c8c | US | 可用 | 2.040 | 2.207 / 1.970 / 2.040 | 5/5 | 1031 | 1109 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 518e03 | US | 可用 | 2.160 | 2.160 / 1.962 / 2.217 | 5/5 | 1031 | 1015 | 美国优选 | 上代复测 |
| 美国 1-3MB/s e4d245 | US | 可用 | 2.143 | 2.143 / 1.962 / 2.160 | 5/5 | 1031 | 1063 | 美国优选 | 上代复测、Barabama/merged |
| 美国 1-3MB/s faf754 | US | 可用 | 1.939 | 1.939 / 1.925 / 2.266 | 5/5 | 1047 | 1077 | 美国优选 | 上代复测、Barabama/merged |
| 美国 1-3MB/s 5882b4 | US | 可用 | 2.152 | 2.152 / 2.236 / 1.917 | 5/5 | 1047 | 1015 | 美国优选 | 上代复测 |
| 美国 1-3MB/s 8c441a | US | 可用 | 1.876 | 2.188 / 1.869 / 1.876 | 5/5 | 1047 | 1000 | 美国优选 | 上代复测 |
| 美国 1-3MB/s 73572c | US | 可用 | 2.107 | 1.803 / 2.107 / 2.522 | 5/5 | 1062 | 1047 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 12a108 | US | 可用 | 1.932 | 1.932 / 1.695 / 2.170 | 5/5 | 1062 | 1063 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 7406cb | US | 可用 | 1.822 | 1.822 / 1.605 / 1.918 | 5/5 | 1047 | 1045 | 美国优选 | 上代复测、Barabama/merged |
| 美国 1-3MB/s fcb9f6 | US | 可用 | 1.673 | 1.766 / 1.673 / 1.580 | 5/5 | 1156 | 1109 | 美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s b7b3ba | US | 可用 | 2.599 | 2.307 / 2.599 / 2.994 | 5/5 | 969 | 1297 | 视频优先、美国优选 | 上代复测、ermaozi/get_subscribe、ermaozi/v2ray |
| 美国 1-3MB/s 0a48ea | US | 可用 | 1.730 | 1.610 / 1.730 / 1.759 | 5/5 | 1297 | 1250 | 美国优选 | 上代复测、Barabama/merged、Barabama/cfmem |
| 美国 1-3MB/s 1a9ffd | US | 可用 | 1.673 | 1.600 / 1.706 / 1.673 | 5/5 | 1250 | 1266 | 美国优选 | 上代复测、Barabama/merged、Barabama/cfmem |
| 美国 1-3MB/s 756e4d | US | 可用 | 1.595 | 1.595 / 1.590 / 1.735 | 5/5 | 1250 | 1282 | 美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s 034a9b | US | 可用 | 1.310 | 1.158 / 1.310 / 1.426 | 5/5 | 1688 | 1609 | — | Barabama/merged |
| 美国 1-3MB/s 71b2e9 | US | 可用 | 1.497 | 1.625 / 1.377 / 1.497 | 4/5 | 1406.0 | 1030 | — | ermaozi/get_subscribe、ALIILAPRO/v2ray、ermaozi/v2ray、node-sub-zixf、farshid78/all、MohammadBahemmat/all |

## 淘汰统计

{"google_unreachable": 76, "slow_or_download_unstable": 44, "final_recheck_failed": 1, "runtime_untested": 50, "invalid_config": 44, "prescreen_skipped_dead_endpoint": 9635, "prescreen_failed": 9866, "connection_or_region_failed": 33, "exit_in_excluded_region": 4}

下载测试累计读取 5285360932 字节。
URI 保守导出 25 个，无法无损表达 100 个；完整节点以 YAML 为准。
其中 v2rayN 可导入 25 个（亚洲 4 个）；http 类节点 v2rayN 不支持该协议，只保留在 YAML 中。
本轮按出口地区排除 0 个（排除地区：CN）。
