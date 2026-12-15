# 当日节点测试结果

检测时间：2026-12-15T07:30:02+08:00（北京时间）。
速度为三轮含失败零值的中位下行；HTTPS 耗时包含连接和读取，不是 Ping。
来源一栏列出抓到该节点的公开订阅仓库；完整链接见 [SOURCES.md](SOURCES.md)。

谷歌一栏是直连 google.com/generate_204 的实测结果，与下载速度无关。

同一实测出口保留一条。去重前 226 条，合并 49 条，最终 177 条。缺少出口证据时不合并。

四个手动优选组都要求双目标连接 5/5、谷歌检查通过，且三轮下载均达标。网页优先要求 HTTPS 中位耗时、谷歌响应都不超过 1 秒，每轮至少 0.5 MB/s。视频优先要求两项耗时都不超过 1.5 秒，每轮至少 2 MB/s。亚洲优选取港、日、新、韩、台、澳，两项耗时都不超过 1.5 秒，每轮至少 0.5 MB/s。美国优选只看实测美国出口，两项耗时都不超过 1.5 秒，每轮至少 1 MB/s，优先稳定的高速线路。各优选组内同一已知出口只取一条。没有符合条件的节点时隐藏该组。这些结果只反映检测时的网络表现，视频平台和 AI 服务可用性需另行确认。

| 节点 | 实测地区 | 谷歌 | 中位 MB/s | 三轮 MB/s | 连接成功 | HTTPS ms | 谷歌 ms | 优选组 | 来源 |
|---|---|---|---:|---|---:|---:|---:|---|---|
| 香港 1-3MB/s 9deaae | HK | 可用 | 2.994 | 3.483 / 2.994 / 2.829 | 5/5 | 125 | 327 | 网页优先、视频优先、亚洲优选 | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash |
| 日本 <1MB/s 89b798 | JP | 可用 | 0.884 | 0.632 / 0.884 / 1.085 | 5/5 | 516 | 796 | 网页优先、亚洲优选 | 上代复测 |
| 日本 1-3MB/s 2e9ac4 | JP | 可用 | 2.276 | 2.276 / 3.103 / 2.089 | 5/5 | 1187 | 1172 | 视频优先、亚洲优选 | 上代复测、longyang1233/clash、Ruk1ng001/clash |
| 日本 1-3MB/s 680ace | JP | 可用 | 2.057 | 1.673 / 2.057 / 2.306 | 5/5 | 1063 | 1187 | 亚洲优选 | longyang1233/clash |
| 日本 1-3MB/s e8afea | JP | 可用 | 2.426 | 2.450 / 2.382 / 2.426 | 5/5 | 1265 | 1094 | 视频优先、亚洲优选 | longyang1233/clash |
| 日本 1-3MB/s 5df748 | JP | 可用 | 2.169 | 2.246 / 2.048 / 2.169 | 5/5 | 1391 | 1468 | 视频优先、亚洲优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 日本 1-3MB/s 2da025 | JP | 可用 | 2.179 | 1.748 / 2.179 / 2.653 | 5/5 | 1453 | 1328 | 亚洲优选 | 上代复测、Ruk1ng001/clash |
| 日本 1-3MB/s 22ea64 | JP | 可用 | 1.796 | 1.796 / 2.188 / 1.493 | 5/5 | 1453 | 1093 | 亚洲优选 | 上代复测、Ruk1ng001/clash |
| 韩国 <1MB/s 403b48 | KR | 可用 | 0.772 | 0.000 / 0.772 / 2.462 | 5/5 | 1281 | 750 | — | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 韩国 1-3MB/s 8988e0 | KR | 不通 | 2.089 | 0.000 / 2.089 / 2.116 | 5/5 | 469 | — | — | Barabama/merged |
| 新加坡 1-3MB/s df9b4b | SG | 可用 | 2.767 | 2.612 / 2.767 / 3.631 | 5/5 | 782 | 797 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 1-3MB/s 76317e | SG | 可用 | 1.267 | 1.267 / 1.300 / 1.208 | 5/5 | 2453 | 2421 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 1-3MB/s e6f1f4 | SG | 可用 | 1.255 | 1.092 / 1.320 / 1.255 | 5/5 | 2390 | 2608 | — | Ruk1ng001/clash |
| 新加坡 1-3MB/s e6fd57 | SG | 可用 | 1.060 | 1.032 / 1.237 / 1.060 | 5/5 | 2328 | 2734 | — | Ruk1ng001/clash |
| 台湾 10+MB/s 9e668f | TW | 可用 | 10.230 | 7.533 / 11.380 / 10.230 | 5/5 | 141 | 359 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged、Barabama/datiya、ripaojiedian/clash、ermaozi/get_subscribe、Ruk1ng001/clash |
| 台湾 3-6MB/s 79cc83 | TW | 可用 | 5.818 | 6.168 / 5.818 / 5.818 | 5/5 | 468 | 437 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 台湾 3-6MB/s 3db1ae | TW | 可用 | 5.122 | 3.459 / 5.122 / 6.650 | 5/5 | 328 | 1702 | — | 上代复测、Ruk1ng001/clash |
| 巴西 1-3MB/s f28340 | BR | 可用 | 1.258 | 1.161 / 1.323 / 1.258 | 5/5 | 1860 | 1875 | — | Barabama/merged |
| 瑞士 1-3MB/s 8e52b7 | CH | 可用 | 1.395 | 1.270 / 1.395 / 1.556 | 5/5 | 1110 | 1250 | — | Barabama/merged、Barabama/merged.txt |
| 德国 1-3MB/s 3f1639 | DE | 可用 | 2.008 | 1.946 / 2.008 / 2.016 | 5/5 | 1265 | 1250 | — | ermaozi/get_subscribe、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、FreeHarbor/all、farshid78/all |
| 德国 1-3MB/s e8f6dd | DE | 可用 | 2.207 | 1.684 / 2.207 / 2.255 | 5/5 | 1141 | 1453 | — | farshid78/all |
| 德国 1-3MB/s 16c02b | DE | 可用 | 1.615 | 1.620 / 1.538 / 1.615 | 5/5 | 1422 | 1500 | — | Barabama/merged、Ruk1ng001/clash |
| 德国 1-3MB/s 0b20fc | DE | 可用 | 1.561 | 1.605 / 1.561 / 1.528 | 5/5 | 1438 | 1500 | — | Ruk1ng001/clash |
| 德国 1-3MB/s ec5131 | DE | 可用 | 1.712 | 1.712 / 1.724 / 1.520 | 5/5 | 1437 | 1500 | — | 上代复测、Barabama/merged |
| 德国 1-3MB/s 70464a | DE | 可用 | 1.730 | 1.730 / 1.822 / 1.459 | 5/5 | 1438 | 1328 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 德国 1-3MB/s 37cebb | DE | 可用 | 1.277 | 1.365 / 1.277 / 0.998 | 5/5 | 1547 | 1562 | — | 上代复测 |
| 德国 1-3MB/s 490976 | DE | 可用 | 1.954 | 1.897 / 2.124 / 1.954 | 5/5 | 1687 | 1858 | — | node-sub-zixf、FreeHarbor/all |
| 德国 1-3MB/s 61aee7 | DE | 可用 | 1.657 | 1.706 / 1.657 / 0.422 | 5/5 | 1203 | 1155 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 爱沙尼亚 <1MB/s 8dcfe0 | EE | 可用 | 0.756 | 0.558 / 1.213 / 0.756 | 5/5 | 1453 | 2812 | — | free18/v2ray、Ruk1ng001/clash |
| 法国 6-10MB/s d2a437 | FR | 可用 | 8.256 | 2.925 / 8.989 / 8.256 | 5/5 | 484 | 1219 | 视频优先 | ermaozi/get_subscribe |
| 法国 1-3MB/s 03f798 | FR | 可用 | 1.626 | 1.625 / 1.889 / 1.626 | 5/5 | 1172 | 1016 | — | 上代复测、Ruk1ng001/clash |
| 法国 1-3MB/s ea1d6f | FR | 可用 | 1.556 | 1.484 / 1.690 / 1.556 | 5/5 | 1203 | 1234 | — | Ruk1ng001/clash |
| 法国 1-3MB/s 67b649 | FR | 可用 | 1.493 | 1.391 / 1.741 / 1.493 | 5/5 | 1141 | 1233 | — | 上代复测、Ruk1ng001/clash |
| 法国 1-3MB/s 9b426e | FR | 可用 | 2.057 | 2.057 / 1.977 / 2.188 | 5/5 | 1312 | 1296 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 法国 1-3MB/s 092651 | FR | 可用 | 1.641 | 1.835 / 1.524 / 1.641 | 5/5 | 1234 | 1266 | — | 上代复测、Ruk1ng001/clash |
| 法国 1-3MB/s ffa7a8 | FR | 可用 | 1.064 | 1.064 / 1.148 / 0.972 | 5/5 | 1328 | 1342 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 法国 1-3MB/s 8c70dc | FR | 可用 | 1.822 | 1.822 / 1.889 / 1.631 | 5/5 | 1547 | 1578 | — | Barabama/merged、Ruk1ng001/clash |
| 法国 1-3MB/s 6c7247 | FR | 可用 | 1.875 | 1.875 / 1.585 / 1.876 | 5/5 | 1609 | 1625 | — | 上代复测、Barabama/merged |
| 法国 1-3MB/s 104a94 | FR | 可用 | 1.580 | 1.450 / 1.580 / 1.595 | 5/5 | 1844 | 1717 | — | ermaozi/get_subscribe、Ruk1ng001/clash |
| 英国 1-3MB/s 641d95 | GB | 可用 | 1.625 | 0.583 / 1.625 / 1.651 | 5/5 | 1547 | 1500 | — | 上代复测 |
| 英国 1-3MB/s f18d24 | GB | 可用 | 1.274 | 0.341 / 1.556 / 1.274 | 5/5 | 1735 | 1641 | — | Ruk1ng001/clash |
| 印尼 3-6MB/s 75edfc | ID | 可用 | 3.765 | 3.765 / 4.376 / 1.748 | 5/5 | 687 | 687 | 网页优先 | longyang1233/clash |
| 印尼 1-3MB/s 3dd98b | ID | 可用 | 1.712 | 1.636 / 1.712 / 4.162 | 5/5 | 703 | 672 | 网页优先 | 上代复测、Ruk1ng001/clash |
| 印尼 1-3MB/s d9899a | ID | 可用 | 2.485 | 2.485 / 1.701 / 3.200 | 5/5 | 1515 | 1672 | — | 上代复测、longyang1233/clash、Ruk1ng001/clash |
| 印尼 1-3MB/s 675f70 | ID | 可用 | 1.240 | 1.240 / 0.727 / 2.548 | 5/5 | 718 | 1687 | — | Barabama/merged、Ruk1ng001/clash |
| 印尼 1-3MB/s 95652e | ID | 不通 | 1.718 | 1.610 / 1.718 / 3.261 | 5/5 | 1390 | — | — | 上代复测、longyang1233/clash、Ruk1ng001/clash |
| 拉脱维亚 1-3MB/s b0f364 | LV | 可用 | 1.471 | 1.471 / 1.493 / 1.071 | 5/5 | 1266 | 1391 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Surfboardv2ray/tg、ermaozi/v2ray、node-sub-zixf、Barabama/merged.txt、FreeHarbor/all、farshid78/all |
| 墨西哥 <1MB/s 18d0ae | MX | 可用 | 0.754 | 1.166 / 0.754 / 0.429 | 5/5 | 1875 | 1655 | — | Barabama/merged、Ruk1ng001/clash |
| 墨西哥 <1MB/s 101444 | MX | 可用 | 0.500 | 1.213 / 0.248 / 0.500 | 5/5 | 2109 | 1718 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 墨西哥 1-3MB/s d3d09b | MX | 不通 | 1.835 | 1.835 / 1.875 / 1.283 | 5/5 | 1563 | — | — | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 墨西哥 1-3MB/s 047d63 | MX | 不通 | 1.045 | 1.045 / 0.720 / 1.695 | 5/5 | 1531 | — | — | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 荷兰 6-10MB/s 8b5bca | NL | 可用 | 6.914 | 2.040 / 7.214 / 6.914 | 5/5 | 610 | 983 | 网页优先、视频优先 | Ruk1ng001/clash |
| 荷兰 1-3MB/s 560d7c | NL | 可用 | 2.286 | 1.977 / 5.450 / 2.286 | 5/5 | 1110 | 1500 | — | Barabama/merged.txt |
| 荷兰 1-3MB/s 5aac8d | NL | 可用 | 1.969 | 1.917 / 2.188 / 1.969 | 5/5 | 1266 | 1093 | — | Ruk1ng001/clash、Barabama/merged.txt、farshid78/all |
| 荷兰 1-3MB/s 927e73 | NL | 可用 | 1.552 | 1.605 / 1.551 / 1.552 | 5/5 | 1422 | 1452 | — | Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s faaf59 | NL | 可用 | 1.580 | 1.528 / 1.754 / 1.580 | 5/5 | 1437 | 1437 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 荷兰 1-3MB/s 112c55 | NL | 可用 | 1.631 | 1.484 / 1.631 / 1.736 | 5/5 | 1453 | 1467 | — | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 荷兰 1-3MB/s bbcb8f | NL | 可用 | 1.561 | 1.561 / 1.442 / 1.816 | 5/5 | 1453 | 1469 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 荷兰 1-3MB/s 63229a | NL | 可用 | 1.430 | 1.595 / 1.430 / 1.410 | 5/5 | 1296 | 1046 | — | Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s 199999 | NL | 可用 | 1.438 | 1.610 / 1.062 / 1.438 | 5/5 | 1281 | 1141 | — | 上代复测、ermaozi/get_subscribe、ermaozi/v2ray、node-sub-zixf、Barabama/merged.txt、SoulBoy/free-nodes-clash |
| 荷兰 1-3MB/s 0bc1f2 | NL | 可用 | 1.369 | 1.020 / 1.590 / 1.369 | 5/5 | 1438 | 1296 | — | Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s 588d51 | NL | 可用 | 1.493 | 1.493 / 0.897 / 1.528 | 5/5 | 1438 | 1500 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s d468f4 | NL | 可用 | 1.388 | 0.776 / 1.391 / 1.388 | 5/5 | 1469 | 1437 | — | Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s 0b85c0 | NL | 可用 | 1.293 | 1.403 / 0.693 / 1.293 | 5/5 | 1438 | 1328 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s e23b21 | NL | 可用 | 1.580 | 1.542 / 1.580 / 1.620 | 5/5 | 1360 | 1594 | — | Ruk1ng001/clash |
| 荷兰 1-3MB/s 24fc3c | NL | 可用 | 1.585 | 1.533 / 1.585 / 1.724 | 5/5 | 1641 | 1609 | — | Ruk1ng001/clash |
| 荷兰 1-3MB/s f1c97a | NL | 可用 | 1.506 | 1.459 / 1.506 / 1.595 | 5/5 | 1516 | 1359 | — | 上代复测 |
| 荷兰 1-3MB/s 0b0921 | NL | 可用 | 1.365 | 1.267 / 1.875 / 1.365 | 5/5 | 1438 | 1516 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s 86fff4 | NL | 可用 | 1.896 | 1.932 / 1.255 / 1.896 | 5/5 | 1531 | 1452 | — | 上代复测、Barabama/merged、Surfboardv2ray/tg、Barabama/merged.txt、farshid78/all |
| 荷兰 1-3MB/s d75b1e | NL | 可用 | 1.484 | 1.484 / 1.135 / 1.748 | 5/5 | 1468 | 1531 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 荷兰 1-3MB/s a54afb | NL | 可用 | 1.962 | 2.226 / 1.115 / 1.962 | 5/5 | 1312 | 1609 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s f3dd62 | NL | 可用 | 1.690 | 1.690 / 1.712 / 1.014 | 5/5 | 1422 | 1592 | — | 上代复测 |
| 荷兰 1-3MB/s 3930a7 | NL | 可用 | 1.575 | 0.451 / 1.575 / 1.610 | 5/5 | 1359 | 1405 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s e504b1 | NL | 可用 | 1.067 | 1.718 / 0.380 / 1.067 | 5/5 | 1406 | 1468 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s e9b681 | NL | 可用 | 1.108 | 1.889 / 0.257 / 1.108 | 5/5 | 1141 | 1312 | — | 上代复测、Ruk1ng001/clash |
| 菲律宾 1-3MB/s 6f0ac7 | PH | 不通 | 2.485 | 2.498 / 2.473 / 2.485 | 5/5 | 1265 | — | — | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 波兰 1-3MB/s a3b1ac | PL | 可用 | 1.118 | 0.593 / 1.228 / 1.118 | 5/5 | 1641 | 1733 | — | 上代复测 |
| 罗马尼亚 1-3MB/s 2bd4fd | RO | 可用 | 2.255 | 2.064 / 2.255 / 2.404 | 5/5 | 1484 | 1312 | 视频优先 | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 600af0 | RO | 可用 | 2.090 | 1.992 / 2.090 / 2.207 | 5/5 | 1406 | 1421 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 92a1c8 | RO | 可用 | 1.977 | 1.932 / 1.977 / 2.143 | 5/5 | 1406 | 1422 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 9d7779 | RO | 可用 | 1.917 | 1.917 / 1.947 / 1.862 | 5/5 | 1328 | 1328 | — | Barabama/merged |
| 罗马尼亚 1-3MB/s 716212 | RO | 可用 | 2.040 | 2.040 / 2.306 / 1.835 | 5/5 | 1406 | 1390 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s d7188d | RO | 可用 | 1.829 | 1.816 / 2.016 / 1.829 | 5/5 | 1469 | 1437 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 6de6cd | RO | 可用 | 1.932 | 1.932 / 1.707 / 2.000 | 5/5 | 1437 | 1483 | — | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s ab27eb | RO | 可用 | 1.932 | 1.932 / 1.668 / 2.276 | 5/5 | 1437 | 1500 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 1f1225 | RO | 可用 | 1.939 | 1.300 / 1.939 / 1.977 | 5/5 | 1328 | 1296 | — | Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 117a6c | RO | 可用 | 1.816 | 2.359 / 1.816 / 1.020 | 5/5 | 1328 | 1469 | — | 上代复测 |
| 罗马尼亚 1-3MB/s 681ab6 | RO | 可用 | 1.784 | 1.939 / 0.926 / 1.784 | 5/5 | 1422 | 1391 | — | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s f15cef | RO | 可用 | 1.946 | 1.985 / 1.946 / 1.939 | 5/5 | 1359 | 1593 | — | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 罗马尼亚 1-3MB/s 19ab06 | RO | 可用 | 1.829 | 1.829 / 1.803 / 2.450 | 5/5 | 1594 | 1452 | — | 上代复测 |
| 罗马尼亚 1-3MB/s 5e9331 | RO | 可用 | 1.855 | 1.939 / 1.855 / 1.790 | 5/5 | 1438 | 1530 | — | Barabama/merged |
| 罗马尼亚 1-3MB/s 788320 | RO | 可用 | 1.939 | 1.962 / 1.668 / 1.939 | 5/5 | 1437 | 1562 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 78cf50 | RO | 可用 | 2.048 | 1.561 / 2.133 / 2.048 | 5/5 | 1422 | 1593 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s f501ca | RO | 可用 | 1.422 | 1.422 / 1.373 / 1.917 | 5/5 | 1531 | 1469 | — | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s e8241c | RO | 可用 | 1.925 | 2.143 / 1.925 / 1.299 | 5/5 | 1500 | 1547 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 35f7c2 | RO | 可用 | 2.016 | 2.151 / 0.895 / 2.016 | 5/5 | 1359 | 1516 | — | 上代复测、Barabama/merged |
| 罗马尼亚 1-3MB/s 559915 | RO | 可用 | 1.076 | 1.955 / 1.076 / 0.793 | 5/5 | 1469 | 1578 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 31aa04 | RO | 可用 | 2.125 | 0.720 / 2.179 / 2.125 | 5/5 | 1641 | 1562 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 1174d8 | RO | 可用 | 1.358 | 1.362 / 1.148 / 1.358 | 5/5 | 1453 | 2437 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 瑞典 1-3MB/s cc5778 | SE | 可用 | 2.547 | 2.587 / 2.547 / 1.939 | 5/5 | 1250 | 1077 | — | farshid78/all |
| 瑞典 1-3MB/s a854c5 | SE | 可用 | 1.252 | 1.252 / 0.884 / 1.467 | 5/5 | 1500 | 3328 | — | Barabama/merged |
| 泰国 3-6MB/s 933626 | TH | 可用 | 4.571 | 4.415 / 4.695 / 4.571 | 5/5 | 688 | 641 | 网页优先、视频优先 | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 泰国 3-6MB/s 314dcf | TH | 可用 | 4.231 | 4.698 / 4.231 / 4.162 | 5/5 | 719 | 703 | 网页优先、视频优先 | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 泰国 1-3MB/s b0fe05 | TH | 可用 | 2.462 | 2.048 / 2.462 / 2.586 | 5/5 | 687 | 702 | 网页优先、视频优先 | 上代复测 |
| 泰国 <1MB/s 6341e3 | TH | 可用 | 0.780 | 0.780 / 2.023 / 0.670 | 5/5 | 1140 | 1234 | — | Ruk1ng001/clash |
| 泰国 <1MB/s 4fbe87 | TH | 可用 | 0.990 | 1.022 / 0.990 / 0.862 | 5/5 | 1469 | 1014 | — | Ruk1ng001/clash |
| 泰国 <1MB/s 32a52d | TH | 可用 | 0.834 | 0.834 / 0.745 / 1.848 | 5/5 | 1204 | 1406 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 泰国 1-3MB/s 8abbfb | TH | 可用 | 1.463 | 1.706 / 1.377 / 1.463 | 5/5 | 1656 | 1733 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 泰国 1-3MB/s cbf7a1 | TH | 可用 | 1.561 | 1.673 / 1.561 / 0.817 | 5/5 | 1688 | 1655 | — | 上代复测、Ruk1ng001/clash |
| 泰国 1-3MB/s 4b2244 | TH | 可用 | 1.434 | 1.615 / 1.403 / 1.434 | 5/5 | 2047 | 2016 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 泰国 <1MB/s a8cea4 | TH | 可用 | 0.796 | 1.065 / 0.647 / 0.796 | 5/5 | 1000 | 2312 | — | Barabama/merged、Ruk1ng001/clash |
| 泰国 <1MB/s ac7daa | TH | 可用 | 0.821 | 1.306 / 0.821 / 0.000 | 5/5 | 1047 | 1203 | — | Ruk1ng001/clash |
| 泰国 <1MB/s 5faaee | TH | 可用 | 0.675 | 0.675 / 0.355 / 1.078 | 5/5 | 1093 | 1437 | — | Ruk1ng001/clash |
| 泰国 1-3MB/s 5d5412 | TH | 未测 | 1.575 | 1.566 / 1.848 / 1.575 | 5/5 | 2016 | — | — | 上代复测、Ruk1ng001/clash |
| 泰国 <1MB/s b07105 | TH | 未测 | 0.512 | 0.512 / 0.616 / 0.193 | 5/5 | 1938 | — | — | Ruk1ng001/clash |
| 泰国 <1MB/s 8220be | TH | 未测 | 0.597 | 0.000 / 0.597 / 0.990 | 5/5 | 2110 | — | — | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 泰国 3-6MB/s bf46a3 | TH | 不通 | 4.875 | 4.875 / 4.533 / 4.923 | 5/5 | 672 | — | — | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 泰国 3-6MB/s 68054f | TH | 不通 | 4.698 | 4.413 / 4.698 / 5.122 | 5/5 | 672 | — | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 泰国 3-6MB/s 4e1dce | TH | 不通 | 4.338 | 4.571 / 4.338 / 4.130 | 5/5 | 703 | — | — | longyang1233/clash |
| 泰国 1-3MB/s 254848 | TH | 不通 | 1.600 | 1.673 / 0.826 / 1.600 | 5/5 | 954 | — | — | Barabama/merged、Ruk1ng001/clash |
| 泰国 1-3MB/s 95491e | TH | 不通 | 1.869 | 1.869 / 2.169 / 1.337 | 5/5 | 1109 | — | — | Ruk1ng001/clash |
| 泰国 1-3MB/s f9884c | TH | 不通 | 1.177 | 0.731 / 1.876 / 1.177 | 5/5 | 1282 | — | — | Ruk1ng001/clash |
| 泰国 <1MB/s 7757ab | TH | 不通 | 0.647 | 0.647 / 0.695 / 0.635 | 5/5 | 1328 | — | — | Ruk1ng001/clash |
| 泰国 1-3MB/s 0cbfd6 | TH | 不通 | 1.493 | 1.542 / 0.615 / 1.493 | 5/5 | 1656 | — | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 泰国 <1MB/s a34c3e | TH | 不通 | 0.804 | 0.804 / 0.371 / 0.817 | 5/5 | 1000 | — | — | Ruk1ng001/clash |
| 泰国 <1MB/s 613533 | TH | 不通 | 0.527 | 0.527 / 0.281 / 0.845 | 5/5 | 1250 | — | — | Barabama/merged、Ruk1ng001/clash |
| 泰国 <1MB/s 647ff3 | TH | 不通 | 0.869 | 1.177 / 0.000 / 0.869 | 5/5 | 1125 | — | — | Ruk1ng001/clash |
| 泰国 1-3MB/s ee7786 | TH | 不通 | 1.657 | 1.657 / 1.712 / 0.090 | 5/5 | 1657 | — | — | Ruk1ng001/clash |
| 土耳其 1-3MB/s c6689e | TR | 可用 | 1.471 | 1.454 / 1.471 / 1.506 | 5/5 | 1453 | 1328 | — | Ruk1ng001/clash |
| 美国 1-3MB/s e507b7 | US | 可用 | 2.943 | 2.943 / 2.876 / 3.030 | 5/5 | 640 | 655 | 网页优先、视频优先、美国优选 | Barabama/merged、node-sub-zixf、Barabama/merged.txt |
| 美国 3-6MB/s 37bae1 | US | 可用 | 3.029 | 3.012 / 3.029 / 3.085 | 5/5 | 1000 | 1000 | 网页优先、视频优先、美国优选 | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash |
| 美国 1-3MB/s 27972b | US | 可用 | 1.620 | 1.286 / 1.816 / 1.620 | 5/5 | 765 | 718 | 网页优先、美国优选 | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、cgp/list.txt、peasoft/raw.txt、Barabama/merged.txt |
| 美国 1-3MB/s faf754 | US | 可用 | 2.307 | 2.307 / 2.509 / 2.099 | 5/5 | 1047 | 1046 | 视频优先、美国优选 | Ruk1ng001/clash |
| 美国 1-3MB/s 6b31c0 | US | 可用 | 2.115 | 2.057 / 2.115 / 2.198 | 5/5 | 1047 | 1062 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 48fa67 | US | 可用 | 2.107 | 2.133 / 2.107 / 2.048 | 5/5 | 1063 | 1094 | 视频优先、美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s ded36b | US | 可用 | 2.064 | 2.064 / 2.048 / 2.133 | 5/5 | 1046 | 1062 | 视频优先、美国优选 | Ruk1ng001/clash |
| 美国 1-3MB/s b59586 | US | 可用 | 2.056 | 2.040 / 2.073 / 2.056 | 5/5 | 1062 | 1078 | 视频优先、美国优选 | Ruk1ng001/clash |
| 美国 1-3MB/s bd7b13 | US | 可用 | 2.064 | 2.031 / 2.197 / 2.064 | 5/5 | 1047 | 1062 | 视频优先、美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s fb5e2f | US | 可用 | 2.098 | 2.124 / 2.024 / 2.098 | 5/5 | 1047 | 1032 | 视频优先、美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s fc0b19 | US | 可用 | 2.107 | 2.000 / 2.107 / 2.107 | 5/5 | 1047 | 1014 | 视频优先、美国优选 | Ruk1ng001/clash |
| 美国 1-3MB/s 6d6f02 | US | 可用 | 2.057 | 2.057 / 2.133 / 1.992 | 5/5 | 1031 | 1093 | 美国优选 | Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s bdedf5 | US | 可用 | 2.082 | 1.962 / 2.226 / 2.082 | 5/5 | 1047 | 1046 | 美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s 73572c | US | 可用 | 2.107 | 2.217 / 2.107 / 1.954 | 5/5 | 1031 | 1109 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 8c441a | US | 可用 | 2.099 | 1.939 / 2.099 / 2.265 | 5/5 | 1031 | 1062 | 美国优选 | 上代复测 |
| 美国 1-3MB/s b91c8c | US | 可用 | 2.115 | 2.115 / 2.133 / 1.917 | 5/5 | 1032 | 1046 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 55e5dd | US | 可用 | 2.216 | 1.910 / 2.227 / 2.216 | 5/5 | 1016 | 1109 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 12a108 | US | 可用 | 1.822 | 1.822 / 1.992 / 1.784 | 5/5 | 1032 | 1000 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 5882b4 | US | 可用 | 2.124 | 2.124 / 1.766 / 2.133 | 5/5 | 1031 | 1046 | 美国优选 | Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 518e03 | US | 可用 | 1.992 | 1.992 / 2.024 / 1.735 | 5/5 | 1032 | 1078 | 美国优选 | 上代复测 |
| 美国 1-3MB/s 92bc2e | US | 可用 | 2.057 | 1.707 / 2.197 / 2.057 | 5/5 | 1016 | 1062 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 7406cb | US | 可用 | 2.016 | 2.016 / 2.032 / 1.542 | 5/5 | 1031 | 1094 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s b17f39 | US | 可用 | 1.741 | 1.542 / 3.391 / 1.741 | 5/5 | 656 | 1219 | 美国优选 | Barabama/merged.txt |
| 美国 1-3MB/s d44bf3 | US | 可用 | 2.404 | 2.392 / 2.404 / 2.652 | 5/5 | 1250 | 1484 | 视频优先、美国优选 | Ruk1ng001/clash |
| 美国 1-3MB/s a6af05 | US | 可用 | 2.382 | 2.626 / 2.370 / 2.382 | 5/5 | 1406 | 1422 | 视频优先、美国优选 | farshid78/all |
| 美国 <1MB/s 4cbb54 | US | 可用 | 0.769 | 0.732 / 0.769 / 1.337 | 5/5 | 1390 | 1312 | — | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 美国 1-3MB/s 517ac1 | US | 可用 | 1.407 | 1.255 / 1.542 / 1.407 | 5/5 | 1547 | 1592 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash |
| 美国 1-3MB/s 74d8cb | US | 可用 | 2.680 | 2.328 / 2.942 / 2.680 | 5/5 | 1828 | 1969 | — | farshid78/all |
| 美国 1-3MB/s f59f76 | US | 可用 | 1.355 | 1.355 / 0.955 / 1.552 | 5/5 | 1656 | 1766 | — | Barabama/merged、free18/v2ray、Ruk1ng001/clash、cgp/list.txt、peasoft/raw.txt、Barabama/merged.txt、Pawdroid/sub、farshid78/all |
| 美国 <1MB/s 20236f | US | 可用 | 0.619 | 0.619 / 0.637 / 0.500 | 5/5 | 1562 | 1797 | — | 上代复测、Barabama/merged、Barabama/cfmem、ermaozi01/clash |
| 美国 <1MB/s 739eb7 | US | 可用 | 0.753 | 0.889 / 0.753 / 0.000 | 5/5 | 1812 | 1780 | — | Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 3dc767 | US | 未测 | 1.293 | 0.911 / 1.293 / 1.502 | 5/5 | 2688 | — | — | ermaozi/get_subscribe、ermaozi/v2ray |
| 美国 1-3MB/s 8f592a | US | 不通 | 2.197 | 2.370 / 1.829 / 2.197 | 5/5 | 859 | — | — | 上代复测、longyang1233/clash |
| 美国 3-6MB/s e1ee44 | US | 不通 | 3.658 | 3.658 / 4.063 / 3.605 | 5/5 | 1156 | — | — | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s c2931b | US | 不通 | 2.829 | 3.221 / 2.829 / 2.797 | 5/5 | 1187 | — | — | Ruk1ng001/clash |
| 美国 1-3MB/s cf30e3 | US | 不通 | 2.783 | 2.739 / 2.860 / 2.783 | 5/5 | 1094 | — | — | Barabama/merged、Barabama/cfmem、ermaozi01/clash、Surfboardv2ray/tg、ALIILAPRO/v2ray、ts-sf/fly_3、Barabama/merged.txt、farshid78/all |
| 美国 1-3MB/s bf209c | US | 不通 | 2.860 | 2.860 / 2.032 / 4.654 | 5/5 | 1093 | — | — | Ruk1ng001/clash |
| 美国 1-3MB/s e13f96 | US | 不通 | 2.382 | 1.962 / 2.415 / 2.382 | 5/5 | 1234 | — | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s d48037 | US | 不通 | 2.943 | 2.943 / 3.029 / 1.903 | 5/5 | 1219 | — | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s f7024e | US | 不通 | 2.031 | 2.031 / 1.816 / 2.783 | 5/5 | 1016 | — | — | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s e7d9a6 | US | 不通 | 1.784 | 1.784 / 1.730 / 2.072 | 5/5 | 1172 | — | — | Ruk1ng001/clash |
| 美国 1-3MB/s 08b3dd | US | 不通 | 2.245 | 2.245 / 1.925 / 3.581 | 5/5 | 1375 | — | — | Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s da79e5 | US | 不通 | 1.730 | 1.730 / 1.228 / 1.822 | 5/5 | 1437 | — | — | Ruk1ng001/clash |
| 美国 1-3MB/s e4e080 | US | 不通 | 2.370 | 3.161 / 2.370 / 0.000 | 5/5 | 1172 | — | — | Ruk1ng001/clash |
| 美国 1-3MB/s d760cb | US | 不通 | 1.736 | 0.000 / 1.736 / 3.459 | 5/5 | 1234 | — | — | Ruk1ng001/clash |
| 越南 3-6MB/s e30c86 | VN | 可用 | 4.571 | 4.571 / 4.972 / 3.631 | 5/5 | 657 | 625 | 网页优先、视频优先 | 上代复测、Ruk1ng001/clash |
| 越南 3-6MB/s 3653ef | VN | 可用 | 3.581 | 3.579 / 4.096 / 3.581 | 5/5 | 656 | 687 | 网页优先、视频优先 | 上代复测、Ruk1ng001/clash |
| 越南 <1MB/s 4d435d | VN | 可用 | 0.562 | 0.618 / 0.562 / 0.436 | 5/5 | 641 | 655 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |

## 淘汰统计

{"slow_or_download_unstable": 52, "final_recheck_failed": 2, "runtime_untested": 16, "invalid_config": 48, "prescreen_skipped_dead_endpoint": 12102, "prescreen_failed": 1118, "connection_or_region_failed": 41}

下载测试累计读取 5673163058 字节。
URI 保守导出 62 个，无法无损表达 115 个；完整节点以 YAML 为准。
其中 v2rayN 可导入 62 个（亚洲 11 个）；http 类节点 v2rayN 不支持该协议，只保留在 YAML 中。
本轮按出口地区排除 0 个（排除地区：CN）。
