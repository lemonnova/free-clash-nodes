# 当日节点测试结果

完整测速开始于 2026-12-27T19:40:01+08:00（北京时间）。
完整测速完成于 2026-12-27T21:29:44+08:00。
速度为三轮含失败零值的中位下行；HTTPS 耗时包含连接和读取，不是 Ping。
来源一栏列出抓到该节点的公开订阅仓库；完整链接见 [SOURCES.md](SOURCES.md)。

谷歌一栏记录经对应节点访问 Google 的结果。仅发布连通检查通过的节点。

同一实测出口保留一条。去重前 65 条，合并 0 条，最终 65 条。缺少出口证据时不合并。
公开报告用 `exit_group` 标记同一轮实测中的相同出口。不同轮次的编号各自独立。

四个手动优选组都要求双目标连接 5/5、谷歌检查通过，且三轮下载均达标。网页优先要求 HTTPS 中位耗时、谷歌响应都不超过 1 秒，每轮至少 0.5 MB/s。视频优先要求两项耗时都不超过 1.5 秒，每轮至少 2 MB/s。亚洲优选取港、日、新、韩、台、澳，两项耗时都不超过 1.5 秒，每轮至少 0.5 MB/s。美国优选只看实测美国出口，两项耗时都不超过 1.5 秒，每轮至少 1 MB/s，优先稳定的高速线路。各优选组内同一已知出口只取一条。没有符合条件的节点时隐藏该组。这些结果只反映检测时的网络表现，视频平台和 AI 服务可用性需另行确认。

| 节点 | 实测地区 | 谷歌 | 中位 MB/s | 三轮 MB/s | 连接成功 | HTTPS ms | 谷歌 ms | 优选组 | 来源 |
|---|---|---|---:|---|---:|---:|---:|---|---|
| 新加坡 1-3MB/s 28675e | SG | 可用 | 1.058 | 1.058 / 0.903 / 1.151 | 5/5 | 2000 | 2172 | — | ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 0b994a | SG | 可用 | 1.158 | 1.135 / 1.174 / 1.158 | 5/5 | 2375 | 2344 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 2881ac | SG | 可用 | 1.151 | 1.156 / 1.096 / 1.151 | 5/5 | 2407 | 2344 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 0d1a93 | SG | 可用 | 1.096 | 1.191 / 1.085 / 1.096 | 5/5 | 2407 | 2452 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 28ff68 | SG | 可用 | 1.062 | 1.062 / 1.062 / 1.125 | 5/5 | 2375 | 2358 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 331a11 | SG | 可用 | 1.103 | 1.103 / 1.261 / 0.938 | 5/5 | 2344 | 2358 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 8846f9 | SG | 可用 | 1.032 | 1.032 / 1.202 / 0.924 | 5/5 | 2360 | 2311 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 53164c | SG | 可用 | 0.821 | 0.821 / 1.228 / 0.689 | 5/5 | 2437 | 2406 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 4694af | SG | 可用 | 0.881 | 1.156 / 0.520 / 0.881 | 5/5 | 2313 | 2375 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s e25a1b | SG | 可用 | 1.047 | 1.056 / 1.047 / 0.817 | 5/5 | 2547 | 2405 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s e6f1f4 | SG | 可用 | 1.130 | 1.130 / 1.194 / 0.701 | 5/5 | 2859 | 2327 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s d59570 | SG | 可用 | 0.998 | 1.113 / 0.919 / 0.998 | 4/5 | 2484.0 | 2452 | — | ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 2d12c7 | SG | 可用 | 0.866 | 0.866 / 0.754 / 1.130 | 4/5 | 2398.0 | 2375 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 <1MB/s 0e702e | SG | 可用 | 0.789 | 0.124 / 1.000 / 0.789 | 5/5 | 2406 | 2469 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 0dd74f | SG | 可用 | 1.188 | 1.188 / 0.000 / 1.213 | 5/5 | 2359 | 2344 | — | ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 新加坡 1-3MB/s 23de07 | SG | 可用 | 1.140 | 1.222 / 0.000 / 1.140 | 5/5 | 2390 | 2266 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 比利时 1-3MB/s f8a2e7 | BE | 可用 | 2.048 | 2.328 / 2.048 / 2.024 | 5/5 | 1219 | 1233 | 视频优先 | MohammadBahemmat/all |
| 巴西 1-3MB/s 6c32b9 | BR | 可用 | 1.571 | 1.143 / 1.571 / 1.595 | 5/5 | 1109 | 1141 | — | Barabama/merged、ermaozi/get_subscribe、ermaozi/v2ray、node-sub-zixf、farshid78/all、snakem982/source、MohammadBahemmat/all、mahdibland/merged、Telegram/vpnine1 |
| 巴西 1-3MB/s 0f2adb | BR | 可用 | 1.341 | 1.571 / 1.043 / 1.341 | 5/5 | 1156 | 1172 | — | farshid78/all、MohammadBahemmat/all |
| 巴西 1-3MB/s f28340 | BR | 可用 | 1.099 | 1.261 / 1.099 / 0.240 | 5/5 | 1829 | 1890 | — | 上代复测 |
| 加拿大 1-3MB/s a6a825 | CA | 可用 | 2.509 | 2.359 / 2.599 / 2.509 | 5/5 | 1516 | 1390 | — | MohammadBahemmat/all、Telegram/ShareCentrePro |
| 德国 1-3MB/s 1afcbb | DE | 可用 | 2.255 | 2.255 / 2.680 / 2.217 | 5/5 | 797 | 890 | 网页优先、视频优先 | snakem982/source、MohammadBahemmat/all、Telegram/vpnine1 |
| 德国 1-3MB/s b10443 | DE | 可用 | 1.310 | 1.310 / 1.910 / 0.994 | 5/5 | 922 | 827 | 网页优先 | MohammadBahemmat/all |
| 德国 1-3MB/s de2fa1 | DE | 可用 | 2.404 | 2.107 / 2.510 / 2.404 | 5/5 | 1156 | 1156 | 视频优先 | 上代复测、peasoft/NoMoreWalls、Barabama/merged、ermaozi/get_subscribe、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、ermaozi/v2ray、peasoft/raw.txt、roosterkid/vless、zhangkai/passcro、node-sub-zixf、Barabama/merged.txt、farshid78/all、snakem982/source、MohammadBahemmat/all、go4sharing/sub |
| 德国 1-3MB/s 61aee7 | DE | 可用 | 1.153 | 0.986 / 1.153 / 1.422 | 5/5 | 1188 | 1016 | — | 上代复测 |
| 德国 1-3MB/s ac79fd | DE | 可用 | 1.542 | 1.784 / 1.542 / 1.510 | 5/5 | 1484 | 1327 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 德国 1-3MB/s 19de6e | DE | 可用 | 2.099 | 0.393 / 2.099 / 2.348 | 5/5 | 1016 | 921 | — | MohammadBahemmat/all、Telegram/vpnine1、Telegram/soskeynet |
| 德国 1-3MB/s 28846a | DE | 可用 | 2.560 | 0.318 / 3.281 / 2.560 | 5/5 | 1594 | 4218 | — | farshid78/all |
| 德国 1-3MB/s fe4b52 | DE | 可用 | 1.283 | 1.283 / 0.000 / 1.373 | 5/5 | 1062 | 4516 | — | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、node-sub-zixf、farshid78/all、snakem982/source、Alirewa/config、MohammadBahemmat/all、mahdibland/merged |
| 爱沙尼亚 1-3MB/s 37fd93 | EE | 可用 | 1.538 | 1.590 / 1.538 / 1.270 | 5/5 | 1125 | 1125 | — | Barabama/merged、ermaozi/get_subscribe、ermaozi/v2ray、node-sub-zixf、snakem982/source |
| 法国 1-3MB/s 67b649 | FR | 可用 | 1.580 | 1.580 / 0.042 / 1.600 | 5/5 | 1250 | 3203 | — | Ruk1ng001/clash |
| 英国 1-3MB/s 641d95 | GB | 可用 | 1.542 | 1.542 / 1.662 / 1.459 | 5/5 | 1500 | 1452 | — | 上代复测 |
| 英国 1-3MB/s eea57d | GB | 可用 | 1.862 | 1.842 / 1.889 / 1.862 | 5/5 | 1563 | 2125 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 以色列 1-3MB/s b92f39 | IL | 可用 | 1.446 | 1.446 / 1.012 / 1.510 | 5/5 | 1609 | 1625 | — | 上代复测 |
| 哈萨克斯坦 1-3MB/s 10c40d | KZ | 可用 | 1.706 | 1.706 / 0.112 / 1.724 | 5/5 | 1609 | 1609 | — | MohammadBahemmat/all |
| 墨西哥 1-3MB/s 7c151e | MX | 可用 | 2.143 | 1.925 / 2.143 / 2.179 | 5/5 | 1015 | 1077 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ALIILAPRO/v2ray、ermaozi/v2ray、roosterkid/vless、zhangkai/passcro、node-sub-zixf、Barabama/merged.txt、farshid78/all、snakem982/source、MohammadBahemmat/all |
| 尼日利亚 1-3MB/s 365e68 | NG | 可用 | 1.662 | 1.662 / 1.712 / 1.542 | 5/5 | 1390 | 1233 | — | peasoft/NoMoreWalls、peasoft/raw.txt、node-sub-zixf、farshid78/all、MohammadBahemmat/all、mahdibland/merged、Telegram/vpnine1、Telegram/soskeynet |
| 荷兰 1-3MB/s ac5f34 | NL | 可用 | 2.416 | 2.416 / 1.772 / 2.438 | 5/5 | 1000 | 1000 | 网页优先 | Barabama/merged、cgp/list.txt、Surfboardv2ray/tg、peasoft/raw.txt、node-sub-zixf、farshid78/all、MohammadBahemmat/all |
| 荷兰 1-3MB/s 588d51 | NL | 可用 | 1.790 | 1.520 / 1.803 / 1.790 | 5/5 | 1422 | 1500 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s 927e73 | NL | 可用 | 1.542 | 1.759 / 1.028 / 1.542 | 5/5 | 1438 | 1452 | — | 上代复测 |
| 荷兰 1-3MB/s 9521c2 | NL | 可用 | 1.326 | 1.326 / 1.493 / 0.825 | 5/5 | 1422 | 1438 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 71cff6 | NL | 可用 | 1.910 | 1.910 / 1.580 / 2.151 | 5/5 | 1563 | 1702 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s 117e7e | NL | 可用 | 1.862 | 2.133 / 1.277 / 1.862 | 5/5 | 1687 | 1656 | — | ermaozi/get_subscribe、mahdibland/merged |
| 荷兰 1-3MB/s 0b85c0 | NL | 可用 | 1.277 | 1.399 / 1.277 / 1.069 | 5/5 | 1578 | 1608 | — | 上代复测 |
| 荷兰 1-3MB/s 771b97 | NL | 可用 | 1.651 | 1.690 / 1.636 / 1.651 | 5/5 | 1422 | 1827 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 3930a7 | NL | 可用 | 1.166 | 1.488 / 1.166 / 0.449 | 5/5 | 1656 | 1422 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s 24fc3c | NL | 可用 | 1.286 | 1.286 / 1.497 / 0.123 | 5/5 | 1703 | 1422 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s baf84e | NL | 可用 | 1.566 | 0.122 / 1.651 / 1.566 | 5/5 | 1421 | 1609 | — | 上代复测、Ruk1ng001/clash |
| 荷兰 1-3MB/s e23b21 | NL | 可用 | 1.076 | 1.076 / 1.362 / 0.000 | 5/5 | 1671 | 1453 | — | 上代复测、Ruk1ng001/clash |
| 波兰 1-3MB/s d12654 | PL | 可用 | 1.571 | 1.571 / 1.932 / 1.538 | 5/5 | 1297 | 1406 | — | ermaozi/get_subscribe、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、snakem982/source |
| 罗马尼亚 1-3MB/s 693ea8 | RO | 可用 | 2.064 | 2.064 / 2.064 / 2.024 | 5/5 | 1468 | 1437 | 视频优先 | 上代复测 |
| 罗马尼亚 1-3MB/s 046224 | RO | 可用 | 1.869 | 1.724 / 1.869 / 2.348 | 5/5 | 1453 | 1358 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s fd0c53 | RO | 可用 | 1.657 | 1.657 / 1.939 / 0.729 | 5/5 | 1500 | 1250 | — | Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 2dabf2 | RO | 可用 | 1.903 | 2.179 / 1.296 / 1.903 | 5/5 | 1469 | 2155 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 7139ea | RO | 可用 | 2.024 | 2.024 / 2.056 / 1.605 | 5/5 | 1422 | 2968 | — | 上代复测、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 罗马尼亚 1-3MB/s 204edc | RO | 可用 | 1.106 | 0.000 / 2.486 / 1.106 | 5/5 | 1531 | 1609 | — | 上代复测、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 美国 1-3MB/s daa6ad | US | 可用 | 1.910 | 1.910 / 1.842 / 2.064 | 5/5 | 1156 | 1172 | 美国优选 | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 1-3MB/s e3bc1e | US | 可用 | 1.822 | 1.822 / 1.748 / 2.016 | 5/5 | 1063 | 1078 | 美国优选 | 上代复测、Barabama/merged、ermaozi/get_subscribe、zhangkai/passcro |
| 美国 1-3MB/s 6d6f02 | US | 可用 | 1.701 | 1.237 / 1.701 / 1.970 | 5/5 | 1078 | 1046 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 0d2d7a | US | 可用 | 1.816 | 1.816 / 1.848 / 1.036 | 5/5 | 1047 | 1030 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s b9d832 | US | 可用 | 2.753 | 2.798 / 1.809 / 2.753 | 5/5 | 1047 | 1438 | 美国优选 | Barabama/merged、cgp/list.txt、Barabama/merged.txt、MohammadBahemmat/all、Telegram/proxy_online_net |
| 美国 <1MB/s 12da87 | US | 可用 | 0.618 | 0.203 / 0.618 / 0.795 | 5/5 | 984 | 813 | — | farshid78/all |
| 美国 1-3MB/s c9b0bd | US | 可用 | 2.116 | 0.000 / 2.498 / 2.116 | 5/5 | 859 | 875 | — | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ALIILAPRO/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、farshid78/all、MohammadBahemmat/all、Telegram/vpnine1、Telegram/soskeynet |
| 美国 1-3MB/s 30a49f | US | 可用 | 1.595 | 1.595 / 1.753 / 0.436 | 5/5 | 1078 | 1125 | — | Barabama/merged、ermaozi/get_subscribe、zhangkai/passcro |
| 美国 1-3MB/s 3c61ff | US | 可用 | 2.073 | 2.073 / 0.164 / 2.266 | 5/5 | 1234 | 1375 | — | MohammadBahemmat/all |

## 淘汰统计

{"google_unreachable": 72, "download_connection_failed": 12, "slow_or_download_unstable": 33, "download_source_unavailable": 2, "final_recheck_failed": 3, "runtime_untested": 199, "invalid_config": 68, "prescreen_unavailable": 2, "prescreen_skipped_dead_endpoint": 6835, "prescreen_failed": 11911, "exit_in_excluded_region": 4, "connection_or_region_failed": 39}

下载测试累计读取 3347313601 字节。
URI 保守导出 10 个，无法无损表达 55 个；完整节点以 YAML 为准。
其中 v2rayN 可导入 10 个（亚洲 0 个）；http 类节点 v2rayN 不支持该协议，只保留在 YAML 中。
本轮按出口地区排除 0 个（排除地区：CN）。
