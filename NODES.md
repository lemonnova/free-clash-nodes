# 当日节点测试结果

检测时间：2026-12-08T18:26:07+08:00（北京时间）。
速度为三轮含失败零值的中位下行；HTTPS 耗时包含连接和读取，不是 Ping。
来源一栏列出抓到该节点的公开订阅仓库；完整链接见 [SOURCES.md](SOURCES.md)。

| 节点 | 实测地区 | 中位 MB/s | 三轮 MB/s | 连接成功 | HTTPS ms | 来源 |
|---|---|---:|---|---:|---:|---|
| 香港 1.68MB/s 20d737 | HK | 1.679 | 0.744 / 1.977 / 1.679 | 5/5 | 234 | ermaozi/get_subscribe |
| 日本 2.65MB/s 2e9ac4 | JP | 2.653 | 2.653 / 2.723 / 2.613 | 5/5 | 1000 | longyang1233/clash、上代复测 |
| 日本 2.60MB/s 2da025 | JP | 2.599 | 2.599 / 2.392 / 2.681 | 5/5 | 1015 | ermaozi/get_subscribe、longyang1233/clash、上代复测 |
| 日本 2.57MB/s 22ea64 | JP | 2.572 | 2.572 / 2.048 / 2.639 | 5/5 | 1000 | longyang1233/clash、上代复测 |
| 日本 2.55MB/s 5df748 | JP | 2.547 | 2.485 / 2.547 / 2.560 | 5/5 | 1031 | longyang1233/clash、ermaozi/get_subscribe、上代复测 |
| 日本 1.12MB/s 773dd5 | JP | 1.115 | 0.961 / 1.115 / 2.169 | 5/5 | 172 | ermaozi/get_subscribe |
| 新加坡 4.06MB/s f495cc | SG | 4.063 | 4.063 / 3.939 / 4.452 | 5/5 | 1015 | ermaozi/get_subscribe |
| 新加坡 1.04MB/s 76317e | SG | 1.045 | 0.866 / 1.089 / 1.045 | 5/5 | 2422 | 上代复测 |
| 台湾 3.97MB/s 4ecc52 | TW | 3.970 | 2.547 / 3.970 / 5.952 | 5/5 | 437 | Barabama/merged、ermaozi/get_subscribe |
| 台湾 1.52MB/s c2d3df | TW | 1.519 | 1.287 / 1.519 / 2.738 | 5/5 | 234 | ermaozi/get_subscribe、上代复测 |
| 台湾 0.68MB/s 9e668f | TW | 0.680 | 0.680 / 0.646 / 1.219 | 5/5 | 484 | Barabama/merged、Barabama/datiya、ripaojiedian/clash、ermaozi/get_subscribe |
| 德国 1.97MB/s 0362f7 | DE | 1.969 | 0.875 / 2.236 / 1.969 | 5/5 | 641 | Barabama/merged、Barabama/datiya、ripaojiedian/clash、ermaozi/get_subscribe、上代复测 |
| 德国 0.72MB/s 9f46c6 | DE | 0.716 | 0.694 / 1.101 / 0.716 | 5/5 | 750 | Barabama/merged.txt |
| 法国 3.14MB/s 1fb743 | FR | 3.141 | 0.773 / 3.908 / 3.141 | 5/5 | 782 | ermaozi/v2ray、Barabama/merged.txt |
| 法国 1.33MB/s 463309 | FR | 1.327 | 1.216 / 1.327 / 1.684 | 5/5 | 766 | Barabama/merged.txt |
| 克罗地亚 7.53MB/s 735fb9 | HR | 7.526 | 2.217 / 7.641 / 7.526 | 5/5 | 672 | cgp/list.txt、peasoft/raw.txt、上代复测 |
| 荷兰 1.01MB/s 0a4ce4 | NL | 1.012 | 0.953 / 1.012 / 1.228 | 5/5 | 765 | cgp/list.txt、Surfboardv2ray/tg、peasoft/raw.txt、node-sub-zixf、上代复测 |
| 荷兰 0.99MB/s cfc3d1 | NL | 0.994 | 0.994 / 1.962 / 0.776 | 5/5 | 812 | cgp/list.txt、Surfboardv2ray/tg、ermaozi/v2ray、peasoft/raw.txt、Pawdroid/sub |
| 俄罗斯 7.64MB/s 23e77e | RU | 7.641 | 2.179 / 7.882 / 7.641 | 5/5 | 703 | ermaozi/get_subscribe、上代复测 |
| 泰国 4.74MB/s 618051 | TH | 4.739 | 4.739 / 4.972 / 4.452 | 5/5 | 703 | longyang1233/clash、Ruk1ng001/clash、上代复测 |
| 泰国 4.70MB/s 67a05f | TH | 4.698 | 4.698 / 4.657 / 4.739 | 5/5 | 672 | ermaozi/get_subscribe、longyang1233/clash、上代复测 |
| 越南 4.06MB/s 3653ef | VN | 4.063 | 4.063 / 3.325 / 4.785 | 5/5 | 703 | longyang1233/clash、上代复测 |
| 越南 3.88MB/s e30c86 | VN | 3.880 | 3.880 / 3.939 / 3.765 | 5/5 | 672 | longyang1233/clash、上代复测 |
| 越南 3.82MB/s fcc3c5 | VN | 3.820 | 3.820 / 4.065 / 3.765 | 5/5 | 704 | Ruk1ng001/clash、longyang1233/clash、上代复测 |

## 淘汰统计

{"slow_or_download_unstable": 22, "runtime_untested": 19, "budget_or_runtime_untested": 213, "invalid_config": 12, "prescreen_failed_twice": 14316, "connection_or_region_failed": 44}

下载测试累计读取 1069640357 字节。
URI 保守导出 20 个，无法无损表达 4 个；完整节点以 YAML 为准。
其中 v2rayN 可导入 20 个（亚洲 7 个）；http 类节点 v2rayN 不支持该协议，只保留在 YAML 中。
本轮按出口地区排除 0 个（排除地区：CN）。
