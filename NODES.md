# 当日节点测试结果

检测时间：2026-12-14T07:30:01+08:00（北京时间）。
速度为三轮含失败零值的中位下行；HTTPS 耗时包含连接和读取，不是 Ping。
来源一栏列出抓到该节点的公开订阅仓库；完整链接见 [SOURCES.md](SOURCES.md)。

谷歌一栏是直连 google.com/generate_204 的实测结果，与下载速度无关。

同一实测出口保留一条。去重前 213 条，合并 41 条，最终 172 条。缺少出口证据时不合并。

四个手动优选组都要求双目标连接 5/5、谷歌检查通过，且三轮下载均达标。网页优先要求 HTTPS 中位耗时、谷歌响应都不超过 1 秒，每轮至少 0.5 MB/s。视频优先要求两项耗时都不超过 1.5 秒，每轮至少 2 MB/s。亚洲优选取港、日、新、韩、台、澳，两项耗时都不超过 1.5 秒，每轮至少 0.5 MB/s。美国优选只看实测美国出口，两项耗时都不超过 1.5 秒，每轮至少 1 MB/s，优先稳定的高速线路。各优选组内同一已知出口只取一条。没有符合条件的节点时隐藏该组。这些结果只反映检测时的网络表现，视频平台和 AI 服务可用性需另行确认。

| 节点 | 实测地区 | 谷歌 | 中位 MB/s | 三轮 MB/s | 连接成功 | HTTPS ms | 谷歌 ms | 优选组 | 来源 |
|---|---|---|---:|---|---:|---:|---:|---|---|
| 香港 10+MB/s 9221c1 | HK | 可用 | 12.800 | 8.130 / 15.038 / 12.800 | 5/5 | 172 | 343 | 网页优先、视频优先、亚洲优选 | ermaozi/get_subscribe |
| 香港 3-6MB/s 9deaae | HK | 可用 | 3.283 | 4.338 / 3.283 / 2.473 | 5/5 | 125 | 296 | 网页优先、视频优先、亚洲优选 | 上代复测、ermaozi/get_subscribe |
| 香港 6-10MB/s 26505a | HK | 可用 | 9.852 | 7.874 / 11.905 / 9.852 | 5/5 | 109 | 1360 | 视频优先、亚洲优选 | Barabama/merged、Barabama/cfmem、Barabama/datiya、ripaojiedian/clash、ermaozi/get_subscribe、ermaozi01/clash、Ruk1ng001/clash |
| 香港 <1MB/s e0bead | HK | 不通 | 0.551 | 0.600 / 0.545 / 0.551 | 5/5 | 187 | — | — | longyang1233/clash |
| 香港 3-6MB/s 5cc06d | HK | 不通 | 5.222 | 4.415 / 6.024 / 5.222 | 5/5 | 281 | — | — | longyang1233/clash、Ruk1ng001/clash |
| 香港 1-3MB/s b85a9b | HK | 不通 | 1.237 | 1.690 / 1.237 / 1.231 | 5/5 | 984 | — | — | longyang1233/clash |
| 日本 6-10MB/s d024d2 | JP | 可用 | 8.989 | 9.840 / 8.989 / 6.826 | 5/5 | 375 | 375 | 网页优先、视频优先、亚洲优选 | Ruk1ng001/clash |
| 日本 3-6MB/s 89b798 | JP | 可用 | 4.301 | 5.391 / 4.301 / 3.181 | 5/5 | 359 | 421 | 网页优先、视频优先、亚洲优选 | 上代复测 |
| 日本 3-6MB/s a87d2f | JP | 可用 | 3.281 | 1.992 / 3.281 / 3.738 | 5/5 | 360 | 436 | 网页优先、亚洲优选 | Ruk1ng001/clash |
| 日本 3-6MB/s fa0849 | JP | 可用 | 5.887 | 6.168 / 5.818 / 5.887 | 5/5 | 312 | 514 | 网页优先、视频优先、亚洲优选 | 上代复测、node-sub-zixf、farshid78/all |
| 日本 1-3MB/s 22ea64 | JP | 可用 | 2.198 | 1.790 / 2.198 / 2.317 | 5/5 | 1140 | 1203 | 亚洲优选 | 上代复测 |
| 日本 1-3MB/s 2da025 | JP | 可用 | 2.522 | 2.522 / 2.462 / 2.599 | 5/5 | 1140 | 1546 | — | 上代复测 |
| 日本 1-3MB/s 2e9ac4 | JP | 不通 | 2.403 | 2.639 / 2.403 / 2.286 | 5/5 | 1172 | — | — | 上代复测、longyang1233/clash、Ruk1ng001/clash |
| 日本 1-3MB/s 5df748 | JP | 不通 | 2.403 | 2.403 / 2.573 / 1.992 | 5/5 | 1219 | — | — | 上代复测 |
| 韩国 1-3MB/s eab828 | KR | 可用 | 2.188 | 2.188 / 3.141 / 1.580 | 5/5 | 344 | 625 | 网页优先、亚洲优选 | ermaozi/get_subscribe |
| 韩国 <1MB/s 403b48 | KR | 不通 | 0.723 | 0.000 / 2.349 / 0.723 | 5/5 | 500 | — | — | longyang1233/clash、Ruk1ng001/clash |
| 新加坡 3-6MB/s df9b4b | SG | 可用 | 5.686 | 5.686 / 5.690 / 5.446 | 5/5 | 515 | 546 | 网页优先、视频优先、亚洲优选 | Ruk1ng001/clash |
| 新加坡 1-3MB/s bd1c51 | SG | 可用 | 1.835 | 1.835 / 1.309 / 2.016 | 5/5 | 1313 | 1311 | 亚洲优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 1-3MB/s 76317e | SG | 可用 | 1.320 | 1.320 / 1.249 / 1.333 | 5/5 | 2359 | 2343 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 1-3MB/s b5f726 | SG | 不通 | 1.917 | 1.662 / 1.917 / 2.099 | 5/5 | 2172 | — | — | longyang1233/clash |
| 台湾 10+MB/s 9e668f | TW | 可用 | 11.142 | 7.421 / 11.628 / 11.142 | 5/5 | 172 | 313 | 网页优先、视频优先、亚洲优选 | Barabama/merged、Barabama/datiya、ripaojiedian/clash、ermaozi/get_subscribe、Ruk1ng001/clash |
| 台湾 10+MB/s 60b3b6 | TW | 可用 | 10.050 | 7.313 / 10.050 / 13.115 | 5/5 | 375 | 281 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged、Barabama/cfmem、ermaozi01/clash、Ruk1ng001/clash |
| 台湾 10+MB/s 31c635 | TW | 可用 | 14.625 | 6.168 / 14.625 / 16.529 | 5/5 | 172 | 421 | 网页优先、视频优先、亚洲优选 | Barabama/merged、Barabama/cfmem、Barabama/datiya、ripaojiedian/clash、ermaozi/get_subscribe、Ruk1ng001/clash |
| 台湾 6-10MB/s 71ea94 | TW | 可用 | 6.168 | 6.168 / 9.662 / 5.333 | 5/5 | 157 | 311 | 网页优先、视频优先、亚洲优选 | Barabama/merged、Barabama/cfmem、Barabama/datiya、ripaojiedian/clash、ermaozi/get_subscribe、ermaozi01/clash、Ruk1ng001/clash |
| 台湾 <1MB/s a32415 | TW | 可用 | 0.547 | 0.535 / 0.763 / 0.547 | 5/5 | 437 | 453 | 网页优先、亚洲优选 | Ruk1ng001/clash |
| 台湾 10+MB/s 3db1ae | TW | 可用 | 11.127 | 5.391 / 11.127 / 13.491 | 5/5 | 344 | 593 | 网页优先、视频优先、亚洲优选 | Barabama/merged、Barabama/cfmem、Ruk1ng001/clash |
| 台湾 3-6MB/s 79cc83 | TW | 可用 | 4.162 | 0.865 / 4.162 / 5.019 | 5/5 | 437 | 735 | 网页优先、亚洲优选 | 上代复测、Ruk1ng001/clash |
| 巴西 <1MB/s 4ed244 | BR | 可用 | 0.525 | 0.083 / 0.525 / 1.062 | 5/5 | 1844 | 1968 | — | 上代复测 |
| 德国 1-3MB/s cff9b0 | DE | 可用 | 1.690 | 1.690 / 1.917 / 1.600 | 5/5 | 860 | 906 | 网页优先 | ALIILAPRO/v2ray、farshid78/all |
| 德国 1-3MB/s 7ad416 | DE | 可用 | 2.317 | 2.064 / 2.317 / 2.426 | 5/5 | 1031 | 812 | 视频优先 | ermaozi/get_subscribe、ALIILAPRO/v2ray、ermaozi/v2ray、node-sub-zixf、farshid78/all |
| 德国 1-3MB/s 61aee7 | DE | 可用 | 1.889 | 1.754 / 1.889 / 2.306 | 5/5 | 1188 | 1235 | — | Barabama/merged |
| 德国 1-3MB/s b0ee5b | DE | 可用 | 1.631 | 1.270 / 1.631 / 1.809 | 5/5 | 1109 | 1157 | — | peasoft/NoMoreWalls、mahdibland/Eternity、Barabama/merged、ermaozi/get_subscribe、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ALIILAPRO/v2ray、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、SoulBoy/free-nodes-clash、farshid78/all |
| 德国 1-3MB/s e25547 | DE | 可用 | 1.520 | 1.515 / 1.520 / 1.748 | 5/5 | 1328 | 1468 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 德国 1-3MB/s ec5131 | DE | 可用 | 1.575 | 1.759 / 1.575 / 1.506 | 5/5 | 1438 | 1485 | — | 上代复测 |
| 德国 1-3MB/s 70464a | DE | 可用 | 1.673 | 1.434 / 1.679 / 1.673 | 5/5 | 1469 | 1344 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 德国 1-3MB/s 3ec166 | DE | 可用 | 1.696 | 1.784 / 1.696 / 1.376 | 5/5 | 1766 | 1483 | — | 上代复测 |
| 德国 1-3MB/s 37cebb | DE | 可用 | 1.418 | 0.320 / 1.418 / 1.510 | 5/5 | 1547 | 1563 | — | 上代复测 |
| 德国 <1MB/s 6871a3 | DE | 不通 | 0.723 | 0.723 / 1.277 / 0.614 | 5/5 | 1563 | — | — | longyang1233/clash |
| 爱沙尼亚 1-3MB/s 478848 | EE | 不通 | 2.695 | 1.580 / 3.581 / 2.695 | 5/5 | 703 | — | — | Ruk1ng001/clash、Barabama/merged.txt、farshid78/all |
| 法国 1-3MB/s 03f798 | FR | 可用 | 1.690 | 1.668 / 1.690 / 1.829 | 5/5 | 1203 | 1234 | — | 上代复测、Ruk1ng001/clash |
| 法国 1-3MB/s 67b649 | FR | 可用 | 1.585 | 1.515 / 1.585 / 1.620 | 5/5 | 1187 | 1187 | — | Ruk1ng001/clash |
| 法国 1-3MB/s 092651 | FR | 可用 | 1.641 | 1.484 / 1.646 / 1.641 | 5/5 | 1062 | 1250 | — | 上代复测、Ruk1ng001/clash |
| 法国 1-3MB/s 6c49d3 | FR | 可用 | 1.796 | 1.796 / 2.089 / 1.696 | 5/5 | 1375 | 1389 | — | 上代复测 |
| 法国 1-3MB/s 9b426e | FR | 可用 | 1.882 | 2.133 / 1.882 / 1.610 | 5/5 | 1266 | 1108 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 法国 1-3MB/s ffa7a8 | FR | 可用 | 1.274 | 1.274 / 0.952 / 1.399 | 5/5 | 1375 | 1375 | — | Ruk1ng001/clash |
| 法国 1-3MB/s 3730d1 | FR | 可用 | 1.977 | 1.815 / 1.977 / 1.985 | 5/5 | 1907 | 1922 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash |
| 法国 1-3MB/s 6c7247 | FR | 可用 | 1.772 | 1.772 / 1.333 / 2.275 | 5/5 | 1579 | 2000 | — | 上代复测、Ruk1ng001/clash |
| 英国 1-3MB/s 641d95 | GB | 可用 | 1.547 | 1.418 / 1.547 / 1.547 | 5/5 | 1484 | 1500 | — | 上代复测 |
| 英国 <1MB/s 0404fd | GB | 可用 | 0.753 | 0.826 / 0.753 / 0.619 | 5/5 | 3469 | 5797 | — | Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、Barabama/merged.txt、FreeHarbor/all、Pawdroid/sub、SoulBoy/free-nodes-clash |
| 印尼 1-3MB/s d9899a | ID | 可用 | 1.089 | 1.089 / 3.683 / 1.039 | 5/5 | 1500 | 1968 | — | longyang1233/clash、Ruk1ng001/clash |
| 印尼 3-6MB/s 2cbd92 | ID | 不通 | 3.459 | 3.459 / 3.685 / 2.876 | 5/5 | 672 | — | — | Ruk1ng001/clash |
| 印尼 3-6MB/s 3dd98b | ID | 不通 | 3.436 | 4.530 / 1.778 / 3.436 | 5/5 | 1437 | — | — | 上代复测 |
| 印尼 1-3MB/s 95652e | ID | 不通 | 1.753 | 1.753 / 1.707 / 1.796 | 5/5 | 1406 | — | — | 上代复测、longyang1233/clash、Ruk1ng001/clash |
| 立陶宛 <1MB/s dfc8f3 | LT | 可用 | 0.568 | 0.765 / 0.568 / 0.000 | 5/5 | 1234 | 1625 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、ermaozi/v2ray、Barabama/merged.txt |
| 拉脱维亚 1-3MB/s b0f364 | LV | 可用 | 1.434 | 1.947 / 1.403 / 1.434 | 5/5 | 1140 | 1187 | — | ermaozi/get_subscribe、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf |
| 墨西哥 1-3MB/s cfad7e | MX | 可用 | 1.497 | 1.497 / 1.222 / 1.566 | 5/5 | 1640 | 1656 | — | 上代复测 |
| 墨西哥 1-3MB/s d3d09b | MX | 可用 | 1.246 | 1.246 / 1.932 / 1.228 | 5/5 | 1547 | 2281 | — | 上代复测 |
| 墨西哥 1-3MB/s 047d63 | MX | 可用 | 1.571 | 1.571 / 1.842 / 1.148 | 5/5 | 1563 | 2391 | — | 上代复测、Barabama/merged |
| 墨西哥 <1MB/s 8c4d46 | MX | 不通 | 0.938 | 0.938 / 1.296 / 0.826 | 5/5 | 1718 | — | — | Ruk1ng001/clash |
| 墨西哥 <1MB/s fa6824 | MX | 不通 | 0.901 | 0.901 / 1.492 / 0.481 | 5/5 | 1672 | — | — | 上代复测、Ruk1ng001/clash |
| 墨西哥 <1MB/s 101444 | MX | 不通 | 0.810 | 0.810 / 1.267 / 0.295 | 5/5 | 1938 | — | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s bad393 | NL | 可用 | 2.359 | 2.359 / 2.382 / 2.348 | 5/5 | 1094 | 1077 | 视频优先 | node-sub-zixf、farshid78/all |
| 荷兰 1-3MB/s a00664 | NL | 可用 | 2.652 | 2.133 / 2.652 / 2.695 | 5/5 | 1218 | 1077 | 视频优先 | 上代复测、Ruk1ng001/clash、node-sub-zixf、FreeHarbor/all、farshid78/all |
| 荷兰 1-3MB/s e9b681 | NL | 可用 | 1.724 | 1.724 / 1.646 / 1.742 | 5/5 | 1125 | 1062 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s 07944d | NL | 可用 | 2.572 | 2.572 / 2.587 / 2.438 | 5/5 | 1031 | 1281 | 视频优先 | Barabama/merged、Barabama/merged.txt、FreeHarbor/all |
| 荷兰 1-3MB/s bbcb8f | NL | 可用 | 1.679 | 1.701 / 1.679 / 1.679 | 5/5 | 1438 | 1312 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 荷兰 1-3MB/s a54afb | NL | 可用 | 1.724 | 1.724 / 1.552 / 2.438 | 5/5 | 1422 | 1172 | — | Ruk1ng001/clash |
| 荷兰 1-3MB/s f1c97a | NL | 可用 | 1.625 | 1.754 / 1.528 / 1.625 | 5/5 | 1453 | 1343 | — | 上代复测 |
| 荷兰 1-3MB/s 199999 | NL | 可用 | 1.701 | 1.493 / 1.701 / 1.784 | 5/5 | 1265 | 1343 | — | 上代复测、anaer/Sub、ermaozi/get_subscribe、ermaozi/v2ray、node-sub-zixf、Barabama/merged.txt、SoulBoy/free-nodes-clash |
| 荷兰 1-3MB/s 36b371 | NL | 可用 | 1.605 | 1.414 / 1.713 / 1.605 | 5/5 | 1453 | 1483 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 荷兰 1-3MB/s 3653ec | NL | 可用 | 1.524 | 1.410 / 1.524 / 1.690 | 5/5 | 1438 | 1297 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 荷兰 1-3MB/s 0b0921 | NL | 可用 | 1.571 | 1.344 / 1.662 / 1.571 | 5/5 | 1469 | 1250 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s fea813 | NL | 可用 | 1.502 | 1.537 / 1.502 / 1.323 | 5/5 | 1453 | 1406 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s 0b85c0 | NL | 可用 | 1.538 | 1.538 / 1.283 / 1.575 | 5/5 | 1390 | 1407 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s 588d51 | NL | 可用 | 1.552 | 1.552 / 1.108 / 1.822 | 5/5 | 1453 | 1312 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s faaf59 | NL | 可用 | 1.625 | 0.791 / 1.707 / 1.625 | 5/5 | 1453 | 1452 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 荷兰 1-3MB/s 3930a7 | NL | 可用 | 1.556 | 1.463 / 1.668 / 1.556 | 5/5 | 1594 | 1422 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s e504b1 | NL | 可用 | 1.889 | 1.454 / 1.889 / 1.962 | 5/5 | 1344 | 1641 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s f3dd62 | NL | 可用 | 1.467 | 1.467 / 1.410 / 1.585 | 5/5 | 1438 | 1656 | — | 上代复测 |
| 荷兰 <1MB/s 9f874e | NL | 可用 | 0.955 | 1.730 / 0.955 / 0.728 | 5/5 | 1468 | 1531 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s 1641ce | NL | 可用 | 1.970 | 1.970 / 1.829 / 2.048 | 5/5 | 2500 | 1187 | — | farshid78/all |
| 荷兰 <1MB/s 86fff4 | NL | 可用 | 0.571 | 0.571 / 0.625 / 0.537 | 5/5 | 2640 | 2062 | — | farshid78/all |
| 荷兰 1-3MB/s d75b1e | NL | 可用 | 1.790 | 0.402 / 1.954 / 1.790 | 5/5 | 1453 | 1468 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 荷兰 <1MB/s f68857 | NL | 可用 | 0.586 | 0.599 / 0.000 / 0.586 | 5/5 | 4062 | 3218 | — | 上代复测、Ruk1ng001/clash、FreeHarbor/all、farshid78/all |
| 荷兰 <1MB/s 128a46 | NL | 可用 | 0.578 | 0.834 / 0.237 / 0.578 | 5/5 | 4656 | 4391 | — | Barabama/merged、free18/v2ray、Ruk1ng001/clash、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、FreeHarbor/all、Pawdroid/sub、farshid78/all |
| 荷兰 1-3MB/s cafd48 | NL | 不通 | 2.040 | 2.040 / 2.573 / 1.992 | 5/5 | 906 | — | — | longyang1233/clash、Ruk1ng001/clash |
| 菲律宾 1-3MB/s 6f0ac7 | PH | 可用 | 2.392 | 2.438 / 2.338 / 2.392 | 5/5 | 1266 | 1266 | 视频优先 | 上代复测、Barabama/merged |
| 波兰 1-3MB/s a3b1ac | PL | 可用 | 1.306 | 0.078 / 1.306 / 1.753 | 5/5 | 1437 | 1500 | — | 上代复测 |
| 罗马尼亚 1-3MB/s ca20e9 | RO | 可用 | 2.143 | 2.143 / 2.023 / 2.143 | 5/5 | 1422 | 1358 | 视频优先 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s bb6fe7 | RO | 可用 | 2.236 | 1.835 / 2.236 / 2.415 | 5/5 | 1422 | 1125 | — | Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 35f7c2 | RO | 可用 | 1.484 | 2.048 / 1.450 / 1.484 | 5/5 | 1453 | 1468 | — | 上代复测 |
| 罗马尼亚 1-3MB/s 19ab06 | RO | 可用 | 1.718 | 1.822 / 1.422 / 1.718 | 5/5 | 1390 | 1250 | — | Barabama/merged |
| 罗马尼亚 1-3MB/s 117a6c | RO | 可用 | 1.657 | 1.730 / 1.657 / 1.373 | 5/5 | 1390 | 1468 | — | 上代复测、Barabama/merged |
| 罗马尼亚 1-3MB/s 78cf50 | RO | 可用 | 2.000 | 2.143 / 2.000 / 0.785 | 5/5 | 1485 | 1422 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 <1MB/s 31aa04 | RO | 可用 | 0.996 | 0.996 / 2.099 / 0.752 | 5/5 | 1422 | 1358 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s d7188d | RO | 可用 | 1.939 | 0.700 / 1.939 / 1.939 | 5/5 | 1453 | 1266 | — | 上代复测、Barabama/merged |
| 罗马尼亚 <1MB/s 1174d8 | RO | 可用 | 0.996 | 0.674 / 0.996 / 1.977 | 5/5 | 1297 | 1483 | — | 上代复测 |
| 罗马尼亚 1-3MB/s 04fd50 | RO | 可用 | 2.404 | 2.404 / 2.829 / 2.286 | 5/5 | 1500 | 1514 | — | Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 2dabf2 | RO | 可用 | 2.188 | 2.404 / 2.188 / 2.124 | 5/5 | 1515 | 1577 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 716212 | RO | 可用 | 2.143 | 2.381 / 1.962 / 2.143 | 5/5 | 1390 | 1593 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 2d50b0 | RO | 可用 | 1.946 | 1.946 / 2.107 / 1.552 | 5/5 | 1438 | 1639 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s df4d88 | RO | 可用 | 1.580 | 1.538 / 1.712 / 1.580 | 5/5 | 1390 | 1516 | — | Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s e8241c | RO | 可用 | 1.679 | 1.528 / 2.560 / 1.679 | 5/5 | 1468 | 1561 | — | 上代复测、Barabama/merged |
| 罗马尼亚 1-3MB/s ab27eb | RO | 可用 | 1.668 | 2.107 / 1.668 / 1.497 | 5/5 | 1375 | 1687 | — | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 92a1c8 | RO | 可用 | 1.454 | 1.454 / 1.822 / 1.103 | 5/5 | 1375 | 1655 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 788320 | RO | 可用 | 1.303 | 1.809 / 1.303 / 1.073 | 5/5 | 1422 | 1641 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 600af0 | RO | 可用 | 1.016 | 1.016 / 1.120 / 0.772 | 5/5 | 1610 | 1561 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 <1MB/s 559915 | RO | 可用 | 0.929 | 2.197 / 0.929 / 0.531 | 5/5 | 1359 | 1625 | — | 上代复测、Barabama/merged |
| 俄罗斯 1-3MB/s bbc5e2 | RU | 可用 | 2.124 | 2.124 / 2.032 / 2.485 | 5/5 | 1125 | 1156 | 视频优先 | Barabama/merged、free18/v2ray、Ruk1ng001/clash、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、FreeHarbor/all |
| 泰国 3-6MB/s 933626 | TH | 可用 | 4.571 | 4.571 / 4.415 / 4.611 | 5/5 | 672 | 718 | 网页优先、视频优先 | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 泰国 3-6MB/s 68054f | TH | 可用 | 4.492 | 4.301 / 4.492 / 4.614 | 5/5 | 672 | 656 | 网页优先、视频优先 | 上代复测 |
| 泰国 1-3MB/s b0fe05 | TH | 可用 | 2.560 | 2.573 / 2.560 / 2.560 | 5/5 | 703 | 750 | 网页优先、视频优先 | 上代复测 |
| 泰国 1-3MB/s 3696df | TH | 可用 | 1.270 | 1.264 / 1.493 / 1.270 | 5/5 | 1719 | 1750 | — | Barabama/merged |
| 泰国 <1MB/s 0cbfd6 | TH | 可用 | 0.938 | 1.032 / 0.938 / 0.819 | 5/5 | 1672 | 1687 | — | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 泰国 1-3MB/s 4b2244 | TH | 可用 | 1.497 | 1.515 / 1.497 / 1.323 | 5/5 | 1750 | 1781 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 泰国 1-3MB/s cbf7a1 | TH | 可用 | 1.172 | 1.258 / 0.223 / 1.172 | 5/5 | 1688 | 1702 | — | 上代复测 |
| 泰国 <1MB/s e18a26 | TH | 可用 | 0.886 | 1.319 / 0.215 / 0.886 | 5/5 | 1657 | 1625 | — | longyang1233/clash、Ruk1ng001/clash |
| 泰国 3-6MB/s bf46a3 | TH | 不通 | 4.454 | 4.654 / 4.454 / 4.094 | 5/5 | 718 | — | — | longyang1233/clash、Ruk1ng001/clash |
| 泰国 3-6MB/s 314dcf | TH | 不通 | 4.162 | 3.738 / 4.301 / 4.162 | 5/5 | 735 | — | — | longyang1233/clash、Ruk1ng001/clash |
| 泰国 1-3MB/s 32a52d | TH | 不通 | 1.520 | 1.403 / 1.571 / 1.520 | 5/5 | 781 | — | — | 上代复测 |
| 泰国 1-3MB/s 5d5412 | TH | 不通 | 1.876 | 1.796 / 2.031 / 1.876 | 5/5 | 1734 | — | — | 上代复测、Ruk1ng001/clash |
| 泰国 1-3MB/s 8220be | TH | 不通 | 1.875 | 1.875 / 1.790 / 2.099 | 5/5 | 1687 | — | — | 上代复测、longyang1233/clash、Ruk1ng001/clash |
| 泰国 1-3MB/s 8abbfb | TH | 不通 | 1.701 | 1.701 / 1.730 / 1.454 | 5/5 | 1656 | — | — | 上代复测、longyang1233/clash、Ruk1ng001/clash |
| 土耳其 1-3MB/s 803992 | TR | 可用 | 1.724 | 1.724 / 1.736 / 1.718 | 5/5 | 1313 | 1468 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Barabama/merged.txt |
| 美国 3-6MB/s 27972b | US | 可用 | 4.492 | 2.652 / 4.492 / 4.698 | 5/5 | 657 | 688 | 网页优先、视频优先、美国优选 | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、cgp/list.txt、Surfboardv2ray/tg、ermaozi/v2ray、peasoft/raw.txt、farshid78/all |
| 美国 3-6MB/s 41e72f | US | 可用 | 3.123 | 3.065 / 3.123 / 3.200 | 5/5 | 985 | 985 | 网页优先、视频优先、美国优选 | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 美国 1-3MB/s 73572c | US | 可用 | 2.098 | 2.098 / 2.170 / 2.081 | 5/5 | 1063 | 1000 | 视频优先、美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s 6b31c0 | US | 可用 | 2.073 | 2.073 / 2.151 / 2.031 | 5/5 | 1046 | 1046 | 视频优先、美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s 8c441a | US | 可用 | 2.032 | 2.064 / 2.031 / 2.032 | 5/5 | 1032 | 1078 | 视频优先、美国优选 | 上代复测 |
| 美国 1-3MB/s bdedf5 | US | 可用 | 2.151 | 2.151 / 2.016 / 2.152 | 5/5 | 1047 | 1094 | 视频优先、美国优选 | 上代复测 |
| 美国 1-3MB/s 7406cb | US | 可用 | 2.245 | 2.000 / 2.360 / 2.245 | 5/5 | 1031 | 1061 | 视频优先、美国优选 | Ruk1ng001/clash |
| 美国 1-3MB/s 92bc2e | US | 可用 | 2.143 | 2.143 / 2.188 / 2.000 | 5/5 | 1000 | 1109 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 12a108 | US | 可用 | 2.124 | 2.000 / 2.124 / 2.133 | 5/5 | 1062 | 1139 | 视频优先、美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s fa30aa | US | 可用 | 2.090 | 2.090 / 2.306 / 1.992 | 5/5 | 1062 | 1063 | 美国优选 | 上代复测 |
| 美国 1-3MB/s 518e03 | US | 可用 | 1.984 | 1.984 / 1.962 / 2.016 | 5/5 | 1062 | 1093 | 美国优选 | 上代复测、Barabama/merged |
| 美国 1-3MB/s fb5e2f | US | 可用 | 2.000 | 2.000 / 2.393 / 1.868 | 5/5 | 1062 | 1109 | 美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s 48fa67 | US | 可用 | 1.962 | 1.784 / 1.962 / 2.040 | 5/5 | 1047 | 1108 | 美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s b91c8c | US | 可用 | 2.286 | 2.317 / 2.286 / 1.765 | 5/5 | 1047 | 1093 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 55e5dd | US | 可用 | 2.024 | 1.707 / 2.072 / 2.024 | 5/5 | 1032 | 1078 | 美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s 3410b9 | US | 可用 | 1.796 | 1.668 / 1.954 / 1.796 | 5/5 | 1031 | 1031 | 美国优选 | 上代复测 |
| 美国 1-3MB/s bd7b13 | US | 可用 | 2.349 | 2.498 / 2.349 / 1.395 | 5/5 | 1062 | 1047 | 美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 3-6MB/s 35fa69 | US | 可用 | 3.939 | 1.054 / 4.611 / 3.939 | 5/5 | 704 | 1203 | 美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s 517ac1 | US | 可用 | 1.651 | 1.542 / 1.651 / 1.651 | 5/5 | 1657 | 1640 | — | 上代复测 |
| 美国 <1MB/s 4af3e4 | US | 可用 | 0.905 | 0.771 / 0.905 / 1.228 | 5/5 | 1719 | 1703 | — | Ruk1ng001/clash |
| 美国 1-3MB/s 9abd74 | US | 可用 | 1.547 | 1.741 / 1.547 / 1.524 | 5/5 | 1547 | 1875 | — | 上代复测 |
| 美国 <1MB/s 7c4e28 | US | 可用 | 0.919 | 0.000 / 0.919 / 1.006 | 5/5 | 891 | 968 | — | 上代复测、anaer/Sub、peasoft/NoMoreWalls、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、mfuu/sub、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、SoulBoy/free-nodes-clash |
| 美国 3-6MB/s 549267 | US | 可用 | 3.939 | 1.264 / 4.000 / 3.939 | 4/5 | 1031.5 | 983 | — | 上代复测、Barabama/merged、Ruk1ng001/clash、Barabama/merged.txt、FreeHarbor/all |
| 美国 <1MB/s 20236f | US | 可用 | 0.528 | 0.499 / 0.528 / 0.553 | 5/5 | 1656 | 1922 | — | 上代复测、Barabama/merged、Barabama/cfmem、ermaozi01/clash |
| 美国 3-6MB/s b2e45e | US | 不通 | 3.346 | 2.977 / 3.346 / 3.683 | 5/5 | 1125 | — | — | Ruk1ng001/clash |
| 美国 3-6MB/s aa7fed | US | 不通 | 3.968 | 2.942 / 3.968 / 4.000 | 5/5 | 1234 | — | — | Ruk1ng001/clash |
| 美国 3-6MB/s 8f1495 | US | 不通 | 4.303 | 2.783 / 4.376 / 4.303 | 5/5 | 1110 | — | — | Ruk1ng001/clash |
| 美国 3-6MB/s 45580c | US | 不通 | 3.368 | 3.368 / 3.738 / 2.639 | 5/5 | 1156 | — | — | Ruk1ng001/clash |
| 美国 1-3MB/s 421e41 | US | 不通 | 2.667 | 2.426 / 3.048 / 2.667 | 5/5 | 1078 | — | — | Ruk1ng001/clash |
| 美国 1-3MB/s ea40ba | US | 不通 | 2.845 | 2.845 / 2.381 / 3.012 | 5/5 | 1062 | — | — | Ruk1ng001/clash |
| 美国 1-3MB/s 1d01e4 | US | 不通 | 2.653 | 2.653 / 2.797 / 2.207 | 5/5 | 1140 | — | — | ALIILAPRO/v2ray、farshid78/all |
| 美国 1-3MB/s e1ee44 | US | 不通 | 2.695 | 2.695 / 2.072 / 4.338 | 5/5 | 1109 | — | — | 上代复测 |
| 美国 1-3MB/s 9f7480 | US | 不通 | 2.370 | 2.797 / 1.955 / 2.370 | 5/5 | 1188 | — | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 3-6MB/s f7024e | US | 不通 | 3.241 | 1.939 / 3.261 / 3.241 | 5/5 | 1203 | — | — | Ruk1ng001/clash |
| 美国 1-3MB/s 99e832 | US | 不通 | 2.860 | 3.012 / 1.651 / 2.860 | 5/5 | 1219 | — | — | Ruk1ng001/clash |
| 美国 3-6MB/s e13f96 | US | 不通 | 3.390 | 2.768 / 3.390 / 3.793 | 5/5 | 1265 | — | — | Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 4fd37d | US | 不通 | 2.724 | 2.560 / 2.724 / 3.937 | 5/5 | 1453 | — | — | 上代复测、Barabama/merged |
| 美国 <1MB/s 4cbb54 | US | 不通 | 0.727 | 0.727 / 0.869 / 0.672 | 5/5 | 1437 | — | — | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 美国 1-3MB/s fef6ac | US | 不通 | 1.954 | 1.954 / 2.256 / 1.903 | 5/5 | 1907 | — | — | 上代复测、longyang1233/clash、Ruk1ng001/clash |
| 美国 1-3MB/s 8f592a | US | 不通 | 1.580 | 1.580 / 0.245 / 1.917 | 5/5 | 812 | — | — | longyang1233/clash |
| 美国 1-3MB/s d48037 | US | 不通 | 1.103 | 1.103 / 0.000 / 1.228 | 5/5 | 984 | — | — | Ruk1ng001/clash |
| 美国 1-3MB/s b12a2c | US | 不通 | 2.892 | 0.083 / 2.892 / 3.436 | 5/5 | 1125 | — | — | 上代复测 |
| 美国 1-3MB/s 55af75 | US | 不通 | 1.208 | 1.208 / 0.000 / 4.065 | 5/5 | 1032 | — | — | Ruk1ng001/clash |
| 越南 1-3MB/s fcc3c5 | VN | 可用 | 1.876 | 3.413 / 1.842 / 1.876 | 5/5 | 703 | 671 | 网页优先 | 上代复测、Ruk1ng001/clash |
| 越南 3-6MB/s 3653ef | VN | 不通 | 4.267 | 4.030 / 4.415 / 4.267 | 5/5 | 687 | — | — | 上代复测 |
| 越南 3-6MB/s e30c86 | VN | 不通 | 4.162 | 3.850 / 4.162 / 4.489 | 5/5 | 625 | — | — | 上代复测、longyang1233/clash |
| 越南 3-6MB/s 4d435d | VN | 不通 | 3.241 | 3.709 / 3.241 / 1.741 | 5/5 | 718 | — | — | longyang1233/clash、Ruk1ng001/clash |
| 越南 1-3MB/s 7d58f0 | VN | 不通 | 1.590 | 2.188 / 1.590 / 1.418 | 5/5 | 656 | — | — | 上代复测、longyang1233/clash、Ruk1ng001/clash |

## 淘汰统计

{"slow_or_download_unstable": 59, "final_recheck_failed": 4, "invalid_config": 46, "prescreen_skipped_dead_endpoint": 11282, "prescreen_failed": 1091, "connection_or_region_failed": 32}

下载测试累计读取 5373659326 字节。
URI 保守导出 54 个，无法无损表达 118 个；完整节点以 YAML 为准。
其中 v2rayN 可导入 54 个（亚洲 17 个）；http 类节点 v2rayN 不支持该协议，只保留在 YAML 中。
本轮按出口地区排除 0 个（排除地区：CN）。
