# 当日节点测试结果

检测时间：2026-12-16T07:30:02+08:00（北京时间）。
速度为三轮含失败零值的中位下行；HTTPS 耗时包含连接和读取，不是 Ping。
来源一栏列出抓到该节点的公开订阅仓库；完整链接见 [SOURCES.md](SOURCES.md)。

谷歌一栏是直连 google.com/generate_204 的实测结果，与下载速度无关。

同一实测出口保留一条。去重前 213 条，合并 41 条，最终 172 条。缺少出口证据时不合并。

四个手动优选组都要求双目标连接 5/5、谷歌检查通过，且三轮下载均达标。网页优先要求 HTTPS 中位耗时、谷歌响应都不超过 1 秒，每轮至少 0.5 MB/s。视频优先要求两项耗时都不超过 1.5 秒，每轮至少 2 MB/s。亚洲优选取港、日、新、韩、台、澳，两项耗时都不超过 1.5 秒，每轮至少 0.5 MB/s。美国优选只看实测美国出口，两项耗时都不超过 1.5 秒，每轮至少 1 MB/s，优先稳定的高速线路。各优选组内同一已知出口只取一条。没有符合条件的节点时隐藏该组。这些结果只反映检测时的网络表现，视频平台和 AI 服务可用性需另行确认。

| 节点 | 实测地区 | 谷歌 | 中位 MB/s | 三轮 MB/s | 连接成功 | HTTPS ms | 谷歌 ms | 优选组 | 来源 |
|---|---|---|---:|---|---:|---:|---:|---|---|
| 香港 3-6MB/s 9deaae | HK | 可用 | 3.459 | 3.459 / 2.877 / 3.460 | 5/5 | 125 | 217 | 网页优先、视频优先、亚洲优选 | 上代复测、ripaojiedian/clash、ermaozi/get_subscribe |
| 香港 1-3MB/s 26505a | HK | 可用 | 1.210 | 1.210 / 1.351 / 1.205 | 5/5 | 156 | 375 | 网页优先、亚洲优选 | Barabama/merged、Barabama/cfmem、Barabama/datiya、ermaozi/get_subscribe、ermaozi01/clash |
| 日本 3-6MB/s 3e153f | JP | 可用 | 5.118 | 5.118 / 6.568 / 4.452 | 5/5 | 234 | 157 | 网页优先、视频优先、亚洲优选 | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、farshid78/all |
| 日本 6-10MB/s 127449 | JP | 可用 | 8.122 | 8.538 / 6.920 / 8.122 | 5/5 | 360 | 280 | 网页优先、视频优先、亚洲优选 | Barabama/merged |
| 日本 1-3MB/s c04f93 | JP | 可用 | 1.240 | 1.240 / 2.667 / 1.158 | 5/5 | 391 | 453 | 网页优先、亚洲优选 | Ruk1ng001/clash |
| 日本 1-3MB/s 03093d | JP | 可用 | 1.018 | 1.043 / 1.018 / 0.936 | 5/5 | 219 | 469 | 网页优先、亚洲优选 | ermaozi/get_subscribe |
| 日本 1-3MB/s c3bc4c | JP | 可用 | 1.018 | 0.743 / 1.018 / 1.369 | 5/5 | 235 | 469 | 网页优先、亚洲优选 | ermaozi/get_subscribe |
| 日本 1-3MB/s 2da025 | JP | 可用 | 1.896 | 1.718 / 2.462 / 1.896 | 5/5 | 1297 | 1140 | 亚洲优选 | 上代复测、Ruk1ng001/clash |
| 日本 1-3MB/s e8afea | JP | 不通 | 1.985 | 2.276 / 1.333 / 1.985 | 5/5 | 1203 | — | — | 上代复测 |
| 日本 1-3MB/s 680ace | JP | 不通 | 2.296 | 1.896 / 2.338 / 2.296 | 5/5 | 1375 | — | — | 上代复测 |
| 日本 1-3MB/s 22ea64 | JP | 不通 | 1.809 | 1.809 / 1.696 / 2.197 | 5/5 | 1344 | — | — | 上代复测、Ruk1ng001/clash |
| 日本 1-3MB/s 2e9ac4 | JP | 不通 | 2.188 | 1.502 / 2.188 / 2.392 | 5/5 | 1297 | — | — | 上代复测、Ruk1ng001/clash |
| 日本 1-3MB/s 5df748 | JP | 不通 | 2.143 | 2.370 / 1.410 / 2.143 | 5/5 | 1265 | — | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 韩国 <1MB/s 8988e0 | KR | 不通 | 0.649 | 0.649 / 1.096 / 0.511 | 5/5 | 500 | — | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 韩国 <1MB/s 403b48 | KR | 不通 | 0.562 | 0.220 / 0.562 / 0.862 | 5/5 | 593 | — | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 6-10MB/s 1fa1ee | SG | 可用 | 7.018 | 7.421 / 7.018 / 7.011 | 5/5 | 281 | 312 | 网页优先、视频优先、亚洲优选 | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、farshid78/all |
| 新加坡 6-10MB/s ec0ab2 | SG | 可用 | 6.740 | 6.740 / 6.920 / 6.734 | 5/5 | 297 | 671 | 网页优先、视频优先、亚洲优选 | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、farshid78/all |
| 新加坡 1-3MB/s df9b4b | SG | 可用 | 2.994 | 3.030 / 2.626 / 2.994 | 5/5 | 1140 | 905 | 视频优先、亚洲优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 1-3MB/s d305c1 | SG | 可用 | 1.947 | 1.947 / 1.796 / 2.090 | 5/5 | 1344 | 1375 | 亚洲优选 | Barabama/merged、Ruk1ng001/clash |
| 新加坡 1-3MB/s 76317e | SG | 可用 | 1.166 | 1.164 / 1.166 / 1.205 | 5/5 | 2359 | 2391 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 1-3MB/s e6f1f4 | SG | 可用 | 1.267 | 1.267 / 0.000 / 1.270 | 4/5 | 2304.5 | 2500 | — | 上代复测、Ruk1ng001/clash |
| 新加坡 1-3MB/s e6fd57 | SG | 可用 | 1.296 | 1.296 / 1.316 / 0.000 | 5/5 | 2391 | 2766 | — | 上代复测 |
| 台湾 10+MB/s 9e668f | TW | 可用 | 11.628 | 8.386 / 11.922 / 11.628 | 5/5 | 156 | 391 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged、Barabama/datiya、ripaojiedian/clash、ermaozi/get_subscribe、Ruk1ng001/clash |
| 台湾 10+MB/s 71ea94 | TW | 可用 | 12.800 | 6.826 / 12.800 / 12.800 | 5/5 | 156 | 327 | 网页优先、视频优先、亚洲优选 | Barabama/merged、Barabama/cfmem、Barabama/datiya、ripaojiedian/clash、ermaozi/get_subscribe、ermaozi01/clash、Ruk1ng001/clash |
| 台湾 6-10MB/s 79cc83 | TW | 可用 | 6.245 | 5.333 / 6.245 / 6.319 | 5/5 | 422 | 437 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 台湾 3-6MB/s 909a8d | TW | 可用 | 5.563 | 4.096 / 5.563 / 5.818 | 5/5 | 422 | 437 | 网页优先、视频优先、亚洲优选 | Barabama/merged、Ruk1ng001/clash |
| 台湾 10+MB/s 3db1ae | TW | 可用 | 11.380 | 5.225 / 11.380 / 11.905 | 5/5 | 344 | 687 | 网页优先、视频优先、亚洲优选 | 上代复测 |
| 澳大利亚 1-3MB/s be864e | AU | 可用 | 1.566 | 1.566 / 1.528 / 1.829 | 5/5 | 782 | 953 | 网页优先 | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、farshid78/all |
| 比利时 1-3MB/s 4030f6 | BE | 可用 | 2.056 | 2.064 / 2.048 / 2.056 | 5/5 | 1203 | 1218 | 视频优先 | ALIILAPRO/v2ray、farshid78/all |
| 加拿大 1-3MB/s 218d71 | CA | 可用 | 1.954 | 1.977 / 1.954 / 1.816 | 5/5 | 985 | 983 | 网页优先 | ALIILAPRO/v2ray、farshid78/all |
| 加拿大 1-3MB/s 82cebb | CA | 可用 | 1.748 | 1.668 / 1.961 / 1.748 | 5/5 | 1000 | 1000 | 网页优先 | free18/v2ray、Surfboardv2ray/tg、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 加拿大 1-3MB/s fe58a0 | CA | 可用 | 2.056 | 2.197 / 2.056 / 2.048 | 5/5 | 984 | 1110 | 视频优先 | ALIILAPRO/v2ray、farshid78/all |
| 加拿大 1-3MB/s e22415 | CA | 可用 | 2.007 | 2.007 / 1.977 / 2.057 | 5/5 | 1031 | 1062 | — | ALIILAPRO/v2ray、farshid78/all |
| 加拿大 1-3MB/s cd4d7c | CA | 可用 | 2.000 | 2.000 / 2.007 / 1.955 | 5/5 | 1000 | 1047 | — | ALIILAPRO/v2ray、farshid78/all |
| 加拿大 1-3MB/s 6a7cef | CA | 可用 | 1.903 | 1.803 / 1.984 / 1.903 | 5/5 | 1015 | 1046 | — | ALIILAPRO/v2ray、farshid78/all |
| 加拿大 1-3MB/s d8e503 | CA | 可用 | 1.946 | 1.724 / 2.125 / 1.946 | 5/5 | 1016 | 1047 | — | ALIILAPRO/v2ray、farshid78/all |
| 加拿大 1-3MB/s 6370db | CA | 可用 | 2.032 | 1.712 / 2.032 / 2.081 | 5/5 | 984 | 1030 | — | ALIILAPRO/v2ray、farshid78/all |
| 加拿大 1-3MB/s aedcae | CA | 可用 | 1.882 | 1.673 / 1.882 / 2.188 | 5/5 | 1000 | 1094 | — | ALIILAPRO/v2ray、farshid78/all |
| 加拿大 1-3MB/s 9a08f6 | CA | 可用 | 1.620 | 1.605 / 1.625 / 1.620 | 5/5 | 1031 | 1077 | — | ALIILAPRO/v2ray、farshid78/all |
| 加拿大 1-3MB/s 3f177b | CA | 可用 | 1.735 | 1.735 / 1.511 / 1.910 | 5/5 | 1031 | 1062 | — | ALIILAPRO/v2ray、farshid78/all |
| 加拿大 1-3MB/s c1e98b | CA | 可用 | 1.748 | 2.057 / 1.748 / 1.410 | 5/5 | 1016 | 1030 | — | ALIILAPRO/v2ray、farshid78/all |
| 加拿大 1-3MB/s 5af8d5 | CA | 可用 | 1.690 | 1.347 / 1.712 / 1.690 | 5/5 | 1031 | 1062 | — | ALIILAPRO/v2ray、farshid78/all |
| 加拿大 1-3MB/s c81f59 | CA | 可用 | 1.684 | 1.718 / 1.340 / 1.684 | 5/5 | 1016 | 1093 | — | ALIILAPRO/v2ray、farshid78/all |
| 德国 1-3MB/s 65e59a | DE | 可用 | 1.651 | 1.651 / 2.438 / 0.914 | 5/5 | 454 | 608 | 网页优先 | cgp/list.txt、Surfboardv2ray/tg、peasoft/raw.txt、farshid78/all |
| 德国 1-3MB/s ccf64f | DE | 可用 | 2.316 | 2.392 / 2.082 / 2.316 | 5/5 | 1157 | 1203 | 视频优先 | ALIILAPRO/v2ray、farshid78/all |
| 德国 1-3MB/s 22f97d | DE | 可用 | 2.116 | 2.116 / 2.081 / 2.416 | 5/5 | 1000 | 1235 | 视频优先 | Surfboardv2ray/tg、ALIILAPRO/v2ray、farshid78/all |
| 德国 1-3MB/s cb4ac6 | DE | 可用 | 2.370 | 2.370 / 2.040 / 2.381 | 5/5 | 1156 | 1187 | 视频优先 | Surfboardv2ray/tg、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 德国 1-3MB/s e04b0e | DE | 可用 | 1.925 | 1.925 / 1.925 / 1.903 | 5/5 | 1015 | 1046 | — | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、farshid78/all |
| 德国 1-3MB/s 61aee7 | DE | 可用 | 1.848 | 2.160 / 1.796 / 1.848 | 5/5 | 1156 | 1296 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 德国 1-3MB/s 0b20fc | DE | 可用 | 1.684 | 1.896 / 1.684 / 1.552 | 5/5 | 1422 | 1327 | — | 上代复测 |
| 德国 1-3MB/s ec5131 | DE | 未测 | 1.580 | 1.580 / 1.552 / 1.842 | 5/5 | 1454 | — | — | 上代复测、Barabama/merged |
| 德国 1-3MB/s 16c02b | DE | 未测 | 1.476 | 1.476 / 1.778 / 1.463 | 5/5 | 1438 | — | — | 上代复测、Barabama/merged |
| 德国 1-3MB/s 70464a | DE | 未测 | 1.724 | 1.748 / 1.724 / 1.454 | 5/5 | 1453 | — | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、zhangkai/passcro |
| 爱沙尼亚 <1MB/s 72b04f | EE | 可用 | 0.627 | 0.000 / 0.686 / 0.627 | 5/5 | 1047 | 1453 | — | ermaozi/get_subscribe、Ruk1ng001/clash、ermaozi/v2ray、Barabama/merged.txt |
| 法国 1-3MB/s 9b426e | FR | 可用 | 2.098 | 2.317 / 2.098 / 1.646 | 5/5 | 1250 | 1094 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 法国 1-3MB/s 092651 | FR | 可用 | 1.712 | 1.772 / 1.636 / 1.712 | 5/5 | 1219 | 1172 | — | 上代复测、Ruk1ng001/clash |
| 法国 1-3MB/s 03f798 | FR | 可用 | 1.754 | 1.754 / 1.566 / 1.903 | 5/5 | 1172 | 1203 | — | 上代复测、Ruk1ng001/clash |
| 法国 1-3MB/s 67b649 | FR | 可用 | 1.730 | 1.730 / 1.463 / 1.829 | 5/5 | 1047 | 1234 | — | 上代复测 |
| 法国 1-3MB/s cba865 | FR | 可用 | 2.116 | 2.116 / 1.620 / 2.188 | 5/5 | 1422 | 1219 | — | Barabama/merged |
| 法国 1-3MB/s ea1d6f | FR | 可用 | 1.636 | 1.759 / 1.636 / 1.615 | 5/5 | 1141 | 1266 | — | 上代复测、Ruk1ng001/clash |
| 法国 <1MB/s ffa7a8 | FR | 可用 | 0.992 | 1.243 / 0.992 / 0.987 | 5/5 | 1297 | 1406 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 英国 1-3MB/s 641d95 | GB | 可用 | 1.561 | 1.561 / 1.484 / 1.741 | 5/5 | 1422 | 1500 | — | 上代复测 |
| 印尼 3-6MB/s 95652e | ID | 可用 | 3.605 | 4.063 / 3.605 / 1.977 | 5/5 | 1406 | 1467 | — | 上代复测、Ruk1ng001/clash |
| 印尼 1-3MB/s d9899a | ID | 可用 | 1.673 | 1.668 / 1.977 / 1.673 | 5/5 | 750 | 2546 | — | 上代复测、Ruk1ng001/clash |
| 印尼 3-6MB/s 3dd98b | ID | 不通 | 3.711 | 3.261 / 3.737 / 3.711 | 5/5 | 719 | — | — | 上代复测、Ruk1ng001/clash |
| 荷兰 3-6MB/s 6742db | NL | 可用 | 4.032 | 1.759 / 4.032 / 7.414 | 5/5 | 500 | 500 | 网页优先 | Ruk1ng001/clash、Surfboardv2ray/tg、Barabama/merged.txt、farshid78/all |
| 荷兰 1-3MB/s e9b681 | NL | 可用 | 1.663 | 1.673 / 1.333 / 1.663 | 5/5 | 1078 | 1218 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 199999 | NL | 可用 | 1.848 | 1.954 / 1.625 / 1.848 | 5/5 | 1297 | 1171 | — | 上代复测、ermaozi/get_subscribe、ermaozi/v2ray、node-sub-zixf、Barabama/merged.txt、SoulBoy/free-nodes-clash |
| 荷兰 1-3MB/s e23b21 | NL | 可用 | 1.646 | 1.566 / 1.662 / 1.646 | 5/5 | 1406 | 1375 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s e59533 | NL | 可用 | 1.391 | 1.641 / 1.391 / 1.267 | 5/5 | 1328 | 1467 | — | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 荷兰 1-3MB/s 0bc1f2 | NL | 可用 | 1.488 | 1.488 / 0.968 / 1.772 | 5/5 | 1250 | 1453 | — | 上代复测、Barabama/merged |
| 荷兰 <1MB/s 5aac8d | NL | 可用 | 0.889 | 0.889 / 0.966 / 0.770 | 5/5 | 1250 | 1266 | — | 上代复测、Ruk1ng001/clash、Barabama/merged.txt |
| 荷兰 1-3MB/s 63229a | NL | 可用 | 1.261 | 0.687 / 1.467 / 1.261 | 5/5 | 1312 | 1218 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s d468f4 | NL | 可用 | 1.306 | 0.578 / 1.484 / 1.306 | 5/5 | 1406 | 1297 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s a54afb | NL | 可用 | 2.133 | 2.133 / 2.767 / 1.712 | 5/5 | 1313 | 1594 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s f3dd62 | NL | 可用 | 1.422 | 1.414 / 1.422 / 1.641 | 5/5 | 1360 | 1609 | — | 上代复测 |
| 荷兰 1-3MB/s e504b1 | NL | 可用 | 1.766 | 1.766 / 2.090 / 1.327 | 5/5 | 1359 | 1562 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s f68857 | NL | 可用 | 1.365 | 1.369 / 1.365 / 1.205 | 5/5 | 1219 | 4983 | — | free18/v2ray、Ruk1ng001/clash、Barabama/merged.txt、farshid78/all |
| 荷兰 1-3MB/s faaf59 | NL | 可用 | 1.510 | 1.822 / 0.205 / 1.510 | 5/5 | 1422 | 1297 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 荷兰 1-3MB/s 927e73 | NL | 可用 | 1.663 | 0.128 / 1.695 / 1.663 | 5/5 | 1281 | 1421 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s 588d51 | NL | 未测 | 1.552 | 1.552 / 0.952 / 1.754 | 5/5 | 1438 | — | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s d75b1e | NL | 未测 | 1.552 | 0.768 / 1.778 / 1.552 | 5/5 | 1438 | — | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 菲律宾 1-3MB/s 7c6a28 | PH | 可用 | 2.143 | 2.438 / 2.143 / 2.081 | 5/5 | 1437 | 1327 | 视频优先 | Ruk1ng001/clash |
| 菲律宾 1-3MB/s 6f0ac7 | PH | 不通 | 2.572 | 2.598 / 2.393 / 2.572 | 5/5 | 1281 | — | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 波兰 1-3MB/s a3b1ac | PL | 可用 | 1.502 | 0.499 / 1.869 / 1.502 | 5/5 | 1359 | 1312 | — | 上代复测 |
| 罗马尼亚 1-3MB/s 7b5e0e | RO | 可用 | 2.073 | 2.328 / 1.969 / 2.073 | 5/5 | 1422 | 1484 | — | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 1174d8 | RO | 可用 | 1.869 | 1.868 / 1.970 / 1.869 | 5/5 | 1422 | 1437 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 788320 | RO | 可用 | 2.116 | 2.116 / 1.524 / 2.143 | 5/5 | 1406 | 1467 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 31aa04 | RO | 可用 | 1.809 | 1.875 / 1.524 / 1.809 | 5/5 | 1297 | 1500 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 3af70a | RO | 可用 | 2.016 | 1.277 / 2.338 / 2.016 | 5/5 | 1422 | 1485 | — | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 9d7779 | RO | 可用 | 1.848 | 2.116 / 1.237 / 1.848 | 5/5 | 1375 | 1296 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 872348 | RO | 可用 | 2.008 | 1.225 / 2.008 / 2.306 | 5/5 | 1437 | 1265 | — | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 2fa8c7 | RO | 可用 | 1.848 | 2.099 / 0.927 / 1.848 | 5/5 | 1235 | 1467 | — | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 0ba8a0 | RO | 可用 | 1.022 | 0.714 / 1.022 / 1.962 | 5/5 | 1407 | 1266 | — | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 716212 | RO | 可用 | 2.072 | 2.255 / 2.072 / 1.992 | 5/5 | 1422 | 1514 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 600af0 | RO | 可用 | 1.977 | 2.143 / 1.889 / 1.977 | 5/5 | 1328 | 1547 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 559915 | RO | 可用 | 1.992 | 1.992 / 1.842 / 2.116 | 5/5 | 1422 | 1719 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 5e9331 | RO | 可用 | 1.962 | 1.962 / 2.107 / 1.283 | 5/5 | 1313 | 1577 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s b2af3b | RO | 可用 | 2.024 | 1.274 / 2.024 / 2.040 | 5/5 | 1422 | 1515 | — | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 2bd4fd | RO | 可用 | 1.547 | 1.673 / 0.611 / 1.547 | 5/5 | 1375 | 1546 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 1f1225 | RO | 可用 | 1.434 | 1.434 / 0.441 / 2.392 | 5/5 | 1344 | 1516 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 26d5d5 | RO | 未测 | 2.207 | 2.360 / 1.712 / 2.207 | 5/5 | 1453 | — | — | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 35f7c2 | RO | 未测 | 1.130 | 1.954 / 1.130 / 0.996 | 5/5 | 1453 | — | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 8a664d | RO | 未测 | 1.875 | 0.669 / 2.000 / 1.875 | 5/5 | 1453 | — | — | Barabama/merged、Ruk1ng001/clash |
| 瑞典 1-3MB/s 094d79 | SE | 可用 | 2.007 | 1.977 / 2.286 / 2.007 | 5/5 | 844 | 875 | 网页优先 | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、farshid78/all |
| 瑞典 1-3MB/s d1ae09 | SE | 可用 | 1.954 | 1.903 / 2.613 / 1.954 | 5/5 | 1234 | 983 | — | ALIILAPRO/v2ray、farshid78/all |
| 瑞典 1-3MB/s 0a91a9 | SE | 可用 | 2.197 | 2.000 / 2.197 / 2.246 | 5/5 | 1172 | 1312 | 视频优先 | farshid78/all |
| 瑞典 1-3MB/s 2f1cb6 | SE | 可用 | 1.962 | 2.255 / 1.932 / 1.962 | 5/5 | 1109 | 1282 | — | free18/v2ray、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 瑞典 1-3MB/s a99328 | SE | 可用 | 2.197 | 2.197 / 2.296 / 1.651 | 5/5 | 1250 | 1281 | — | ALIILAPRO/v2ray、farshid78/all |
| 泰国 3-6MB/s bf46a3 | TH | 可用 | 4.742 | 4.739 / 4.742 / 5.118 | 5/5 | 672 | 625 | 网页优先、视频优先 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 泰国 3-6MB/s 68054f | TH | 可用 | 4.785 | 4.303 / 4.785 / 4.972 | 5/5 | 672 | 625 | 网页优先、视频优先 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 泰国 3-6MB/s 314dcf | TH | 可用 | 4.231 | 4.413 / 4.065 / 4.231 | 5/5 | 672 | 734 | 网页优先、视频优先 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 泰国 1-3MB/s a8cea4 | TH | 可用 | 1.158 | 1.369 / 1.158 / 0.687 | 5/5 | 890 | 1172 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 泰国 1-3MB/s f9884c | TH | 可用 | 1.369 | 1.369 / 2.306 / 0.966 | 5/5 | 1203 | 1265 | — | 上代复测、Ruk1ng001/clash |
| 泰国 <1MB/s 95491e | TH | 可用 | 0.933 | 0.933 / 0.797 / 0.934 | 5/5 | 1219 | 1391 | — | 上代复测、Ruk1ng001/clash |
| 泰国 <1MB/s 3b6c1c | TH | 可用 | 0.729 | 0.729 / 0.699 / 1.002 | 5/5 | 1281 | 1280 | — | Ruk1ng001/clash |
| 泰国 1-3MB/s 32a52d | TH | 可用 | 1.056 | 1.556 / 1.056 / 0.825 | 5/5 | 1313 | 1827 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 泰国 <1MB/s a6af12 | TH | 可用 | 0.742 | 0.742 / 0.000 / 0.748 | 5/5 | 1141 | 2406 | — | Ruk1ng001/clash |
| 泰国 3-6MB/s 4e1dce | TH | 不通 | 4.788 | 5.019 / 4.788 / 4.530 | 5/5 | 703 | — | — | 上代复测 |
| 泰国 3-6MB/s 933626 | TH | 不通 | 4.530 | 4.492 / 4.530 / 4.785 | 5/5 | 688 | — | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 泰国 1-3MB/s b0fe05 | TH | 不通 | 2.328 | 1.369 / 2.485 / 2.328 | 5/5 | 687 | — | — | 上代复测 |
| 泰国 <1MB/s 6a3808 | TH | 不通 | 0.652 | 0.626 / 0.652 / 1.869 | 5/5 | 750 | — | — | Ruk1ng001/clash |
| 泰国 <1MB/s a34c3e | TH | 不通 | 0.739 | 0.729 / 0.762 / 0.739 | 5/5 | 782 | — | — | 上代复测、Ruk1ng001/clash |
| 泰国 1-3MB/s 4fbe87 | TH | 不通 | 1.006 | 1.006 / 1.467 / 0.799 | 5/5 | 1188 | — | — | 上代复测 |
| 泰国 <1MB/s 6341e3 | TH | 不通 | 0.779 | 2.064 / 0.709 / 0.779 | 5/5 | 1297 | — | — | 上代复测、Ruk1ng001/clash |
| 泰国 <1MB/s 254848 | TH | 不通 | 0.700 | 0.700 / 1.790 / 0.699 | 5/5 | 1266 | — | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 泰国 <1MB/s ac7daa | TH | 不通 | 0.859 | 0.859 / 0.300 / 1.426 | 5/5 | 1172 | — | — | 上代复测、Ruk1ng001/clash |
| 泰国 <1MB/s 647ff3 | TH | 不通 | 0.804 | 0.217 / 0.804 / 0.927 | 5/5 | 1312 | — | — | 上代复测、Ruk1ng001/clash |
| 泰国 <1MB/s 0c181b | TH | 不通 | 0.522 | 0.815 / 0.522 / 0.000 | 5/5 | 1359 | — | — | Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 27972b | US | 可用 | 2.783 | 1.862 / 2.783 / 3.048 | 5/5 | 546 | 578 | 网页优先、美国优选 | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、Surfboardv2ray/tg、ermaozi/v2ray、Barabama/merged.txt、farshid78/all |
| 美国 1-3MB/s d6875a | US | 可用 | 1.869 | 1.869 / 1.910 / 1.754 | 5/5 | 719 | 734 | 网页优先、美国优选 | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、farshid78/all |
| 美国 <1MB/s 20236f | US | 可用 | 0.621 | 0.644 / 0.573 / 0.621 | 5/5 | 688 | 672 | 网页优先 | 上代复测、Barabama/merged、Barabama/cfmem、ermaozi01/clash、Ruk1ng001/clash |
| 美国 3-6MB/s 7e6d95 | US | 可用 | 3.181 | 3.161 / 3.181 / 3.324 | 5/5 | 969 | 1000 | 网页优先、视频优先、美国优选 | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 美国 1-3MB/s 555fad | US | 可用 | 2.485 | 2.404 / 2.681 / 2.485 | 5/5 | 781 | 828 | 网页优先、视频优先、美国优选 | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、farshid78/all |
| 美国 1-3MB/s b7b3ba | US | 可用 | 2.709 | 2.226 / 2.797 / 2.709 | 5/5 | 1125 | 1093 | 视频优先、美国优选 | ermaozi/get_subscribe、ermaozi/v2ray |
| 美国 1-3MB/s 12a108 | US | 可用 | 2.179 | 2.179 / 2.226 / 2.179 | 5/5 | 1031 | 1062 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 55e5dd | US | 可用 | 2.217 | 2.151 / 2.226 / 2.217 | 5/5 | 1031 | 1125 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 6d6f02 | US | 可用 | 2.188 | 2.115 / 2.188 / 2.188 | 5/5 | 1031 | 1032 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 92bc2e | US | 可用 | 2.404 | 2.090 / 2.426 / 2.404 | 5/5 | 1047 | 1046 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 518e03 | US | 可用 | 2.098 | 2.081 / 2.099 / 2.098 | 5/5 | 1031 | 1077 | 视频优先、美国优选 | 上代复测 |
| 美国 1-3MB/s fb5e2f | US | 可用 | 2.152 | 2.152 / 2.338 / 2.064 | 5/5 | 1031 | 1078 | 视频优先、美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s faf754 | US | 可用 | 2.081 | 2.160 / 2.081 / 2.056 | 5/5 | 1047 | 1077 | 视频优先、美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s 48fa67 | US | 可用 | 2.056 | 2.064 / 2.056 / 2.048 | 5/5 | 1062 | 1032 | 视频优先、美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s 73572c | US | 可用 | 2.115 | 2.040 / 2.115 / 2.207 | 5/5 | 1047 | 1093 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 7406cb | US | 可用 | 2.081 | 2.081 / 2.275 / 2.008 | 5/5 | 1031 | 1062 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s bd7b13 | US | 可用 | 2.031 | 2.008 / 2.031 / 2.116 | 5/5 | 1047 | 1109 | 视频优先、美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s e3a32f | US | 可用 | 2.024 | 2.024 / 2.048 / 2.007 | 5/5 | 1047 | 1016 | 视频优先、美国优选 | Ruk1ng001/clash |
| 美国 1-3MB/s 5882b4 | US | 可用 | 2.064 | 2.107 / 2.064 / 2.000 | 5/5 | 1047 | 1062 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s ded36b | US | 可用 | 2.064 | 2.151 / 2.064 / 2.000 | 5/5 | 1031 | 1125 | 视频优先、美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s 8c441a | US | 可用 | 2.081 | 2.151 / 1.985 / 2.081 | 5/5 | 1047 | 1062 | 美国优选 | 上代复测 |
| 美国 1-3MB/s b59586 | US | 可用 | 2.090 | 2.522 / 2.090 / 1.970 | 5/5 | 1031 | 1062 | 美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s 6b31c0 | US | 可用 | 2.133 | 1.961 / 2.133 / 2.133 | 5/5 | 1062 | 1092 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s b91c8c | US | 可用 | 2.124 | 1.925 / 2.370 / 2.124 | 5/5 | 1063 | 1046 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s e4d245 | US | 可用 | 1.970 | 1.925 / 2.090 / 1.970 | 5/5 | 1031 | 1094 | 美国优选 | Ruk1ng001/clash |
| 美国 1-3MB/s bdedf5 | US | 可用 | 2.246 | 2.246 / 2.359 / 1.882 | 5/5 | 1047 | 1108 | 美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s f7c682 | US | 可用 | 1.547 | 1.547 / 1.695 / 0.844 | 5/5 | 1078 | 1375 | — | Barabama/merged、Barabama/merged.txt |
| 美国 1-3MB/s 998527 | US | 可用 | 2.652 | 2.829 / 2.652 / 2.307 | 5/5 | 1156 | 1640 | — | Barabama/merged、Barabama/merged.txt |
| 美国 1-3MB/s d44bf3 | US | 可用 | 2.317 | 2.317 / 2.438 / 2.276 | 5/5 | 1171 | 1625 | — | 上代复测、Ruk1ng001/clash |
| 美国 <1MB/s 35fa69 | US | 可用 | 0.796 | 0.000 / 0.796 / 1.252 | 5/5 | 828 | 2187 | — | Barabama/merged、free18/v2ray、Ruk1ng001/clash、Barabama/merged.txt |
| 美国 3-6MB/s d760cb | US | 不通 | 3.240 | 3.142 / 3.737 / 3.240 | 5/5 | 1250 | — | — | 上代复测、Ruk1ng001/clash |
| 美国 3-6MB/s 9ad75d | US | 不通 | 3.181 | 3.065 / 3.181 / 3.261 | 5/5 | 1094 | — | — | Barabama/merged、Barabama/cfmem、ermaozi01/clash、Surfboardv2ray/tg、ALIILAPRO/v2ray、ts-sf/fly_3、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 美国 1-3MB/s 409206 | US | 不通 | 2.560 | 2.860 / 2.416 / 2.560 | 5/5 | 1031 | — | — | Ruk1ng001/clash |
| 美国 1-3MB/s 8f592a | US | 不通 | 2.392 | 2.392 / 2.510 / 2.381 | 5/5 | 1016 | — | — | 上代复测 |
| 美国 1-3MB/s 4cbb54 | US | 不通 | 1.561 | 0.717 / 1.992 / 1.561 | 5/5 | 1172 | — | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s f7024e | US | 不通 | 2.572 | 2.572 / 1.876 / 3.683 | 5/5 | 1266 | — | — | 上代复测、Ruk1ng001/clash |
| 越南 3-6MB/s e30c86 | VN | 可用 | 4.376 | 4.301 / 4.376 / 4.415 | 5/5 | 687 | 733 | 网页优先、视频优先 | 上代复测、Ruk1ng001/clash |
| 越南 1-3MB/s 34963d | VN | 可用 | 2.008 | 3.346 / 2.008 / 1.410 | 5/5 | 671 | 781 | 网页优先 | Barabama/merged、Ruk1ng001/clash |
| 越南 3-6MB/s 3653ef | VN | 不通 | 4.614 | 3.820 / 4.614 / 4.698 | 5/5 | 656 | — | — | 上代复测、Ruk1ng001/clash |
| 越南 3-6MB/s 4d435d | VN | 不通 | 3.793 | 3.304 / 4.128 / 3.793 | 5/5 | 703 | — | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 越南 1-3MB/s 534074 | VN | 不通 | 1.561 | 1.561 / 2.056 / 1.430 | 5/5 | 671 | — | — | Barabama/merged、Ruk1ng001/clash |
| 越南 1-3MB/s 6f581a | VN | 不通 | 1.679 | 1.679 / 1.741 / 1.333 | 5/5 | 672 | — | — | Ruk1ng001/clash |
| 越南 <1MB/s c98dd0 | VN | 不通 | 0.656 | 1.340 / 0.656 / 0.315 | 5/5 | 406 | — | — | ermaozi/get_subscribe |

## 淘汰统计

{"slow_or_download_unstable": 42, "final_recheck_failed": 1, "runtime_untested": 93, "invalid_config": 52, "prescreen_skipped_dead_endpoint": 799, "prescreen_failed": 12076, "connection_or_region_failed": 37, "exit_in_excluded_region": 5}

下载测试累计读取 5255688595 字节。
URI 保守导出 60 个，无法无损表达 112 个；完整节点以 YAML 为准。
其中 v2rayN 可导入 60 个（亚洲 19 个）；http 类节点 v2rayN 不支持该协议，只保留在 YAML 中。
本轮按出口地区排除 0 个（排除地区：CN）。
