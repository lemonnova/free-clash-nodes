# 当日节点测试结果

检测时间：2026-12-20T07:30:02+08:00（北京时间）。
Google 复核完成时间为 2026-12-20T14:02:38+08:00。下载速度和出口地区沿用原测量结果。
速度为三轮含失败零值的中位下行；HTTPS 耗时包含连接和读取，不是 Ping。
来源一栏列出抓到该节点的公开订阅仓库；完整链接见 [SOURCES.md](SOURCES.md)。

谷歌一栏记录经对应节点访问 Google 的结果。仅发布连通检查通过的节点。

同一实测出口保留一条。去重前 218 条，合并 0 条，最终 218 条。缺少出口证据时不合并。

四个手动优选组都要求双目标连接 5/5、谷歌检查通过，且三轮下载均达标。网页优先要求 HTTPS 中位耗时、谷歌响应都不超过 1 秒，每轮至少 0.5 MB/s。视频优先要求两项耗时都不超过 1.5 秒，每轮至少 2 MB/s。亚洲优选取港、日、新、韩、台、澳，两项耗时都不超过 1.5 秒，每轮至少 0.5 MB/s。美国优选只看实测美国出口，两项耗时都不超过 1.5 秒，每轮至少 1 MB/s，优先稳定的高速线路。各优选组内同一已知出口只取一条。没有符合条件的节点时隐藏该组。这些结果只反映检测时的网络表现，视频平台和 AI 服务可用性需另行确认。

| 节点 | 实测地区 | 谷歌 | 中位 MB/s | 三轮 MB/s | 连接成功 | HTTPS ms | 谷歌 ms | 优选组 | 来源 |
|---|---|---|---:|---|---:|---:|---:|---|---|
| 香港 10+MB/s a2d62b | HK | 可用 | 14.625 | 7.526 / 20.513 / 14.625 | 5/5 | 140 | 297 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged、Barabama/cfmem、ermaozi01/clash、Ruk1ng001/clash |
| 香港 10+MB/s 26505a | HK | 可用 | 11.127 | 7.421 / 11.127 / 18.957 | 5/5 | 110 | 422 | 网页优先、视频优先、亚洲优选 | Barabama/merged、Barabama/cfmem、ermaozi01/clash |
| 香港 6-10MB/s 9deaae | HK | 可用 | 8.979 | 6.920 / 8.979 / 9.143 | 5/5 | 110 | 297 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged、Barabama/datiya、ripaojiedian/clash、ermaozi/get_subscribe |
| 新加坡 1-3MB/s a11797 | SG | 可用 | 2.959 | 2.814 / 2.959 / 3.066 | 5/5 | 672 | 672 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 新加坡 6-10MB/s df9b4b | SG | 可用 | 6.245 | 2.695 / 6.478 / 6.245 | 5/5 | 547 | 467 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 1-3MB/s 34cd06 | SG | 可用 | 2.798 | 2.485 / 2.860 / 2.798 | 5/5 | 672 | 640 | 网页优先、视频优先、亚洲优选 | 上代复测、peasoft/NoMoreWalls、mahdibland/Eternity、Barabama/merged、ermaozi/get_subscribe、free18/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、snakem982/source、mahdibland/merged |
| 新加坡 1-3MB/s 37d604 | SG | 可用 | 1.454 | 1.454 / 1.274 / 1.510 | 5/5 | 1968 | 2000 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 1-3MB/s 53164c | SG | 可用 | 1.138 | 1.076 / 1.172 / 1.138 | 5/5 | 2344 | 2422 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 1-3MB/s a705cd | SG | 可用 | 1.228 | 1.008 / 1.228 / 1.391 | 5/5 | 2390 | 2437 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 1-3MB/s 76317e | SG | 可用 | 1.205 | 1.000 / 1.283 / 1.205 | 5/5 | 2453 | 2391 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 1-3MB/s e6fd57 | SG | 可用 | 1.194 | 1.194 / 1.246 / 1.174 | 5/5 | 2516 | 2390 | — | 上代复测、Barabama/merged |
| 新加坡 1-3MB/s 0b994a | SG | 可用 | 1.133 | 1.290 / 1.133 / 1.018 | 5/5 | 2375 | 2547 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 1-3MB/s e6f1f4 | SG | 可用 | 1.208 | 1.208 / 1.270 / 1.158 | 5/5 | 2453 | 2890 | — | 上代复测、Barabama/merged |
| 台湾 6-10MB/s 9e668f | TW | 可用 | 9.143 | 8.000 / 9.143 / 13.115 | 5/5 | 156 | 342 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged、Barabama/datiya、ripaojiedian/clash、ermaozi/get_subscribe、Ruk1ng001/clash |
| 台湾 3-6MB/s 909a8d | TW | 可用 | 3.939 | 3.939 / 4.267 / 3.683 | 5/5 | 421 | 453 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged |
| 澳大利亚 1-3MB/s b4fc03 | AU | 可用 | 1.510 | 1.510 / 1.542 / 1.403 | 5/5 | 782 | 875 | 网页优先 | 上代复测 |
| 澳大利亚 1-3MB/s c91c85 | AU | 可用 | 1.636 | 1.615 / 1.868 / 1.636 | 5/5 | 1062 | 1125 | — | 上代复测、Barabama/merged、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 比利时 1-3MB/s deeb5b | BE | 可用 | 2.152 | 2.152 / 2.450 / 2.124 | 5/5 | 813 | 780 | 网页优先、视频优先 | 上代复测、Barabama/merged、free18/v2ray、Surfboardv2ray/tg、Barabama/merged.txt、farshid78/all、mahdibland/merged |
| 比利时 1-3MB/s e0ec69 | BE | 可用 | 2.217 | 2.560 / 2.089 / 2.217 | 5/5 | 906 | 921 | 网页优先、视频优先 | 上代复测、Barabama/merged、free18/v2ray、cgp/list.yml、cgp/list.txt、Barabama/merged.txt、farshid78/all |
| 比利时 1-3MB/s 5690ef | BE | 可用 | 2.116 | 2.000 / 2.116 / 2.450 | 5/5 | 891 | 920 | 网页优先、视频优先 | 上代复测、Barabama/merged、free18/v2ray、Surfboardv2ray/tg、Barabama/merged.txt、Pawdroid/sub、farshid78/all |
| 比利时 1-3MB/s ba43ba | BE | 可用 | 2.286 | 2.360 / 2.056 / 2.286 | 5/5 | 1188 | 1172 | 视频优先 | 上代复测、Barabama/merged、ALIILAPRO/v2ray、Barabama/merged.txt、farshid78/all |
| 比利时 1-3MB/s 402ee9 | BE | 可用 | 2.099 | 2.143 / 2.099 / 2.048 | 5/5 | 1188 | 1203 | 视频优先 | ermaozi/get_subscribe、ALIILAPRO/v2ray、ermaozi/v2ray、node-sub-zixf、farshid78/all |
| 比利时 1-3MB/s 4a0f97 | BE | 可用 | 2.124 | 2.124 / 2.016 / 2.160 | 5/5 | 1219 | 1437 | 视频优先 | 上代复测 |
| 加拿大 1-3MB/s 14341e | CA | 可用 | 2.276 | 2.276 / 2.179 / 2.306 | 5/5 | 766 | 750 | 网页优先、视频优先 | 上代复测、mahdibland/Eternity、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、node-sub-zixf、Barabama/merged.txt、farshid78/all、mahdibland/merged |
| 加拿大 1-3MB/s 95e183 | CA | 可用 | 2.370 | 2.370 / 2.099 / 2.392 | 5/5 | 812 | 782 | 网页优先、视频优先 | 上代复测、mahdibland/Eternity、Barabama/merged、free18/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all、mahdibland/merged |
| 加拿大 1-3MB/s 878d49 | CA | 可用 | 2.246 | 2.072 / 2.246 / 2.286 | 5/5 | 766 | 797 | 网页优先、视频优先 | 上代复测、free18/v2ray、mfuu/sub.yaml、mfuu/sub、node-sub-zixf、farshid78/all |
| 加拿大 1-3MB/s d8e503 | CA | 可用 | 1.932 | 1.969 / 1.876 / 1.932 | 5/5 | 1000 | 984 | 网页优先 | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、ALIILAPRO/v2ray、Barabama/merged.txt、farshid78/all |
| 加拿大 1-3MB/s 50c4a4 | CA | 可用 | 1.855 | 1.947 / 1.778 / 1.855 | 5/5 | 781 | 795 | 网页优先 | 上代复测、peasoft/NoMoreWalls、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、snakem982/source、MohammadBahemmat/all、mahdibland/merged |
| 加拿大 1-3MB/s f1aec6 | CA | 可用 | 2.090 | 2.090 / 2.226 / 1.730 | 5/5 | 781 | 812 | 网页优先 | 上代复测、Barabama/merged、free18/v2ray、Barabama/merged.txt、farshid78/all、MohammadBahemmat/all |
| 加拿大 1-3MB/s 570d0d | CA | 可用 | 1.889 | 1.684 / 1.889 / 2.107 | 5/5 | 766 | 782 | 网页优先 | 上代复测、peasoft/NoMoreWalls、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、snakem982/source、mahdibland/merged |
| 加拿大 1-3MB/s 014351 | CA | 可用 | 2.098 | 1.552 / 2.098 / 2.392 | 5/5 | 765 | 812 | 网页优先 | 上代复测、mfuu/sub.yaml、mfuu/sub、node-sub-zixf |
| 加拿大 1-3MB/s ea7e42 | CA | 可用 | 1.620 | 1.426 / 1.620 / 2.197 | 5/5 | 781 | 812 | 网页优先 | 上代复测、peasoft/NoMoreWalls、mahdibland/Eternity、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、mahdibland/merged |
| 加拿大 1-3MB/s c1e98b | CA | 可用 | 2.125 | 2.125 / 2.169 / 1.754 | 5/5 | 1015 | 1030 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ALIILAPRO/v2ray、roosterkid/vless、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 加拿大 1-3MB/s 1e1884 | CA | 可用 | 1.917 | 2.236 / 1.730 / 1.917 | 5/5 | 1031 | 1077 | — | 上代复测、ALIILAPRO/v2ray、farshid78/all |
| 加拿大 1-3MB/s cd4d7c | CA | 可用 | 1.809 | 1.730 / 1.809 / 1.918 | 5/5 | 1016 | 1031 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 加拿大 1-3MB/s fe58a0 | CA | 可用 | 1.855 | 1.712 / 1.855 / 2.226 | 5/5 | 1031 | 1046 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 加拿大 1-3MB/s 6a7cef | CA | 可用 | 1.868 | 1.706 / 1.932 / 1.868 | 5/5 | 1015 | 1015 | — | 上代复测、peasoft/NoMoreWalls、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ALIILAPRO/v2ray、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、snakem982/source |
| 加拿大 1-3MB/s 9a08f6 | CA | 可用 | 1.712 | 1.690 / 2.090 / 1.712 | 5/5 | 1032 | 1015 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 加拿大 1-3MB/s c81f59 | CA | 可用 | 1.939 | 1.684 / 2.306 / 1.939 | 5/5 | 1015 | 1046 | — | 上代复测、Barabama/merged、Barabama/cfmem、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 加拿大 1-3MB/s e22415 | CA | 可用 | 1.718 | 1.718 / 1.679 / 1.977 | 5/5 | 1015 | 1015 | — | 上代复测、Barabama/merged、Barabama/cfmem、ts-sf/fly、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、ts-sf/v2、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 加拿大 1-3MB/s 639be8 | CA | 可用 | 1.712 | 1.712 / 2.048 / 1.679 | 5/5 | 1016 | 1030 | — | 上代复测、Barabama/merged、free18/v2ray、ALIILAPRO/v2ray、Barabama/merged.txt、farshid78/all |
| 加拿大 1-3MB/s 3f177b | CA | 可用 | 1.718 | 1.718 / 1.657 / 2.072 | 5/5 | 1032 | 1047 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、Pawdroid/sub、farshid78/all |
| 加拿大 1-3MB/s 218d71 | CA | 可用 | 1.869 | 1.636 / 1.869 / 1.875 | 5/5 | 1031 | 1000 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、roosterkid/vless、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 加拿大 1-3MB/s aedcae | CA | 可用 | 1.641 | 1.911 / 1.641 / 1.636 | 5/5 | 1015 | 1061 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 加拿大 1-3MB/s 5af8d5 | CA | 可用 | 1.724 | 1.620 / 1.889 / 1.724 | 5/5 | 1016 | 1047 | — | 上代复测、Barabama/merged、Barabama/cfmem、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 加拿大 1-3MB/s d997eb | CA | 可用 | 1.718 | 1.718 / 1.585 / 1.724 | 5/5 | 1016 | 1015 | — | 上代复测、Barabama/merged、Barabama/cfmem、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、Pawdroid/sub、farshid78/all |
| 加拿大 1-3MB/s 82cebb | CA | 可用 | 1.600 | 2.024 / 1.600 / 1.571 | 5/5 | 1031 | 1094 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、ermaozi/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 加拿大 1-3MB/s 6370db | CA | 可用 | 1.542 | 1.542 / 1.391 / 1.600 | 5/5 | 1000 | 1031 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 加拿大 1-3MB/s 11740e | CA | 可用 | 1.399 | 1.133 / 1.399 / 1.954 | 5/5 | 1000 | 1030 | — | 上代复测、Barabama/merged、free18/v2ray、Surfboardv2ray/tg、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 瑞士 1-3MB/s 0e611c | CH | 可用 | 2.115 | 2.115 / 2.116 / 2.107 | 5/5 | 906 | 905 | 网页优先、视频优先 | farshid78/all |
| 瑞士 1-3MB/s d43d82 | CH | 可用 | 2.485 | 2.485 / 2.509 / 2.090 | 5/5 | 907 | 938 | 网页优先、视频优先 | 上代复测、peasoft/NoMoreWalls、Barabama/merged、ermaozi/get_subscribe、free18/v2ray、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、mahdibland/merged |
| 瑞士 1-3MB/s 7d2329 | CH | 可用 | 2.142 | 2.090 / 2.188 / 2.142 | 5/5 | 937 | 813 | 网页优先、视频优先 | 上代复测、Barabama/merged、free18/v2ray、Surfboardv2ray/tg、Barabama/merged.txt、Pawdroid/sub、farshid78/all |
| 瑞士 1-3MB/s e6000c | CH | 可用 | 2.098 | 2.082 / 2.107 / 2.098 | 5/5 | 890 | 905 | 网页优先、视频优先 | farshid78/all |
| 瑞士 1-3MB/s d030c3 | CH | 可用 | 2.048 | 2.031 / 2.048 / 2.226 | 5/5 | 1062 | 1186 | 视频优先 | ALIILAPRO/v2ray、farshid78/all |
| 瑞士 1-3MB/s f42fa3 | CH | 可用 | 2.048 | 2.307 / 2.048 / 2.024 | 5/5 | 1219 | 1250 | 视频优先 | 上代复测、Barabama/merged、free18/v2ray、ALIILAPRO/v2ray、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 瑞士 1-3MB/s 00b241 | CH | 可用 | 2.000 | 2.000 / 1.939 / 2.198 | 5/5 | 1187 | 1218 | — | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、farshid78/all、snakem982/source |
| 瑞士 1-3MB/s 0fe80c | CH | 可用 | 1.947 | 1.842 / 2.226 / 1.947 | 5/5 | 1188 | 1233 | — | 上代复测、peasoft/NoMoreWalls、ermaozi/get_subscribe、cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、ermaozi/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、farshid78/all、snakem982/source |
| 德国 1-3MB/s 054259 | DE | 可用 | 2.179 | 2.151 / 2.179 / 2.207 | 5/5 | 750 | 750 | 网页优先、视频优先 | 上代复测、peasoft/NoMoreWalls、mahdibland/Eternity、Barabama/merged、ermaozi/get_subscribe、free18/v2ray、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、MohammadBahemmat/all、mahdibland/merged |
| 德国 1-3MB/s cb7bfb | DE | 可用 | 2.599 | 2.236 / 2.639 / 2.599 | 5/5 | 781 | 875 | 网页优先、视频优先 | 上代复测、peasoft/NoMoreWalls、Barabama/merged、ermaozi/get_subscribe、free18/v2ray、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、mahdibland/merged |
| 德国 1-3MB/s d717e9 | DE | 可用 | 2.450 | 2.188 / 2.450 / 2.573 | 5/5 | 875 | 890 | 网页优先、视频优先 | 上代复测、peasoft/NoMoreWalls、mahdibland/Eternity、Barabama/merged、free18/v2ray、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、MohammadBahemmat/all、mahdibland/merged |
| 德国 1-3MB/s 81e46e | DE | 可用 | 2.188 | 2.188 / 2.226 / 2.179 | 5/5 | 766 | 875 | 网页优先、视频优先 | 上代复测、peasoft/NoMoreWalls、mahdibland/Eternity、Barabama/merged、ermaozi/get_subscribe、free18/v2ray、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、mahdibland/merged |
| 德国 1-3MB/s 8407bf | DE | 可用 | 2.198 | 2.198 / 2.207 / 2.169 | 5/5 | 782 | 906 | 网页优先、视频优先 | 上代复测、peasoft/NoMoreWalls、Barabama/merged、free18/v2ray、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、mahdibland/merged |
| 德国 1-3MB/s cea0ec | DE | 可用 | 2.179 | 2.510 / 2.169 / 2.179 | 5/5 | 766 | 875 | 网页优先、视频优先 | 上代复测、mahdibland/Eternity、Barabama/merged、free18/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all、mahdibland/merged |
| 德国 1-3MB/s 603212 | DE | 可用 | 2.170 | 2.485 / 2.170 / 2.160 | 5/5 | 766 | 875 | 网页优先、视频优先 | 上代复测、Barabama/merged、free18/v2ray、Barabama/merged.txt |
| 德国 1-3MB/s a288b0 | DE | 可用 | 2.207 | 2.207 / 2.547 / 2.151 | 5/5 | 875 | 890 | 网页优先、视频优先 | 上代复测、free18/v2ray |
| 德国 1-3MB/s d501f8 | DE | 可用 | 2.160 | 2.535 / 2.151 / 2.160 | 5/5 | 860 | 750 | 网页优先、视频优先 | 上代复测、Barabama/merged、cgp/list.yml、cgp/list.txt、Barabama/merged.txt、farshid78/all |
| 德国 1-3MB/s 97b508 | DE | 可用 | 2.226 | 2.125 / 2.226 / 2.266 | 5/5 | 860 | 890 | 网页优先、视频优先 | 上代复测、Barabama/merged、ermaozi/get_subscribe、free18/v2ray、ermaozi/v2ray、node-sub-zixf、Barabama/merged.txt、mahdibland/merged |
| 德国 1-3MB/s 4c37c2 | DE | 可用 | 2.160 | 2.116 / 2.652 / 2.160 | 5/5 | 843 | 765 | 网页优先、视频优先 | 上代复测、peasoft/NoMoreWalls、Barabama/merged、free18/v2ray、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、snakem982/source、mahdibland/merged |
| 德国 1-3MB/s 1aad00 | DE | 可用 | 2.169 | 2.486 / 2.169 / 2.081 | 5/5 | 875 | 782 | 网页优先、视频优先 | 上代复测、free18/v2ray |
| 德国 1-3MB/s 18c7ed | DE | 可用 | 2.152 | 2.152 / 2.072 / 2.510 | 5/5 | 844 | 859 | 网页优先、视频优先 | 上代复测、peasoft/NoMoreWalls、Barabama/merged、ermaozi/get_subscribe、free18/v2ray、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、snakem982/source、mahdibland/merged |
| 德国 1-3MB/s e9130c | DE | 可用 | 2.125 | 2.151 / 1.430 / 2.125 | 5/5 | 859 | 875 | 网页优先 | 上代复测、mahdibland/Eternity、ermaozi/get_subscribe、free18/v2ray、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ermaozi/v2ray、node-sub-zixf、farshid78/all、mahdibland/merged |
| 德国 1-3MB/s 3f421f | DE | 可用 | 2.133 | 2.090 / 2.133 / 2.404 | 5/5 | 1125 | 1202 | 视频优先 | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ALIILAPRO/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、FreeHarbor/all、FreeHarbor/best、farshid78/all、snakem982/source |
| 德国 1-3MB/s 854952 | DE | 可用 | 2.090 | 2.090 / 2.462 / 2.073 | 5/5 | 1141 | 1170 | 视频优先 | Surfboardv2ray/tg、farshid78/all |
| 德国 1-3MB/s d41524 | DE | 可用 | 2.099 | 2.099 / 2.056 / 2.099 | 5/5 | 1156 | 1155 | 视频优先 | peasoft/NoMoreWalls、Surfboardv2ray/tg、ALIILAPRO/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、farshid78/all、MohammadBahemmat/all |
| 德国 1-3MB/s 1d8024 | DE | 可用 | 2.072 | 2.404 / 2.048 / 2.072 | 5/5 | 1032 | 1140 | 视频优先 | 上代复测、ALIILAPRO/v2ray、farshid78/all |
| 德国 1-3MB/s 09313a | DE | 可用 | 2.090 | 2.024 / 2.090 / 2.392 | 5/5 | 1172 | 1032 | 视频优先 | 上代复测、peasoft/NoMoreWalls、Barabama/merged、Surfboardv2ray/tg、ALIILAPRO/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 德国 1-3MB/s 628680 | DE | 可用 | 2.081 | 2.416 / 2.081 / 2.000 | 5/5 | 1140 | 1016 | 视频优先 | 上代复测、Barabama/merged、ALIILAPRO/v2ray、Barabama/merged.txt、farshid78/all |
| 德国 1-3MB/s eabe41 | DE | 可用 | 2.048 | 1.992 / 2.048 / 2.359 | 5/5 | 1141 | 984 | — | 上代复测、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ALIILAPRO/v2ray、farshid78/all |
| 德国 1-3MB/s 0d020c | DE | 可用 | 1.962 | 1.962 / 1.842 / 1.985 | 5/5 | 1234 | 1234 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 德国 1-3MB/s 61aee7 | DE | 可用 | 1.718 | 1.718 / 2.090 / 1.471 | 5/5 | 1187 | 1202 | — | 上代复测 |
| 德国 1-3MB/s a72af6 | DE | 可用 | 1.646 | 1.701 / 1.646 / 1.358 | 5/5 | 1109 | 969 | — | 上代复测、Surfboardv2ray/tg、farshid78/all、Alirewa/config |
| 德国 1-3MB/s f47cf3 | DE | 可用 | 2.197 | 2.217 / 2.197 / 2.024 | 5/5 | 1156 | 1358 | 视频优先 | 上代复测、free18/v2ray、Surfboardv2ray/tg、FreeHarbor/all、FreeHarbor/best、farshid78/all |
| 德国 1-3MB/s c1e6f2 | DE | 可用 | 1.778 | 1.939 / 1.679 / 1.778 | 5/5 | 1344 | 1375 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 德国 1-3MB/s 0b20fc | DE | 可用 | 1.741 | 1.835 / 1.454 / 1.741 | 5/5 | 1469 | 1467 | — | 上代复测、Barabama/merged |
| 德国 1-3MB/s e8375e | DE | 可用 | 1.006 | 0.618 / 1.020 / 1.006 | 5/5 | 1375 | 1375 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 法国 1-3MB/s 03f798 | FR | 可用 | 1.556 | 1.646 / 1.556 / 1.524 | 5/5 | 1187 | 1016 | — | 上代复测、Ruk1ng001/clash |
| 法国 1-3MB/s ea1d6f | FR | 可用 | 1.566 | 1.510 / 1.566 / 1.668 | 5/5 | 1187 | 1092 | — | 上代复测 |
| 法国 1-3MB/s 092651 | FR | 可用 | 1.615 | 1.822 / 1.615 / 1.538 | 5/5 | 1187 | 1297 | — | 上代复测、Ruk1ng001/clash |
| 法国 1-3MB/s 67b649 | FR | 可用 | 1.600 | 1.538 / 1.600 / 1.662 | 5/5 | 1203 | 1437 | — | 上代复测、Ruk1ng001/clash |
| 法国 <1MB/s ffa7a8 | FR | 可用 | 0.988 | 0.783 / 1.153 / 0.988 | 5/5 | 1344 | 1343 | — | recent_pool_retest |
| 英国 1-3MB/s 6a655e | GB | 可用 | 2.179 | 1.835 / 2.179 / 2.207 | 5/5 | 891 | 907 | 网页优先 | 上代复测、peasoft/NoMoreWalls、mahdibland/Eternity、Barabama/merged、ermaozi/get_subscribe、free18/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、mahdibland/merged |
| 英国 1-3MB/s 641d95 | GB | 可用 | 1.476 | 1.246 / 1.646 / 1.476 | 5/5 | 1469 | 1655 | — | 上代复测 |
| 立陶宛 1-3MB/s 9be41f | LT | 可用 | 1.713 | 1.713 / 1.712 / 1.753 | 5/5 | 1500 | 1515 | — | 上代复测 |
| 墨西哥 1-3MB/s 1e85ee | MX | 可用 | 2.724 | 2.724 / 0.713 / 2.994 | 5/5 | 703 | 717 | 网页优先 | mfuu/sub.yaml、mfuu/sub、node-sub-zixf |
| 墨西哥 1-3MB/s 2cd800 | MX | 可用 | 2.892 | 2.892 / 3.103 / 2.573 | 5/5 | 703 | 765 | 网页优先、视频优先 | peasoft/NoMoreWalls、mahdibland/Eternity、ermaozi/get_subscribe、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、farshid78/all、MohammadBahemmat/all、mahdibland/merged |
| 荷兰 1-3MB/s 63229a | NL | 可用 | 1.580 | 1.454 / 1.917 / 1.580 | 5/5 | 1203 | 1202 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s 5633bf | NL | 可用 | 2.404 | 2.404 / 2.738 / 2.370 | 5/5 | 938 | 1390 | 视频优先 | farshid78/all |
| 荷兰 1-3MB/s 2b4c92 | NL | 可用 | 2.639 | 2.327 / 2.738 / 2.639 | 5/5 | 1453 | 1187 | 视频优先 | Surfboardv2ray/tg |
| 荷兰 1-3MB/s a54afb | NL | 可用 | 1.778 | 1.684 / 1.778 / 2.090 | 5/5 | 1360 | 1343 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s 588d51 | NL | 可用 | 1.566 | 1.542 / 1.566 / 1.809 | 5/5 | 1453 | 1469 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s d468f4 | NL | 可用 | 1.590 | 1.533 / 1.748 / 1.590 | 5/5 | 1468 | 1250 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s 0bc1f2 | NL | 可用 | 1.515 | 1.515 / 1.506 / 1.585 | 5/5 | 1297 | 1469 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s 927e73 | NL | 可用 | 1.712 | 1.712 / 1.480 / 1.796 | 5/5 | 1453 | 1422 | — | Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s bbcb8f | NL | 可用 | 1.542 | 1.542 / 1.600 / 1.467 | 5/5 | 1421 | 1452 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s 0b85c0 | NL | 可用 | 1.434 | 1.480 / 1.237 / 1.434 | 5/5 | 1390 | 1265 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s e9b681 | NL | 可用 | 1.403 | 1.730 / 1.210 / 1.403 | 5/5 | 1297 | 1047 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s f1c97a | NL | 可用 | 1.566 | 1.646 / 1.174 / 1.566 | 5/5 | 1469 | 1187 | — | 上代复测 |
| 荷兰 1-3MB/s d75b1e | NL | 可用 | 1.538 | 1.631 / 0.736 / 1.538 | 5/5 | 1453 | 1265 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s b20af3 | NL | 可用 | 1.855 | 1.778 / 1.855 / 1.946 | 5/5 | 1516 | 1265 | — | 上代复测 |
| 荷兰 1-3MB/s 771b97 | NL | 可用 | 1.484 | 1.969 / 1.306 / 1.484 | 5/5 | 1235 | 1656 | — | Barabama/merged |
| 荷兰 1-3MB/s e504b1 | NL | 可用 | 2.197 | 2.197 / 2.266 / 0.267 | 5/5 | 1343 | 1359 | — | 上代复测、Barabama/merged |
| 荷兰 <1MB/s 24fc3c | NL | 可用 | 0.813 | 1.600 / 0.424 / 0.813 | 5/5 | 1344 | 1516 | — | 上代复测 |
| 罗马尼亚 1-3MB/s 35f7c2 | RO | 可用 | 2.040 | 2.040 / 1.796 / 2.415 | 5/5 | 1468 | 1422 | — | 上代复测、Barabama/merged |
| 罗马尼亚 1-3MB/s 1f1225 | RO | 可用 | 1.869 | 2.107 / 1.103 / 1.869 | 5/5 | 1438 | 1234 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 31aa04 | RO | 可用 | 1.585 | 1.730 / 0.992 / 1.585 | 5/5 | 1390 | 1438 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 117a6c | RO | 可用 | 1.106 | 1.835 / 1.106 / 0.672 | 5/5 | 1266 | 1327 | — | 上代复测 |
| 罗马尼亚 1-3MB/s 1174d8 | RO | 可用 | 1.954 | 0.669 / 2.359 / 1.954 | 5/5 | 1390 | 1500 | — | 上代复测、Barabama/merged |
| 罗马尼亚 1-3MB/s 9d7779 | RO | 可用 | 1.917 | 1.855 / 1.917 / 2.073 | 5/5 | 1360 | 1562 | — | 上代复测、Barabama/merged |
| 罗马尼亚 1-3MB/s 5e9331 | RO | 可用 | 1.835 | 1.835 / 1.668 / 2.064 | 5/5 | 1516 | 1454 | — | 上代复测、Barabama/merged |
| 罗马尼亚 1-3MB/s 559915 | RO | 可用 | 1.668 | 1.695 / 1.668 / 1.283 | 5/5 | 1468 | 1530 | — | 上代复测 |
| 罗马尼亚 1-3MB/s 716212 | RO | 可用 | 1.918 | 1.918 / 1.111 / 2.217 | 5/5 | 1375 | 1532 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 <1MB/s 8a664d | RO | 可用 | 0.903 | 2.090 / 0.821 / 0.903 | 5/5 | 1468 | 1530 | — | 上代复测、Ruk1ng001/clash |
| 罗马尼亚 <1MB/s 693ea8 | RO | 可用 | 0.692 | 0.968 / 0.684 / 0.692 | 5/5 | 1297 | 1734 | — | 上代复测、Barabama/merged |
| 罗马尼亚 <1MB/s 2fa8c7 | RO | 可用 | 0.708 | 0.680 / 0.979 / 0.708 | 5/5 | 1422 | 1687 | — | Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s b2af3b | RO | 可用 | 1.012 | 0.678 / 1.012 / 1.684 | 5/5 | 1375 | 1547 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 <1MB/s 2bd4fd | RO | 可用 | 0.680 | 1.784 / 0.404 / 0.680 | 5/5 | 1453 | 1561 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 <1MB/s 872348 | RO | 可用 | 0.691 | 0.314 / 2.024 / 0.691 | 5/5 | 1516 | 1359 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 瑞典 1-3MB/s 7f4e64 | SE | 可用 | 2.032 | 2.032 / 2.024 / 2.626 | 5/5 | 922 | 969 | 网页优先、视频优先 | 上代复测、peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、peasoft/raw.txt、node-sub-zixf、farshid78/all、snakem982/source、mahdibland/merged |
| 瑞典 1-3MB/s fa096e | SE | 可用 | 2.275 | 2.317 / 2.008 / 2.275 | 5/5 | 922 | 936 | 网页优先、视频优先 | 上代复测、peasoft/NoMoreWalls、free18/v2ray、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、node-sub-zixf、farshid78/all |
| 瑞典 1-3MB/s 05ce29 | SE | 可用 | 2.217 | 2.217 / 2.286 / 1.984 | 5/5 | 922 | 858 | 网页优先 | 上代复测、Barabama/merged、mfuu/sub.yaml、mfuu/sub、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 瑞典 1-3MB/s 8f678c | SE | 可用 | 1.992 | 2.450 / 1.970 / 1.992 | 5/5 | 813 | 952 | 网页优先 | 上代复测、peasoft/NoMoreWalls、mahdibland/Eternity、Barabama/merged、ermaozi/get_subscribe、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、mahdibland/merged |
| 瑞典 1-3MB/s 853ed8 | SE | 可用 | 1.954 | 1.954 / 1.947 / 2.160 | 5/5 | 1234 | 1234 | — | 上代复测、ermaozi/get_subscribe、ALIILAPRO/v2ray、ermaozi/v2ray、node-sub-zixf、farshid78/all |
| 瑞典 1-3MB/s bcf3c2 | SE | 可用 | 2.008 | 2.197 / 1.939 / 2.008 | 5/5 | 1250 | 952 | — | 上代复测、Surfboardv2ray/tg、farshid78/all |
| 瑞典 1-3MB/s 2af570 | SE | 可用 | 1.875 | 1.875 / 1.869 / 2.485 | 5/5 | 1125 | 952 | — | 上代复测、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ALIILAPRO/v2ray、farshid78/all、MohammadBahemmat/all |
| 瑞典 1-3MB/s 85e383 | SE | 可用 | 1.875 | 1.809 / 2.188 / 1.875 | 5/5 | 1093 | 984 | — | ermaozi/get_subscribe、Surfboardv2ray/tg、ermaozi/v2ray、node-sub-zixf |
| 泰国 3-6MB/s 314dcf | TH | 可用 | 4.415 | 4.614 / 4.415 / 4.338 | 5/5 | 687 | 672 | 网页优先、视频优先 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 泰国 1-3MB/s 6341e3 | TH | 可用 | 2.612 | 2.612 / 3.460 / 2.359 | 5/5 | 828 | 1327 | 视频优先 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 土耳其 1-3MB/s eaca10 | TR | 可用 | 1.889 | 1.810 / 2.680 / 1.889 | 5/5 | 1203 | 1094 | — | farshid78/all |
| 土耳其 1-3MB/s c6689e | TR | 可用 | 1.524 | 1.620 / 1.524 / 1.467 | 5/5 | 1500 | 1625 | — | 上代复测、Ruk1ng001/clash |
| 美国 3-6MB/s 0428c7 | US | 可用 | 3.103 | 3.103 / 3.048 / 3.413 | 5/5 | 609 | 608 | 网页优先、视频优先、美国优选 | peasoft/NoMoreWalls、mahdibland/Eternity、ermaozi/get_subscribe、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、farshid78/all、mahdibland/merged |
| 美国 1-3MB/s eed95b | US | 可用 | 2.752 | 2.798 / 2.752 / 2.739 | 5/5 | 703 | 750 | 网页优先、视频优先、美国优选 | 上代复测、mahdibland/Eternity、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、mahdibland/merged |
| 美国 1-3MB/s 06ce0e | US | 可用 | 2.813 | 2.813 / 2.860 / 2.724 | 5/5 | 718 | 702 | 网页优先、视频优先、美国优选 | 上代复测、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、node-sub-zixf、Barabama/merged.txt、farshid78/all、MohammadBahemmat/all |
| 美国 1-3MB/s af1fd5 | US | 可用 | 2.738 | 2.738 / 2.960 / 2.709 | 5/5 | 656 | 687 | 网页优先、视频优先、美国优选 | 上代复测、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、node-sub-zixf、Barabama/merged.txt |
| 美国 1-3MB/s a16ca2 | US | 可用 | 2.169 | 2.169 / 2.317 / 2.090 | 5/5 | 672 | 750 | 网页优先、视频优先、美国优选 | 上代复测、mahdibland/Eternity、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、node-sub-zixf、Barabama/merged.txt、farshid78/all、MohammadBahemmat/all |
| 美国 1-3MB/s fef396 | US | 可用 | 2.197 | 2.370 / 2.197 / 2.064 | 5/5 | 703 | 703 | 网页优先、视频优先、美国优选 | 上代复测、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 美国 1-3MB/s 1c978f | US | 可用 | 2.226 | 2.032 / 2.226 / 2.359 | 5/5 | 672 | 719 | 网页优先、视频优先、美国优选 | 上代复测、peasoft/NoMoreWalls、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、snakem982/source、mahdibland/merged |
| 美国 1-3MB/s c0c3f1 | US | 可用 | 2.125 | 2.169 / 2.000 / 2.125 | 5/5 | 687 | 688 | 网页优先、视频优先、美国优选 | peasoft/NoMoreWalls、mahdibland/Eternity、ermaozi/get_subscribe、free18/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、Pawdroid/sub、farshid78/all、mahdibland/merged |
| 美国 1-3MB/s 162787 | US | 可用 | 2.236 | 2.236 / 2.359 / 1.748 | 5/5 | 672 | 702 | 网页优先、美国优选 | 上代复测、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、node-sub-zixf、Barabama/merged.txt |
| 美国 1-3MB/s 44df67 | US | 可用 | 2.151 | 2.151 / 1.724 / 2.286 | 5/5 | 625 | 609 | 网页优先、美国优选 | 上代复测、peasoft/NoMoreWalls、mahdibland/Eternity、Barabama/merged、ermaozi/get_subscribe、free18/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、mahdibland/merged |
| 美国 1-3MB/s d6f5e2 | US | 可用 | 1.947 | 1.947 / 2.381 / 1.707 | 5/5 | 734 | 719 | 网页优先、美国优选 | 上代复测、mahdibland/Eternity、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、node-sub-zixf、Barabama/merged.txt、farshid78/all、MohammadBahemmat/all、mahdibland/merged |
| 美国 1-3MB/s b72e0d | US | 可用 | 1.946 | 1.690 / 1.946 / 2.317 | 5/5 | 719 | 702 | 网页优先、美国优选 | 上代复测、free18/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s 7f3351 | US | 可用 | 2.522 | 2.522 / 2.667 / 1.690 | 5/5 | 656 | 719 | 网页优先、美国优选 | 上代复测、peasoft/NoMoreWalls、mahdibland/Eternity、Barabama/merged、ts-sf/fly、ermaozi/get_subscribe、free18/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、ts-sf/v2、node-sub-zixf、Barabama/merged.txt、farshid78/all、snakem982/source、mahdibland/merged |
| 美国 1-3MB/s 183e23 | US | 可用 | 2.024 | 1.566 / 2.024 / 2.107 | 5/5 | 719 | 717 | 网页优先、美国优选 | mahdibland/Eternity、free18/v2ray、mfuu/sub.yaml、mfuu/sub、node-sub-zixf、farshid78/all、mahdibland/merged |
| 美国 1-3MB/s 8eeb1c | US | 可用 | 1.646 | 1.646 / 1.524 / 1.815 | 5/5 | 719 | 734 | 网页优先、美国优选 | 上代复测、peasoft/NoMoreWalls、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、MohammadBahemmat/all、mahdibland/merged |
| 美国 3-6MB/s a53ed5 | US | 可用 | 3.261 | 3.261 / 3.029 / 3.261 | 5/5 | 797 | 765 | 网页优先、视频优先、美国优选 | ermaozi/get_subscribe、Surfboardv2ray/tg、ermaozi/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s 853b03 | US | 可用 | 2.994 | 3.048 / 2.994 / 2.860 | 5/5 | 828 | 844 | 网页优先、视频优先、美国优选 | 上代复测、free18/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 美国 1-3MB/s 3e7223 | US | 可用 | 2.942 | 3.123 / 2.860 / 2.942 | 5/5 | 844 | 828 | 网页优先、视频优先、美国优选 | 上代复测、Barabama/merged、ermaozi/get_subscribe、free18/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ALIILAPRO/v2ray、ermaozi/v2ray、node-sub-zixf、Barabama/merged.txt、Pawdroid/sub、farshid78/all、MohammadBahemmat/all |
| 美国 1-3MB/s bc75d5 | US | 可用 | 2.876 | 2.876 / 2.860 / 2.943 | 5/5 | 843 | 812 | 网页优先、视频优先、美国优选 | 上代复测、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ALIILAPRO/v2ray、roosterkid/vless、node-sub-zixf、Barabama/merged.txt、farshid78/all、MohammadBahemmat/all |
| 美国 1-3MB/s 6f6a83 | US | 可用 | 2.829 | 2.829 / 2.783 / 3.103 | 5/5 | 843 | 844 | 网页优先、视频优先、美国优选 | 上代复测、ermaozi/get_subscribe、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ALIILAPRO/v2ray、ermaozi/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s f83309 | US | 可用 | 2.724 | 2.709 / 2.724 / 2.860 | 5/5 | 844 | 842 | 网页优先、视频优先、美国优选 | 上代复测、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ALIILAPRO/v2ray、roosterkid/vless、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 美国 1-3MB/s 31c973 | US | 可用 | 2.626 | 2.626 / 2.626 / 2.680 | 5/5 | 922 | 937 | 网页优先、视频优先、美国优选 | 上代复测、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 美国 1-3MB/s 241a16 | US | 可用 | 2.652 | 2.586 / 2.695 / 2.652 | 5/5 | 907 | 952 | 网页优先、视频优先、美国优选 | free18/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s 8303a4 | US | 可用 | 2.572 | 2.547 / 2.613 / 2.572 | 5/5 | 907 | 969 | 网页优先、视频优先、美国优选 | 上代复测、free18/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s 3c7f56 | US | 可用 | 2.708 | 2.497 / 2.739 / 2.708 | 5/5 | 922 | 922 | 网页优先、视频优先、美国优选 | 上代复测、cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s 0d7a5d | US | 可用 | 2.586 | 2.474 / 2.586 / 2.709 | 5/5 | 937 | 984 | 网页优先、视频优先、美国优选 | 上代复测、peasoft/NoMoreWalls、ermaozi/get_subscribe、free18/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ALIILAPRO/v2ray、ermaozi/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、farshid78/all、MohammadBahemmat/all |
| 美国 1-3MB/s ca3364 | US | 可用 | 2.573 | 2.438 / 2.667 / 2.573 | 5/5 | 922 | 906 | 网页优先、视频优先、美国优选 | 上代复测、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 美国 1-3MB/s dd22cf | US | 可用 | 2.572 | 2.572 / 2.724 / 2.426 | 5/5 | 937 | 952 | 网页优先、视频优先、美国优选 | 上代复测、free18/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s ce4b26 | US | 可用 | 2.535 | 2.535 / 2.426 / 2.547 | 5/5 | 969 | 984 | 网页优先、视频优先、美国优选 | 上代复测、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ALIILAPRO/v2ray、roosterkid/vless、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 美国 1-3MB/s 78c78a | US | 可用 | 2.652 | 2.667 / 2.652 / 2.328 | 5/5 | 937 | 969 | 网页优先、视频优先、美国优选 | 上代复测、peasoft/NoMoreWalls、free18/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ALIILAPRO/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、farshid78/all、MohammadBahemmat/all |
| 美国 1-3MB/s 5f3ff9 | US | 可用 | 2.473 | 2.473 / 2.498 / 2.286 | 5/5 | 969 | 922 | 网页优先、视频优先、美国优选 | 上代复测、Barabama/merged、free18/v2ray、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、Pawdroid/sub、farshid78/all |
| 美国 1-3MB/s 663228 | US | 可用 | 2.485 | 2.547 / 2.485 / 2.246 | 5/5 | 938 | 907 | 网页优先、视频优先、美国优选 | 上代复测、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 美国 1-3MB/s b7bd59 | US | 可用 | 2.265 | 2.227 / 2.265 / 2.349 | 5/5 | 875 | 907 | 网页优先、视频优先、美国优选 | 上代复测、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s 2993f9 | US | 可用 | 2.535 | 2.081 / 2.535 / 2.573 | 5/5 | 922 | 937 | 网页优先、视频优先、美国优选 | Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all、MohammadBahemmat/all |
| 美国 1-3MB/s 14eeaa | US | 可用 | 2.081 | 2.081 / 2.107 / 2.064 | 5/5 | 906 | 937 | 网页优先、视频优先、美国优选 | 上代复测、free18/v2ray、Surfboardv2ray/tg、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s f5b47d | US | 可用 | 2.040 | 2.016 / 2.198 / 2.040 | 5/5 | 813 | 827 | 网页优先、视频优先、美国优选 | 上代复测、Barabama/merged、free18/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 美国 1-3MB/s b0a7b1 | US | 可用 | 2.573 | 2.000 / 2.652 / 2.573 | 5/5 | 953 | 905 | 网页优先、视频优先、美国优选 | 上代复测、free18/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s eb0469 | US | 可用 | 2.032 | 2.276 / 1.848 / 2.032 | 5/5 | 938 | 921 | 网页优先、美国优选 | 上代复测、free18/v2ray、cgp/list.txt、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s 80032f | US | 可用 | 2.048 | 2.227 / 2.048 / 1.835 | 5/5 | 922 | 952 | 网页优先、美国优选 | free18/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s b526d1 | US | 可用 | 1.977 | 1.759 / 1.977 / 2.286 | 5/5 | 765 | 843 | 网页优先、美国优选 | 上代复测、mahdibland/Eternity、Barabama/merged、ermaozi/get_subscribe、ermaozi/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all、mahdibland/merged |
| 美国 1-3MB/s 3760b9 | US | 可用 | 1.917 | 1.759 / 1.917 / 2.008 | 5/5 | 922 | 890 | 网页优先、美国优选 | ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s 18662a | US | 可用 | 1.809 | 1.809 / 1.754 / 2.031 | 5/5 | 937 | 875 | 网页优先、美国优选 | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 美国 1-3MB/s 47ecb9 | US | 可用 | 1.747 | 1.747 / 1.742 / 2.133 | 5/5 | 906 | 890 | 网页优先、美国优选 | peasoft/NoMoreWalls、ermaozi/get_subscribe、cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、ermaozi/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、farshid78/all、snakem982/source |
| 美国 1-3MB/s fc5eed | US | 可用 | 1.835 | 1.631 / 1.835 / 2.057 | 5/5 | 937 | 984 | 网页优先、美国优选 | 上代复测、free18/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s 5fb643 | US | 可用 | 1.636 | 2.107 / 1.636 / 1.620 | 5/5 | 969 | 984 | 网页优先、美国优选 | 上代复测、free18/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 美国 1-3MB/s c32a86 | US | 可用 | 1.625 | 1.625 / 1.600 / 2.073 | 5/5 | 938 | 952 | 网页优先、美国优选 | 上代复测、free18/v2ray、mfuu/sub.yaml、mfuu/sub、cgp/list.yml、cgp/list.txt、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s f10331 | US | 可用 | 1.889 | 1.595 / 2.031 / 1.889 | 5/5 | 766 | 875 | 网页优先、美国优选 | 上代复测、peasoft/NoMoreWalls、Barabama/merged、ermaozi/get_subscribe、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、Barabama/merged.txt、farshid78/all、MohammadBahemmat/all、mahdibland/merged |
| 美国 1-3MB/s c9eff8 | US | 可用 | 1.515 | 1.480 / 1.759 / 1.515 | 5/5 | 813 | 859 | 网页优先、美国优选 | Barabama/merged、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 美国 1-3MB/s 6eeca8 | US | 可用 | 2.275 | 1.403 / 2.709 / 2.275 | 5/5 | 922 | 920 | 网页优先、美国优选 | 上代复测、Barabama/merged、free18/v2ray、cgp/list.txt、node-sub-zixf、Barabama/merged.txt、Pawdroid/sub、farshid78/all |
| 美国 1-3MB/s 48312f | US | 可用 | 1.458 | 1.249 / 1.458 / 2.227 | 5/5 | 750 | 875 | 网页优先、美国优选 | 上代复测、mahdibland/Eternity、Barabama/merged、ermaozi/get_subscribe、free18/v2ray、ermaozi/v2ray、node-sub-zixf、Barabama/merged.txt、farshid78/all、mahdibland/merged |
| 美国 1-3MB/s fa7b50 | US | 可用 | 1.515 | 1.590 / 1.515 / 0.914 | 5/5 | 922 | 952 | 网页优先 | 上代复测、ermaozi/get_subscribe、ALIILAPRO/v2ray、ermaozi/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s bdedf5 | US | 可用 | 2.197 | 2.197 / 2.188 / 2.217 | 5/5 | 1032 | 1000 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 5882b4 | US | 可用 | 2.198 | 2.170 / 2.392 / 2.198 | 5/5 | 1047 | 1077 | 视频优先、美国优选 | 上代复测 |
| 美国 1-3MB/s e4d245 | US | 可用 | 2.246 | 2.246 / 2.349 / 2.151 | 5/5 | 1046 | 1030 | 视频优先、美国优选 | 上代复测、Barabama/merged |
| 美国 1-3MB/s b91c8c | US | 可用 | 2.125 | 2.179 / 2.125 / 2.124 | 5/5 | 1031 | 1016 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s b59586 | US | 可用 | 2.188 | 2.188 / 2.327 / 2.116 | 5/5 | 1031 | 1015 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s bd7b13 | US | 可用 | 2.099 | 2.098 / 2.099 / 2.151 | 5/5 | 1047 | 1032 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 6b31c0 | US | 可用 | 2.124 | 2.090 / 2.124 / 2.188 | 5/5 | 1047 | 1047 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s faf754 | US | 可用 | 2.107 | 2.072 / 2.107 / 2.286 | 5/5 | 1031 | 1032 | 视频优先、美国优选 | 上代复测、Barabama/merged |
| 美国 1-3MB/s 48fa67 | US | 可用 | 2.073 | 2.072 / 2.073 / 2.169 | 5/5 | 1016 | 1062 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 73572c | US | 可用 | 2.197 | 2.064 / 2.197 / 2.246 | 5/5 | 1047 | 1047 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 7406cb | US | 可用 | 2.107 | 2.188 / 2.064 / 2.107 | 5/5 | 1031 | 1047 | 视频优先、美国优选 | 上代复测、Barabama/merged |
| 美国 1-3MB/s fb5e2f | US | 可用 | 2.064 | 2.016 / 2.160 / 2.064 | 5/5 | 1016 | 1000 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 12a108 | US | 可用 | 2.099 | 2.000 / 2.124 / 2.099 | 5/5 | 1016 | 1047 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 55e5dd | US | 可用 | 2.099 | 2.000 / 2.099 / 2.207 | 5/5 | 1031 | 1063 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 518e03 | US | 可用 | 2.160 | 2.349 / 2.160 / 1.984 | 5/5 | 1031 | 1047 | 美国优选 | 上代复测 |
| 美国 1-3MB/s 3410b9 | US | 可用 | 2.048 | 2.133 / 1.947 / 2.048 | 5/5 | 1047 | 1031 | 美国优选 | 上代复测 |
| 美国 1-3MB/s ded36b | US | 可用 | 2.016 | 2.107 / 2.016 / 1.910 | 5/5 | 1016 | 1015 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 8c441a | US | 可用 | 2.000 | 1.903 / 2.000 / 2.160 | 5/5 | 1031 | 1047 | 美国优选 | 上代复测 |
| 美国 1-3MB/s e3a32f | US | 可用 | 2.081 | 2.099 / 1.741 / 2.081 | 5/5 | 1031 | 1062 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s d44bf3 | US | 可用 | 2.116 | 2.426 / 2.116 / 1.668 | 5/5 | 1156 | 1125 | 美国优选 | 上代复测、Barabama/merged |
| 美国 1-3MB/s 231ba7 | US | 可用 | 1.748 | 1.668 / 1.969 / 1.748 | 5/5 | 1110 | 1155 | 美国优选 | 上代复测、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s fcb9f6 | US | 可用 | 1.651 | 1.673 / 1.651 / 1.571 | 5/5 | 1172 | 1218 | 美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s 92bc2e | US | 可用 | 2.207 | 2.207 / 1.026 / 2.255 | 5/5 | 1046 | 1078 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s b7b3ba | US | 可用 | 2.667 | 2.485 / 2.667 / 2.667 | 5/5 | 969 | 1452 | 视频优先、美国优选 | 上代复测 |
| 美国 1-3MB/s 8b453c | US | 可用 | 1.071 | 1.069 / 1.071 / 1.138 | 5/5 | 531 | 1469 | 美国优选 | Ruk1ng001/clash |
| 美国 1-3MB/s 756e4d | US | 可用 | 1.753 | 1.615 / 1.753 / 1.754 | 5/5 | 1250 | 1718 | — | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s 0a48ea | US | 可用 | 1.759 | 1.605 / 1.766 / 1.759 | 5/5 | 1282 | 1734 | — | Barabama/merged、Barabama/cfmem |
| 美国 1-3MB/s 1a9ffd | US | 可用 | 1.741 | 1.595 / 1.741 / 1.741 | 5/5 | 1250 | 1687 | — | Barabama/merged、Barabama/cfmem |

## 淘汰统计

{"google_unreachable": 56, "slow_or_download_unstable": 20, "duplicate_exit": 2, "final_recheck_failed": 2, "runtime_untested": 274, "prescreen_unavailable": 2, "invalid_config": 50, "prescreen_skipped_dead_endpoint": 7754, "prescreen_failed": 11499, "connection_or_region_failed": 37, "exit_in_excluded_region": 4}

下载测试累计读取 6733895047 字节。
URI 保守导出 43 个，无法无损表达 175 个；完整节点以 YAML 为准。
其中 v2rayN 可导入 43 个（亚洲 4 个）；http 类节点 v2rayN 不支持该协议，只保留在 YAML 中。
本轮按出口地区排除 0 个（排除地区：CN）。
