# 当日节点测试结果

检测时间：2026-12-23T19:40:01+08:00（北京时间）。
速度为三轮含失败零值的中位下行；HTTPS 耗时包含连接和读取，不是 Ping。
来源一栏列出抓到该节点的公开订阅仓库；完整链接见 [SOURCES.md](SOURCES.md)。

谷歌一栏记录经对应节点访问 Google 的结果。仅发布连通检查通过的节点。

同一实测出口保留一条。去重前 107 条，合并 7 条，最终 100 条。缺少出口证据时不合并。

四个手动优选组都要求双目标连接 5/5、谷歌检查通过，且三轮下载均达标。网页优先要求 HTTPS 中位耗时、谷歌响应都不超过 1 秒，每轮至少 0.5 MB/s。视频优先要求两项耗时都不超过 1.5 秒，每轮至少 2 MB/s。亚洲优选取港、日、新、韩、台、澳，两项耗时都不超过 1.5 秒，每轮至少 0.5 MB/s。美国优选只看实测美国出口，两项耗时都不超过 1.5 秒，每轮至少 1 MB/s，优先稳定的高速线路。各优选组内同一已知出口只取一条。没有符合条件的节点时隐藏该组。这些结果只反映检测时的网络表现，视频平台和 AI 服务可用性需另行确认。

| 节点 | 实测地区 | 谷歌 | 中位 MB/s | 三轮 MB/s | 连接成功 | HTTPS ms | 谷歌 ms | 优选组 | 来源 |
|---|---|---|---:|---|---:|---:|---:|---|---|
| 日本 1-3MB/s b1ba5c | JP | 可用 | 2.360 | 2.680 / 2.360 / 2.098 | 5/5 | 1031 | 1030 | 视频优先、亚洲优选 | Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 新加坡 1-3MB/s c65833 | SG | 可用 | 1.202 | 1.202 / 0.936 / 1.258 | 5/5 | 2375 | 2500 | — | Ruk1ng001/clash |
| 新加坡 1-3MB/s 53164c | SG | 可用 | 1.169 | 1.169 / 0.961 / 1.283 | 5/5 | 2657 | 2250 | — | 上代复测 |
| 新加坡 1-3MB/s d59570 | SG | 可用 | 1.158 | 0.959 / 1.216 / 1.158 | 5/5 | 2516 | 2609 | — | 上代复测 |
| 新加坡 1-3MB/s 0b994a | SG | 可用 | 1.118 | 1.118 / 1.316 / 0.886 | 5/5 | 2719 | 2375 | — | 上代复测 |
| 新加坡 1-3MB/s e6f1f4 | SG | 可用 | 1.199 | 1.199 / 1.182 / 1.300 | 5/5 | 2437 | 3015 | — | recent_pool_retest |
| 新加坡 1-3MB/s 37d604 | SG | 可用 | 1.384 | 0.405 / 1.384 / 1.414 | 5/5 | 2219 | 2358 | — | 上代复测 |
| 奥地利 1-3MB/s 809960 | AT | 可用 | 1.418 | 1.323 / 1.524 / 1.418 | 5/5 | 1234 | 1217 | — | ermaozi/get_subscribe、cgp/list.txt、ermaozi/v2ray、node-sub-zixf、farshid78/all、snakem982/source |
| 巴西 1-3MB/s f28340 | BR | 可用 | 1.185 | 1.115 / 1.316 / 1.185 | 5/5 | 1860 | 1875 | — | 上代复测 |
| 加拿大 1-3MB/s 83d5ae | CA | 可用 | 1.977 | 1.748 / 2.048 / 1.977 | 5/5 | 1031 | 1031 | — | ermaozi/get_subscribe、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、snakem982/source |
| 加拿大 1-3MB/s 982d2b | CA | 可用 | 1.249 | 1.286 / 1.222 / 1.249 | 5/5 | 1094 | 1047 | — | ermaozi/get_subscribe、Ruk1ng001/clash、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、Pawdroid/sub、farshid78/all、snakem982/source、MohammadBahemmat/all、Telegram/soskeynet |
| 加拿大 1-3MB/s 0fad11 | CA | 可用 | 2.307 | 2.307 / 0.160 / 2.783 | 5/5 | 1500 | 1375 | — | MohammadBahemmat/all、Telegram/ShareCentrePro |
| 捷克 1-3MB/s 603b48 | CZ | 可用 | 2.724 | 1.277 / 3.221 / 2.724 | 5/5 | 641 | 1219 | — | ermaozi/get_subscribe、Ruk1ng001/clash、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、farshid78/all、MohammadBahemmat/all、Telegram/soskeynet |
| 德国 1-3MB/s ffb16e | DE | 可用 | 2.296 | 2.296 / 0.827 / 2.560 | 5/5 | 828 | 750 | 网页优先 | Telegram/proxy_online_net |
| 德国 1-3MB/s 61aee7 | DE | 可用 | 1.829 | 1.862 / 1.730 / 1.829 | 5/5 | 1203 | 1313 | — | 上代复测 |
| 德国 1-3MB/s ac79fd | DE | 可用 | 1.528 | 1.595 / 1.528 / 1.463 | 5/5 | 1422 | 1484 | — | 上代复测 |
| 德国 1-3MB/s fd2356 | DE | 可用 | 1.961 | 1.961 / 1.290 / 1.970 | 5/5 | 1390 | 1359 | — | 上代复测 |
| 德国 <1MB/s e8375e | DE | 可用 | 0.748 | 0.567 / 1.047 / 0.748 | 5/5 | 1390 | 1359 | — | 上代复测、Ruk1ng001/clash |
| 德国 1-3MB/s b73867 | DE | 可用 | 2.426 | 3.413 / 0.955 / 2.426 | 5/5 | 953 | 1592 | — | Telegram/proxy_online_net |
| 法国 1-3MB/s 391242 | FR | 可用 | 1.947 | 1.947 / 1.889 / 2.306 | 5/5 | 1219 | 1547 | — | Ruk1ng001/clash |
| 法国 1-3MB/s adc915 | FR | 可用 | 1.855 | 1.855 / 1.748 / 1.925 | 5/5 | 1578 | 1593 | — | 上代复测 |
| 法国 1-3MB/s cba865 | FR | 可用 | 1.772 | 1.889 / 1.695 / 1.772 | 5/5 | 1547 | 1452 | — | 上代复测 |
| 法国 1-3MB/s 3539f1 | FR | 可用 | 1.556 | 1.463 / 1.575 / 1.556 | 5/5 | 1735 | 1702 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash |
| 法国 1-3MB/s 092651 | FR | 可用 | 1.388 | 1.625 / 1.388 / 1.032 | 5/5 | 1875 | 2233 | — | 上代复测、Ruk1ng001/clash |
| 英国 1-3MB/s 641d95 | GB | 可用 | 1.625 | 1.625 / 1.533 / 1.651 | 5/5 | 1500 | 1484 | — | 上代复测 |
| 英国 1-3MB/s edef04 | GB | 可用 | 1.347 | 1.347 / 1.099 / 1.575 | 5/5 | 1437 | 1282 | — | Barabama/merged.txt |
| 英国 1-3MB/s 38a6c4 | GB | 可用 | 1.010 | 1.010 / 1.542 / 0.250 | 5/5 | 1453 | 1594 | — | 上代复测 |
| 以色列 1-3MB/s b92f39 | IL | 可用 | 1.542 | 0.821 / 1.542 / 1.575 | 5/5 | 1734 | 1734 | — | 上代复测、Ruk1ng001/clash |
| 立陶宛 1-3MB/s faa847 | LT | 可用 | 1.571 | 1.430 / 1.590 / 1.571 | 5/5 | 1531 | 1547 | — | Barabama/merged、Barabama/merged.txt |
| 墨西哥 1-3MB/s dd744e | MX | 可用 | 1.347 | 1.347 / 2.534 / 0.000 | 5/5 | 1000 | 1015 | — | peasoft/NoMoreWalls、ermaozi/get_subscribe、Ruk1ng001/clash、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ALIILAPRO/v2ray、ermaozi/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、farshid78/all、snakem982/source、MohammadBahemmat/all |
| 荷兰 1-3MB/s e9b681 | NL | 可用 | 1.600 | 1.600 / 1.488 / 2.133 | 5/5 | 1219 | 1031 | — | 上代复测 |
| 荷兰 1-3MB/s 71cff6 | NL | 可用 | 1.939 | 2.143 / 1.636 / 1.939 | 5/5 | 1360 | 1187 | — | 上代复测 |
| 荷兰 1-3MB/s 927e73 | NL | 可用 | 1.784 | 1.467 / 1.910 / 1.784 | 5/5 | 1422 | 1312 | — | 上代复测 |
| 荷兰 1-3MB/s 771b97 | NL | 可用 | 1.542 | 1.542 / 1.556 / 1.372 | 5/5 | 1438 | 1437 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 588d51 | NL | 可用 | 1.651 | 1.778 / 1.651 / 1.073 | 5/5 | 1453 | 1280 | — | 上代复测 |
| 荷兰 1-3MB/s 71890a | NL | 可用 | 1.264 | 0.844 / 1.264 / 1.369 | 5/5 | 1297 | 1484 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s bbcb8f | NL | 可用 | 1.476 | 1.551 / 0.770 / 1.476 | 5/5 | 1265 | 1422 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s 0b85c0 | NL | 可用 | 1.575 | 1.610 / 1.258 / 1.575 | 5/5 | 1609 | 1390 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s a54afb | NL | 可用 | 1.842 | 1.130 / 1.842 / 2.008 | 5/5 | 1437 | 1563 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 3930a7 | NL | 可用 | 1.344 | 0.620 / 1.344 / 1.493 | 5/5 | 1625 | 1469 | — | Ruk1ng001/clash |
| 荷兰 1-3MB/s b20af3 | NL | 可用 | 1.571 | 1.571 / 1.264 / 1.668 | 5/5 | 1640 | 1827 | — | 上代复测、Barabama/merged、Barabama/merged.txt |
| 荷兰 1-3MB/s 24fc3c | NL | 可用 | 1.663 | 1.829 / 1.615 / 1.663 | 5/5 | 1625 | 2358 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s d468f4 | NL | 可用 | 1.196 | 1.196 / 0.347 / 1.533 | 5/5 | 1453 | 1250 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s baf84e | NL | 可用 | 1.430 | 1.430 / 1.718 / 0.228 | 5/5 | 1359 | 1344 | — | Ruk1ng001/clash |
| 荷兰 1-3MB/s 30ba5a | NL | 可用 | 1.463 | 1.463 / 1.484 / 0.481 | 5/5 | 1610 | 1342 | — | Ruk1ng001/clash |
| 荷兰 <1MB/s f1c97a | NL | 可用 | 0.821 | 0.821 / 1.369 / 0.247 | 5/5 | 1609 | 1609 | — | Ruk1ng001/clash |
| 波兰 1-3MB/s afe7b4 | PL | 可用 | 1.690 | 2.116 / 1.690 / 1.571 | 5/5 | 1016 | 1000 | — | Surfboardv2ray/tg、peasoft/raw.txt、farshid78/all |
| 波兰 <1MB/s 6b4cff | PL | 可用 | 0.780 | 0.306 / 0.780 / 1.094 | 5/5 | 1485 | 1125 | — | cgp/list.txt、snakem982/source、Telegram/vpnine1 |
| 波兰 <1MB/s 392be7 | PL | 可用 | 0.802 | 0.279 / 0.802 / 1.026 | 5/5 | 1609 | 1672 | — | 上代复测 |
| 罗马尼亚 1-3MB/s a070db | RO | 可用 | 2.116 | 2.462 / 2.116 / 2.000 | 5/5 | 1438 | 1344 | 视频优先 | 上代复测 |
| 罗马尼亚 1-3MB/s 0f4fe6 | RO | 可用 | 2.040 | 1.925 / 2.265 / 2.040 | 5/5 | 1500 | 1390 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 7354ec | RO | 可用 | 1.882 | 1.882 / 1.842 / 1.970 | 5/5 | 1390 | 1422 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 罗马尼亚 1-3MB/s 78cf50 | RO | 可用 | 1.000 | 1.663 / 0.908 / 1.000 | 5/5 | 1437 | 1500 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 4bb5c6 | RO | 可用 | 1.080 | 1.784 / 1.080 / 0.823 | 5/5 | 1359 | 1405 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 罗马尼亚 <1MB/s 1f1225 | RO | 可用 | 0.983 | 2.016 / 0.983 / 0.800 | 5/5 | 1469 | 1281 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 罗马尼亚 1-3MB/s 1174d8 | RO | 可用 | 1.034 | 1.034 / 1.407 / 0.790 | 5/5 | 1407 | 1187 | — | 上代复测 |
| 罗马尼亚 <1MB/s 35f7c2 | RO | 可用 | 0.763 | 0.763 / 1.300 / 0.754 | 5/5 | 1343 | 1500 | — | 上代复测 |
| 罗马尼亚 <1MB/s 0bc3a4 | RO | 可用 | 0.688 | 0.809 / 0.688 / 0.543 | 5/5 | 1484 | 1344 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 <1MB/s ab27eb | RO | 可用 | 0.600 | 0.521 / 0.706 / 0.600 | 5/5 | 1344 | 1327 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 2bd4fd | RO | 可用 | 2.081 | 2.462 / 2.056 / 2.081 | 5/5 | 1328 | 1547 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 2dabf2 | RO | 可用 | 2.081 | 1.962 / 2.081 / 2.450 | 5/5 | 1578 | 1092 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 26d5d5 | RO | 可用 | 2.040 | 2.116 / 2.040 / 1.925 | 5/5 | 1234 | 1562 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 472368 | RO | 可用 | 1.992 | 1.992 / 1.925 / 2.328 | 5/5 | 1531 | 1515 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 6de6cd | RO | 可用 | 1.784 | 1.954 / 1.772 / 1.784 | 5/5 | 1375 | 1531 | — | 上代复测 |
| 罗马尼亚 1-3MB/s 5e9331 | RO | 可用 | 1.022 | 1.022 / 0.700 / 1.164 | 5/5 | 1313 | 1562 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 罗马尼亚 <1MB/s 693ea8 | RO | 可用 | 0.717 | 0.717 / 0.927 / 0.670 | 5/5 | 1297 | 1765 | — | 上代复测 |
| 罗马尼亚 1-3MB/s dc46a9 | RO | 可用 | 1.636 | 1.636 / 2.115 / 1.067 | 5/5 | 2953 | 1484 | — | 上代复测 |
| 罗马尼亚 1-3MB/s 0ba8a0 | RO | 可用 | 1.533 | 1.533 / 0.462 / 1.882 | 5/5 | 1468 | 1217 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 <1MB/s bed3e6 | RO | 可用 | 0.620 | 0.768 / 0.382 / 0.620 | 5/5 | 1406 | 1484 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 泰国 1-3MB/s 8abbfb | TH | 可用 | 1.043 | 0.000 / 1.043 / 1.255 | 5/5 | 1906 | 1719 | — | longyang1233/clash |
| 美国 1-3MB/s ca60a1 | US | 可用 | 2.695 | 2.450 / 2.767 / 2.695 | 5/5 | 704 | 719 | 网页优先、视频优先、美国优选 | Barabama/merged、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s 1f695b | US | 可用 | 1.759 | 1.766 / 1.625 / 1.759 | 5/5 | 984 | 954 | 网页优先、美国优选 | peasoft/NoMoreWalls、Barabama/merged、ts-sf/fly、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ALIILAPRO/v2ray、peasoft/raw.txt、ts-sf/v2、roosterkid/vless、node-sub-zixf、Barabama/merged.txt、farshid78/all、MohammadBahemmat/all、Telegram/vpnine1、Telegram/soskeynet |
| 美国 1-3MB/s e3a32f | US | 可用 | 2.216 | 2.198 / 2.216 / 2.370 | 5/5 | 1015 | 1016 | 视频优先、美国优选 | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 美国 1-3MB/s 6d6f02 | US | 可用 | 2.179 | 2.217 / 2.179 / 2.107 | 5/5 | 1046 | 1047 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 12a108 | US | 可用 | 2.143 | 2.107 / 2.143 / 2.207 | 5/5 | 1016 | 1062 | 视频优先、美国优选 | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 美国 1-3MB/s 86eda7 | US | 可用 | 2.116 | 2.116 / 2.169 / 2.073 | 5/5 | 1031 | 1030 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s faf754 | US | 可用 | 2.107 | 2.198 / 2.107 / 2.073 | 5/5 | 1016 | 1031 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s b59586 | US | 可用 | 2.081 | 2.048 / 2.081 / 2.081 | 5/5 | 1047 | 984 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 8c441a | US | 可用 | 2.133 | 2.040 / 2.133 / 2.522 | 5/5 | 1047 | 1047 | 视频优先、美国优选 | 上代复测 |
| 美国 1-3MB/s 5882b4 | US | 可用 | 2.082 | 2.090 / 2.040 / 2.082 | 5/5 | 1047 | 1061 | 视频优先、美国优选 | 上代复测 |
| 美国 1-3MB/s 48fa67 | US | 可用 | 2.160 | 2.160 / 2.236 / 2.016 | 5/5 | 1047 | 1000 | 视频优先、美国优选 | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 美国 1-3MB/s 6b31c0 | US | 可用 | 2.008 | 2.007 / 2.008 / 2.133 | 5/5 | 1032 | 1062 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s fb5e2f | US | 可用 | 2.032 | 2.207 / 2.032 / 2.000 | 5/5 | 1016 | 1062 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 0d2d7a | US | 可用 | 1.992 | 1.992 / 2.090 / 1.985 | 5/5 | 1047 | 1062 | 美国优选 | Ruk1ng001/clash |
| 美国 1-3MB/s ded36b | US | 可用 | 2.081 | 2.207 / 1.969 / 2.081 | 5/5 | 1016 | 1000 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s e738c4 | US | 可用 | 2.073 | 1.947 / 2.316 / 2.073 | 5/5 | 1016 | 1062 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s b91c8c | US | 可用 | 2.107 | 2.107 / 2.151 / 1.925 | 5/5 | 1063 | 1000 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 73572c | US | 可用 | 1.992 | 1.925 / 1.992 / 2.296 | 5/5 | 1047 | 1030 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 92bc2e | US | 可用 | 2.133 | 2.143 / 2.133 / 1.910 | 5/5 | 1016 | 1015 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s e4d245 | US | 可用 | 2.031 | 2.133 / 1.809 / 2.031 | 5/5 | 1047 | 1047 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 518e03 | US | 可用 | 2.151 | 1.668 / 2.151 / 2.160 | 5/5 | 1047 | 1015 | 美国优选 | 上代复测 |
| 美国 1-3MB/s 55e5dd | US | 可用 | 1.925 | 1.668 / 2.031 / 1.925 | 5/5 | 1016 | 1031 | 美国优选 | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 美国 1-3MB/s 7406cb | US | 可用 | 2.040 | 2.040 / 1.631 / 2.207 | 5/5 | 1047 | 1046 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 8510c0 | US | 可用 | 1.862 | 1.585 / 1.862 / 2.008 | 5/5 | 1047 | 1032 | 美国优选 | Ruk1ng001/clash |
| 美国 1-3MB/s fcb9f6 | US | 可用 | 1.684 | 1.772 / 1.373 / 1.684 | 5/5 | 1141 | 1172 | 美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 <1MB/s 756e4d | US | 可用 | 0.805 | 0.557 / 0.805 / 0.861 | 5/5 | 1266 | 1515 | — | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s 0a48ea | US | 可用 | 1.219 | 1.106 / 1.219 / 1.414 | 5/5 | 1250 | 1765 | — | 上代复测、Barabama/merged、Barabama/cfmem、Ruk1ng001/clash |
| 美国 1-3MB/s 1a9ffd | US | 可用 | 1.286 | 1.286 / 1.205 / 1.484 | 5/5 | 1265 | 2297 | — | 上代复测、Barabama/merged、Barabama/cfmem、Ruk1ng001/clash |
| 美国 1-3MB/s 034a9b | US | 可用 | 1.043 | 1.043 / 1.240 / 0.831 | 5/5 | 1610 | 2282 | — | 上代复测 |
| 美国 1-3MB/s daa6ad | US | 可用 | 1.388 | 0.216 / 1.388 / 2.040 | 5/5 | 1156 | 1140 | — | Ruk1ng001/clash |

## 淘汰统计

{"slow_or_download_unstable": 52, "google_unreachable": 48, "final_recheck_failed": 2, "runtime_untested": 52, "invalid_config": 39, "prescreen_skipped_dead_endpoint": 7038, "prescreen_failed": 12933, "connection_or_region_failed": 44, "exit_in_excluded_region": 3}

下载测试累计读取 3923208074 字节。
URI 保守导出 8 个，无法无损表达 92 个；完整节点以 YAML 为准。
其中 v2rayN 可导入 8 个（亚洲 1 个）；http 类节点 v2rayN 不支持该协议，只保留在 YAML 中。
本轮按出口地区排除 0 个（排除地区：CN）。
