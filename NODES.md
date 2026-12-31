# 当日节点测试结果

完整测速开始于 2026-12-31T19:40:02+08:00（北京时间）。
完整测速完成于 2026-12-31T21:09:23+08:00。
速度为三轮含失败零值的中位下行；HTTPS 耗时包含连接和读取，不是 Ping。
来源一栏列出抓到该节点的公开订阅仓库；完整链接见 [SOURCES.md](SOURCES.md)。

谷歌一栏记录经对应节点访问 Google 的结果。仅发布连通检查通过的节点。

同一实测出口保留一条。去重前 83 条，合并 10 条，最终 73 条。缺少出口证据时不合并。
公开报告用 `exit_group` 标记同一轮实测中的相同出口。不同轮次的编号各自独立。

四个手动优选组都要求双目标连接 5/5、谷歌检查通过，且三轮下载均达标。网页优先要求 HTTPS 中位耗时、谷歌响应都不超过 1 秒，每轮至少 0.5 MB/s。视频优先要求两项耗时都不超过 1.5 秒，每轮至少 2 MB/s。亚洲优选取港、日、新、韩、台、澳，两项耗时都不超过 1.5 秒，每轮至少 0.5 MB/s。美国优选只看实测美国出口，两项耗时都不超过 1.5 秒，每轮至少 1 MB/s，优先稳定的高速线路。各优选组内同一已知出口只取一条。没有符合条件的节点时隐藏该组。这些结果只反映检测时的网络表现，视频平台和 AI 服务可用性需另行确认。

| 节点 | 实测地区 | 谷歌 | 中位 MB/s | 三轮 MB/s | 连接成功 | HTTPS ms | 谷歌 ms | 优选组 | 来源 |
|---|---|---|---:|---|---:|---:|---:|---|---|
| 新加坡 1-3MB/s df9b4b | SG | 可用 | 1.480 | 1.169 / 1.480 / 1.571 | 5/5 | 1015 | 968 | 亚洲优选 | 上代复测 |
| 新加坡 1-3MB/s 99af79 | SG | 可用 | 1.196 | 1.196 / 1.228 / 1.148 | 5/5 | 2360 | 2313 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s d59570 | SG | 可用 | 1.199 | 1.202 / 1.199 / 1.108 | 5/5 | 2453 | 2421 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s cfbd92 | SG | 可用 | 1.118 | 1.118 / 1.103 / 1.180 | 5/5 | 2406 | 2438 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 28ff68 | SG | 可用 | 1.135 | 1.135 / 1.087 / 1.138 | 5/5 | 2360 | 2375 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 4d3ae2 | SG | 可用 | 1.111 | 1.111 / 1.210 / 1.032 | 5/5 | 2406 | 2172 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 0e702e | SG | 可用 | 1.096 | 1.103 / 1.096 / 1.016 | 5/5 | 2407 | 2406 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 2d12c7 | SG | 可用 | 1.082 | 1.002 / 1.108 / 1.082 | 5/5 | 2422 | 2343 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 8846f9 | SG | 可用 | 1.101 | 1.101 / 0.988 / 1.213 | 5/5 | 2375 | 2452 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 331a11 | SG | 可用 | 1.120 | 0.977 / 1.158 / 1.120 | 5/5 | 2375 | 2125 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s e25a1b | SG | 可用 | 0.990 | 1.125 / 0.990 / 0.929 | 5/5 | 2375 | 2469 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s ee4f34 | SG | 可用 | 1.012 | 0.926 / 1.012 / 1.188 | 5/5 | 2390 | 2438 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 53164c | SG | 可用 | 0.931 | 1.106 / 0.931 / 0.922 | 5/5 | 2375 | 2422 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 4694af | SG | 可用 | 1.111 | 1.111 / 0.868 / 1.185 | 5/5 | 2359 | 2391 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 0b994a | SG | 可用 | 0.909 | 0.670 / 0.909 / 1.199 | 5/5 | 2344 | 2452 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 0dd74f | SG | 可用 | 1.058 | 1.058 / 1.058 / 1.219 | 5/5 | 2375 | 2577 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 5771e9 | SG | 可用 | 0.914 | 0.875 / 1.045 / 0.914 | 5/5 | 2625 | 2594 | — | ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s f4b990 | SG | 可用 | 1.039 | 1.080 / 0.849 / 1.039 | 5/5 | 2515 | 2436 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 28675e | SG | 可用 | 0.919 | 0.144 / 0.919 / 1.246 | 5/5 | 2203 | 2000 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s c1acf5 | SG | 可用 | 0.959 | 0.185 / 1.169 / 0.959 | 5/5 | 2359 | 2577 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 德国 1-3MB/s dfb069 | DE | 可用 | 1.261 | 0.794 / 2.599 / 1.261 | 5/5 | 922 | 735 | 网页优先 | MohammadBahemmat/all、Telegram/soskeynet、Telegram/configyab_free2 |
| 德国 1-3MB/s 23bd33 | DE | 可用 | 1.790 | 1.790 / 1.741 / 1.992 | 5/5 | 1016 | 844 | — | anaer/Sub、ermaozi/get_subscribe、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、snakem982/source、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml |
| 德国 1-3MB/s ac79fd | DE | 可用 | 1.502 | 1.502 / 1.502 / 1.515 | 5/5 | 1484 | 1422 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 德国 1-3MB/s 38df04 | DE | 可用 | 1.511 | 0.629 / 1.511 / 1.519 | 5/5 | 1500 | 1391 | — | farshid78/all、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml |
| 德国 1-3MB/s bc3fc6 | DE | 可用 | 2.107 | 0.424 / 2.107 / 2.286 | 5/5 | 875 | 1140 | — | Surfboardv2ray/tg、Telegram/proxy_online_net |
| 德国 <1MB/s b60256 | DE | 可用 | 0.806 | 1.778 / 0.806 / 0.273 | 5/5 | 1250 | 1312 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 德国 1-3MB/s 15799f | DE | 可用 | 1.225 | 1.225 / 1.303 / 0.000 | 5/5 | 2234 | 2547 | — | looomix/Node-Configs/main/configs/clash/config.yaml、rekt0ro/ProxyRift/main/subscriptions/light.txt、Diversan313/apex-parser |
| 法国 1-3MB/s adc915 | FR | 可用 | 1.778 | 1.625 / 1.778 / 1.903 | 5/5 | 1563 | 1547 | — | 上代复测 |
| 法国 1-3MB/s 11ce87 | FR | 可用 | 1.556 | 1.561 / 1.542 / 1.556 | 5/5 | 1875 | 1875 | — | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、snakem982/source |
| 英国 1-3MB/s 641d95 | GB | 可用 | 1.641 | 1.690 / 1.641 / 1.566 | 5/5 | 1485 | 1484 | — | 上代复测 |
| 英国 1-3MB/s eea57d | GB | 可用 | 1.939 | 1.862 / 1.939 / 1.992 | 5/5 | 1547 | 1515 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 英国 <1MB/s 078f17 | GB | 可用 | 0.673 | 0.673 / 1.463 / 0.597 | 5/5 | 1266 | 1827 | — | 上代复测、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、discovered:lemonnova/free-clash-nodes |
| 以色列 <1MB/s b92f39 | IL | 可用 | 0.929 | 0.929 / 1.493 / 0.653 | 5/5 | 1735 | 1608 | — | 上代复测 |
| 荷兰 3-6MB/s bccdd2 | NL | 可用 | 3.240 | 2.081 / 3.240 / 3.261 | 5/5 | 812 | 765 | 网页优先、视频优先 | 上代复测、peasoft/NoMoreWalls、mahdibland/Eternity、Barabama/merged、ripaojiedian/clash、ermaozi/get_subscribe、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、ripaojiedian/sub、farshid78/all、snakem982/source、Alirewa/config、MohammadBahemmat/all、mahdibland/merged、Telegram/mfvpnmfjd、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、discovered:lemonnova/free-clash-nodes |
| 荷兰 1-3MB/s 9521c2 | NL | 可用 | 1.538 | 1.538 / 1.459 / 1.580 | 5/5 | 1453 | 1343 | — | 上代复测 |
| 荷兰 1-3MB/s a1920f | NL | 可用 | 1.510 | 1.510 / 1.280 / 1.748 | 5/5 | 1469 | 1437 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s f1c97a | NL | 可用 | 1.283 | 1.274 / 1.344 / 1.283 | 5/5 | 1344 | 1359 | — | 上代复测 |
| 荷兰 1-3MB/s 3653ec | NL | 可用 | 1.552 | 1.552 / 1.261 / 1.753 | 5/5 | 1297 | 1421 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s 71cff6 | NL | 可用 | 1.362 | 1.210 / 1.362 / 2.107 | 5/5 | 1375 | 1358 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 <1MB/s f33703 | NL | 可用 | 0.750 | 0.779 / 0.709 / 0.750 | 5/5 | 1500 | 1202 | — | MohammadBahemmat/all |
| 荷兰 1-3MB/s e23b21 | NL | 可用 | 1.566 | 1.480 / 1.748 / 1.566 | 5/5 | 1641 | 1672 | — | 上代复测 |
| 荷兰 1-3MB/s 3930a7 | NL | 可用 | 1.502 | 1.442 / 1.502 / 1.510 | 5/5 | 1563 | 1390 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 85367d | NL | 可用 | 2.160 | 2.160 / 1.264 / 2.216 | 5/5 | 1313 | 1562 | — | 上代复测 |
| 荷兰 1-3MB/s 0b85c0 | NL | 可用 | 1.143 | 1.542 / 1.028 / 1.143 | 5/5 | 1390 | 1594 | — | 上代复测、ermaozi/get_subscribe、mahdibland/merged |
| 荷兰 1-3MB/s 117e7e | NL | 可用 | 1.947 | 1.947 / 0.616 / 2.081 | 5/5 | 1422 | 1547 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 30ba5a | NL | 可用 | 1.113 | 1.422 / 0.556 / 1.113 | 5/5 | 1422 | 1656 | — | 上代复测 |
| 荷兰 1-3MB/s baf84e | NL | 可用 | 1.454 | 1.078 / 1.454 / 1.590 | 5/5 | 1625 | 2702 | — | 上代复测 |
| 荷兰 1-3MB/s f3dd62 | NL | 可用 | 1.261 | 1.261 / 1.471 / 1.164 | 5/5 | 1594 | 2766 | — | 上代复测 |
| 荷兰 1-3MB/s e9b681 | NL | 可用 | 1.118 | 0.249 / 1.118 / 1.391 | 5/5 | 1188 | 1030 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s 24fc3c | NL | 可用 | 1.673 | 1.706 / 0.452 / 1.673 | 5/5 | 1640 | 1328 | — | 上代复测 |
| 波兰 <1MB/s 920038 | PL | 可用 | 0.862 | 0.862 / 0.940 / 0.839 | 5/5 | 1047 | 1360 | — | 0xRadikal/Free-v2ray-Configs、Diversan313/apex-parser |
| 波兰 1-3MB/s 681896 | PL | 可用 | 1.340 | 1.446 / 1.340 / 1.004 | 5/5 | 1625 | 1328 | — | 上代复测 |
| 波兰 <1MB/s e137cb | PL | 可用 | 0.852 | 0.406 / 0.877 / 0.852 | 5/5 | 1391 | 2391 | — | 0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、Diversan313/apex-parser |
| 罗马尼亚 1-3MB/s 665def | RO | 可用 | 1.939 | 2.349 / 1.219 / 1.939 | 5/5 | 1297 | 1093 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 046224 | RO | 可用 | 1.803 | 1.903 / 1.143 / 1.803 | 5/5 | 1484 | 1468 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 880ce6 | RO | 可用 | 1.835 | 0.848 / 1.835 / 1.848 | 5/5 | 1500 | 1468 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 681ab6 | RO | 可用 | 1.862 | 1.862 / 2.073 / 0.746 | 5/5 | 1375 | 1311 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 887841 | RO | 可用 | 1.939 | 0.619 / 2.327 / 1.939 | 5/5 | 1468 | 1484 | — | ermaozi/get_subscribe、Ruk1ng001/clash、mahdibland/merged |
| 罗马尼亚 1-3MB/s 204edc | RO | 可用 | 1.977 | 1.977 / 1.766 / 2.245 | 5/5 | 1515 | 1656 | — | ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 076c6e | RO | 可用 | 1.954 | 0.881 / 2.245 / 1.954 | 5/5 | 1594 | 1625 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 俄罗斯 1-3MB/s c96449 | RU | 可用 | 1.701 | 1.701 / 1.954 / 1.631 | 5/5 | 1422 | 1359 | — | looomix/Node-Configs/main/configs/clash/config.yaml |
| 俄罗斯 1-3MB/s e4bd0e | RU | 可用 | 1.135 | 1.135 / 1.108 / 1.387 | 5/5 | 1875 | 1766 | — | looomix/Node-Configs/main/configs/clash/config.yaml、rekt0ro/ProxyRift/main/subscriptions/all.txt、Diversan313/apex-parser |
| 泰国 1-3MB/s 933626 | TH | 可用 | 1.471 | 1.876 / 1.467 / 1.471 | 5/5 | 781 | 1313 | — | longyang1233/clash、Ruk1ng001/clash |
| 美国 1-3MB/s 040940 | US | 可用 | 2.338 | 2.338 / 2.245 / 2.404 | 5/5 | 1079 | 1047 | 视频优先、美国优选 | Surfboardv2ray/tg、Barabama/merged.txt、farshid78/all、MohammadBahemmat/all、Telegram/v2raynpvtconfig、Telegram/ex_proxies、Telegram/proxy_online_net、0xRadikal/Free-v2ray-Configs、looomix/Node-Configs/main/configs/clash/config.yaml、rekt0ro/ProxyRift/main/subscriptions/all.txt、sakha1370/OpenRay、Diversan313/apex-parser |
| 美国 1-3MB/s b4fbd6 | US | 可用 | 1.939 | 1.829 / 1.947 / 1.939 | 5/5 | 1031 | 1015 | 美国优选 | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 1-3MB/s daa6ad | US | 可用 | 1.918 | 1.778 / 1.918 / 2.179 | 5/5 | 1172 | 1156 | 美国优选 | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 美国 1-3MB/s 514305 | US | 可用 | 1.103 | 1.293 / 1.103 / 0.973 | 5/5 | 1203 | 1125 | — | 0xRadikal/Free-v2ray-Configs、rekt0ro/ProxyRift/main/subscriptions/light.txt、Diversan313/apex-parser |
| 美国 1-3MB/s fcb9f6 | US | 可用 | 1.407 | 1.407 / 0.805 / 1.446 | 5/5 | 1187 | 1110 | — | 上代复测 |
| 美国 1-3MB/s 5ce3a1 | US | 可用 | 2.016 | 1.962 / 2.016 / 2.143 | 5/5 | 1188 | 1311 | 美国优选 | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 1-3MB/s ef7a22 | US | 可用 | 1.784 | 1.778 / 1.784 / 1.790 | 5/5 | 1312 | 1250 | 美国优选 | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 <1MB/s 522448 | US | 可用 | 0.908 | 0.908 / 0.776 / 0.936 | 5/5 | 1984 | 1280 | — | 上代复测、Barabama/merged、Ruk1ng001/clash、discovered:lemonnova/free-clash-nodes |
| 美国 <1MB/s 5315ec | US | 可用 | 0.950 | 0.765 / 0.985 / 0.950 | 5/5 | 1484 | 2202 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、snakem982/source、discovered:lemonnova/free-clash-nodes |
| 美国 <1MB/s fdb177 | US | 可用 | 0.968 | 0.959 / 0.968 / 0.968 | 5/5 | 2062 | 2266 | — | 上代复测、Barabama/merged、Ruk1ng001/clash、discovered:lemonnova/free-clash-nodes |

## 淘汰统计

{"google_precheck_failed": 245, "download_connection_failed": 3, "slow_or_download_unstable": 28, "google_unreachable": 3, "download_source_unavailable": 2, "invalid_config": 18, "prescreen_unavailable": 1, "prescreen_skipped_dead_endpoint": 8968, "prescreen_failed": 12415, "connection_or_region_failed": 41, "exit_in_excluded_region": 1}

下载测试累计读取 2219564700 字节。
URI 保守导出 9 个，无法无损表达 64 个；完整节点以 YAML 为准。
其中 v2rayN 可导入 9 个（亚洲 0 个）；http 类节点 v2rayN 不支持该协议，只保留在 YAML 中。
本轮按出口地区排除 0 个（排除地区：CN）。
