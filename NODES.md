# 当日节点测试结果

检测时间：2026-12-18T07:30:02+08:00（北京时间）。
速度为三轮含失败零值的中位下行；HTTPS 耗时包含连接和读取，不是 Ping。
来源一栏列出抓到该节点的公开订阅仓库；完整链接见 [SOURCES.md](SOURCES.md)。

谷歌一栏是直连 google.com/generate_204 的实测结果，与下载速度无关。

同一实测出口保留一条。去重前 217 条，合并 4 条，最终 213 条。缺少出口证据时不合并。

四个手动优选组都要求双目标连接 5/5、谷歌检查通过，且三轮下载均达标。网页优先要求 HTTPS 中位耗时、谷歌响应都不超过 1 秒，每轮至少 0.5 MB/s。视频优先要求两项耗时都不超过 1.5 秒，每轮至少 2 MB/s。亚洲优选取港、日、新、韩、台、澳，两项耗时都不超过 1.5 秒，每轮至少 0.5 MB/s。美国优选只看实测美国出口，两项耗时都不超过 1.5 秒，每轮至少 1 MB/s，优先稳定的高速线路。各优选组内同一已知出口只取一条。没有符合条件的节点时隐藏该组。这些结果只反映检测时的网络表现，视频平台和 AI 服务可用性需另行确认。

| 节点 | 实测地区 | 谷歌 | 中位 MB/s | 三轮 MB/s | 连接成功 | HTTPS ms | 谷歌 ms | 优选组 | 来源 |
|---|---|---|---:|---|---:|---:|---:|---|---|
| 香港 10+MB/s a2d62b | HK | 可用 | 10.899 | 7.111 / 14.625 / 10.899 | 5/5 | 125 | 266 | 网页优先、视频优先、亚洲优选 | Barabama/merged、Barabama/cfmem、ermaozi01/clash、Ruk1ng001/clash |
| 香港 6-10MB/s 9deaae | HK | 可用 | 6.568 | 5.887 / 7.207 / 6.568 | 5/5 | 141 | 328 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged、Barabama/datiya、ripaojiedian/clash、ermaozi/get_subscribe |
| 香港 10+MB/s 9221c1 | HK | 可用 | 10.884 | 5.118 / 13.136 / 10.884 | 5/5 | 281 | 609 | 网页优先、视频优先、亚洲优选 | recent_pool_retest |
| 日本 3-6MB/s f9db21 | JP | 可用 | 3.850 | 6.024 / 3.483 / 3.850 | 5/5 | 407 | 422 | 网页优先、视频优先、亚洲优选 | Ruk1ng001/clash |
| 日本 3-6MB/s 127449 | JP | 可用 | 5.887 | 3.180 / 5.887 / 6.734 | 5/5 | 266 | 390 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged |
| 日本 3-6MB/s c04f93 | JP | 可用 | 3.556 | 3.556 / 4.267 / 3.161 | 5/5 | 609 | 359 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged |
| 日本 1-3MB/s 5df748 | JP | 可用 | 2.359 | 2.040 / 2.359 / 2.474 | 5/5 | 1047 | 1125 | 视频优先、亚洲优选 | 上代复测、Barabama/merged |
| 日本 1-3MB/s 2da025 | JP | 可用 | 2.359 | 2.359 / 2.462 / 1.903 | 5/5 | 1047 | 1109 | 亚洲优选 | 上代复测、longyang1233/clash、Ruk1ng001/clash |
| 日本 1-3MB/s 22ea64 | JP | 可用 | 2.485 | 1.426 / 2.485 / 2.813 | 5/5 | 1062 | 1108 | 亚洲优选 | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 日本 1-3MB/s e8afea | JP | 可用 | 1.188 | 1.188 / 2.486 / 0.988 | 5/5 | 1125 | 1047 | 亚洲优选 | 上代复测 |
| 日本 1-3MB/s 680ace | JP | 不通 | 1.977 | 2.560 / 1.510 / 1.977 | 5/5 | 1157 | — | — | 上代复测 |
| 日本 1-3MB/s 2e9ac4 | JP | 不通 | 2.652 | 1.002 / 2.652 / 2.681 | 5/5 | 1047 | — | — | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 韩国 1-3MB/s eab828 | KR | 可用 | 1.547 | 2.266 / 1.547 / 1.502 | 5/5 | 453 | 811 | 网页优先、亚洲优选 | Ruk1ng001/clash |
| 韩国 1-3MB/s 403b48 | KR | 不通 | 1.615 | 1.615 / 2.797 / 0.000 | 5/5 | 703 | — | — | 上代复测、Barabama/merged |
| 新加坡 1-3MB/s 34cd06 | SG | 可用 | 2.877 | 2.828 / 2.877 / 2.893 | 5/5 | 672 | 670 | 网页优先、视频优先、亚洲优选 | free18/v2ray、mfuu/sub.yaml、mfuu/sub、node-sub-zixf、farshid78/all |
| 新加坡 1-3MB/s a11797 | SG | 可用 | 2.942 | 2.724 / 2.942 / 2.994 | 5/5 | 672 | 687 | 网页优先、视频优先、亚洲优选 | free18/v2ray、mfuu/sub.yaml、mfuu/sub、node-sub-zixf、farshid78/all |
| 新加坡 1-3MB/s df9b4b | SG | 可用 | 2.586 | 2.943 / 2.586 / 2.522 | 5/5 | 1281 | 2296 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 1-3MB/s e6f1f4 | SG | 可用 | 1.309 | 1.442 / 1.309 / 1.306 | 5/5 | 2234 | 2405 | — | 上代复测、Barabama/merged |
| 新加坡 1-3MB/s e6fd57 | SG | 可用 | 1.158 | 1.094 / 1.243 / 1.158 | 5/5 | 2282 | 2453 | — | 上代复测 |
| 新加坡 1-3MB/s 76317e | SG | 可用 | 1.096 | 1.094 / 1.096 / 1.484 | 5/5 | 2250 | 2358 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 新加坡 <1MB/s a705cd | SG | 可用 | 0.768 | 0.737 / 0.768 / 0.852 | 5/5 | 2500 | 2125 | — | Ruk1ng001/clash |
| 新加坡 1-3MB/s 0b994a | SG | 可用 | 1.323 | 1.333 / 1.323 / 1.320 | 5/5 | 2422 | 2983 | — | Ruk1ng001/clash |
| 新加坡 <1MB/s 53164c | SG | 可用 | 0.911 | 0.911 / 0.249 / 1.047 | 5/5 | 2391 | 2125 | — | Ruk1ng001/clash |
| 新加坡 1-3MB/s d305c1 | SG | 不通 | 1.790 | 1.228 / 1.790 / 1.803 | 5/5 | 1375 | — | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 台湾 6-10MB/s 71ea94 | TW | 可用 | 7.760 | 7.421 / 7.760 / 8.256 | 5/5 | 171 | 375 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged、Barabama/cfmem、Barabama/datiya、ripaojiedian/clash、ermaozi/get_subscribe、ermaozi01/clash、Ruk1ng001/clash |
| 台湾 3-6MB/s 909a8d | TW | 可用 | 5.171 | 5.952 / 5.171 / 4.972 | 5/5 | 437 | 467 | 网页优先、视频优先、亚洲优选 | 上代复测 |
| 台湾 10+MB/s 9e668f | TW | 可用 | 10.444 | 4.338 / 13.468 / 10.444 | 5/5 | 172 | 327 | 网页优先、视频优先、亚洲优选 | 上代复测、Barabama/merged、Barabama/datiya、ripaojiedian/clash、ermaozi/get_subscribe、Ruk1ng001/clash |
| 台湾 6-10MB/s 3db1ae | TW | 可用 | 6.400 | 5.333 / 8.130 / 6.400 | 5/5 | 328 | 719 | 网页优先、视频优先、亚洲优选 | 上代复测 |
| 台湾 3-6MB/s 79cc83 | TW | 可用 | 5.122 | 5.506 / 4.611 / 5.122 | 5/5 | 422 | 1452 | 视频优先、亚洲优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 阿联酋 1-3MB/s 34b2ae | AE | 可用 | 2.473 | 2.473 / 2.510 / 2.217 | 5/5 | 1625 | 1218 | — | farshid78/all |
| 澳大利亚 1-3MB/s c91c85 | AU | 可用 | 1.476 | 1.446 / 1.600 / 1.476 | 5/5 | 1031 | 1157 | — | ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 比利时 1-3MB/s e0ec69 | BE | 可用 | 2.133 | 2.133 / 2.090 / 2.426 | 5/5 | 906 | 827 | 网页优先、视频优先 | free18/v2ray、node-sub-zixf、farshid78/all |
| 比利时 1-3MB/s deeb5b | BE | 可用 | 2.115 | 1.875 / 2.170 / 2.115 | 5/5 | 922 | 922 | 网页优先 | free18/v2ray、farshid78/all |
| 比利时 1-3MB/s ba43ba | BE | 可用 | 2.090 | 2.207 / 2.090 / 2.073 | 5/5 | 1187 | 1202 | 视频优先 | ermaozi/get_subscribe、Surfboardv2ray/tg、ALIILAPRO/v2ray、ermaozi/v2ray、node-sub-zixf、FreeHarbor/all、FreeHarbor/best、farshid78/all |
| 加拿大 1-3MB/s 570d0d | CA | 可用 | 1.816 | 2.007 / 1.816 / 1.741 | 5/5 | 766 | 766 | 网页优先 | node-sub-zixf、farshid78/all |
| 加拿大 1-3MB/s ea7e42 | CA | 可用 | 1.954 | 1.631 / 2.160 / 1.954 | 5/5 | 750 | 828 | 网页优先 | mahdibland/Eternity、ermaozi/get_subscribe、ermaozi/v2ray、node-sub-zixf、farshid78/all、mahdibland/merged |
| 加拿大 1-3MB/s c81f59 | CA | 可用 | 2.179 | 2.179 / 2.133 / 2.255 | 5/5 | 1047 | 1093 | 视频优先 | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、node-sub-zixf、Pawdroid/sub、farshid78/all |
| 加拿大 1-3MB/s d997eb | CA | 可用 | 2.057 | 2.124 / 2.031 / 2.057 | 5/5 | 1000 | 1077 | 视频优先 | ermaozi/get_subscribe、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、ermaozi/v2ray、node-sub-zixf、farshid78/all |
| 加拿大 1-3MB/s 218d71 | CA | 可用 | 2.133 | 1.896 / 2.133 / 2.188 | 5/5 | 1000 | 1015 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、roosterkid/vless、node-sub-zixf、Barabama/merged.txt、farshid78/all |
| 加拿大 1-3MB/s aedcae | CA | 可用 | 2.024 | 1.889 / 2.143 / 2.024 | 5/5 | 1000 | 1077 | — | 上代复测、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 加拿大 1-3MB/s cd4d7c | CA | 可用 | 1.947 | 1.985 / 1.772 / 1.947 | 5/5 | 1016 | 1108 | — | 上代复测、free18/v2ray、Ruk1ng001/clash、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 加拿大 1-3MB/s 6a7cef | CA | 可用 | 2.073 | 1.766 / 2.073 / 2.207 | 5/5 | 1015 | 1063 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ALIILAPRO/v2ray、roosterkid/vless、node-sub-zixf、Pawdroid/sub、farshid78/all、MohammadBahemmat/all |
| 加拿大 1-3MB/s fe58a0 | CA | 可用 | 1.932 | 2.056 / 1.754 / 1.932 | 5/5 | 1031 | 1031 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 加拿大 1-3MB/s 6370db | CA | 可用 | 1.772 | 2.064 / 1.730 / 1.772 | 5/5 | 985 | 1031 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、ts-sf/fly_3、node-sub-zixf、Pawdroid/sub、farshid78/all |
| 加拿大 1-3MB/s d8e503 | CA | 可用 | 1.835 | 1.835 / 1.985 / 1.706 | 5/5 | 1000 | 1030 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ALIILAPRO/v2ray、roosterkid/vless、node-sub-zixf、farshid78/all、MohammadBahemmat/all |
| 加拿大 1-3MB/s 3f177b | CA | 可用 | 1.848 | 1.620 / 1.932 / 1.848 | 5/5 | 1016 | 1047 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ALIILAPRO/v2ray、ts-sf/fly_3、roosterkid/vless、node-sub-zixf、Barabama/merged.txt、Pawdroid/sub、farshid78/all、MohammadBahemmat/all |
| 加拿大 1-3MB/s 82cebb | CA | 可用 | 1.657 | 1.748 / 1.551 / 1.657 | 5/5 | 1047 | 1016 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 加拿大 1-3MB/s e22415 | CA | 可用 | 1.662 | 1.662 / 1.538 / 1.977 | 5/5 | 1031 | 1079 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ALIILAPRO/v2ray、node-sub-zixf、Pawdroid/sub、farshid78/all |
| 加拿大 1-3MB/s 5af8d5 | CA | 可用 | 1.730 | 1.759 / 1.414 / 1.730 | 5/5 | 1016 | 1014 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、ALIILAPRO/v2ray、ts-sf/fly_3、node-sub-zixf、Pawdroid/sub、farshid78/all |
| 加拿大 1-3MB/s 9a08f6 | CA | 可用 | 1.712 | 1.344 / 1.848 / 1.712 | 5/5 | 1000 | 1061 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all、MohammadBahemmat/all |
| 加拿大 1-3MB/s c1e98b | CA | 可用 | 1.842 | 1.842 / 1.323 / 2.275 | 5/5 | 984 | 1093 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Ruk1ng001/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all、MohammadBahemmat/all |
| 加拿大 1-3MB/s 87f8b3 | CA | 可用 | 2.032 | 2.032 / 2.381 / 1.939 | 5/5 | 1110 | 2265 | — | Surfboardv2ray/tg、MohammadBahemmat/all |
| 加拿大 1-3MB/s 95e183 | CA | 可用 | 1.962 | 2.486 / 1.962 / 0.242 | 5/5 | 750 | 781 | — | node-sub-zixf、farshid78/all |
| 瑞士 1-3MB/s 7d2329 | CH | 可用 | 2.090 | 2.072 / 2.510 / 2.090 | 5/5 | 797 | 938 | 网页优先、视频优先 | free18/v2ray、node-sub-zixf、farshid78/all |
| 瑞士 1-3MB/s d43d82 | CH | 可用 | 2.090 | 2.090 / 2.107 / 2.056 | 5/5 | 922 | 952 | 网页优先、视频优先 | free18/v2ray、farshid78/all |
| 瑞士 1-3MB/s f42fa3 | CH | 可用 | 2.116 | 2.116 / 2.031 / 2.426 | 5/5 | 1219 | 1109 | 视频优先 | ermaozi/get_subscribe、ermaozi/v2ray、node-sub-zixf、farshid78/all |
| 德国 1-3MB/s 18c7ed | DE | 可用 | 2.522 | 2.522 / 2.547 / 2.226 | 5/5 | 844 | 905 | 网页优先、视频优先 | free18/v2ray |
| 德国 1-3MB/s 4c37c2 | DE | 可用 | 2.198 | 2.198 / 2.188 / 2.216 | 5/5 | 859 | 875 | 网页优先、视频优先 | free18/v2ray、farshid78/all |
| 德国 1-3MB/s cb7bfb | DE | 可用 | 2.498 | 2.509 / 2.179 / 2.498 | 5/5 | 766 | 906 | 网页优先、视频优先 | free18/v2ray、node-sub-zixf、farshid78/all |
| 德国 1-3MB/s cea0ec | DE | 可用 | 2.485 | 2.160 / 2.639 / 2.485 | 5/5 | 859 | 764 | 网页优先、视频优先 | free18/v2ray、farshid78/all |
| 德国 1-3MB/s 8407bf | DE | 可用 | 2.179 | 2.142 / 2.188 / 2.179 | 5/5 | 859 | 891 | 网页优先、视频优先 | node-sub-zixf、farshid78/all |
| 德国 1-3MB/s d717e9 | DE | 可用 | 2.133 | 2.115 / 2.599 / 2.133 | 5/5 | 890 | 813 | 网页优先、视频优先 | free18/v2ray、farshid78/all |
| 德国 1-3MB/s 628680 | DE | 可用 | 2.098 | 2.098 / 2.462 / 2.090 | 5/5 | 1125 | 1062 | 视频优先 | ermaozi/get_subscribe、Surfboardv2ray/tg、ALIILAPRO/v2ray、ermaozi/v2ray、node-sub-zixf、farshid78/all |
| 德国 1-3MB/s 09313a | DE | 可用 | 2.349 | 2.450 / 2.349 / 2.024 | 5/5 | 1032 | 1156 | 视频优先 | Surfboardv2ray/tg、ALIILAPRO/v2ray、farshid78/all |
| 德国 1-3MB/s 0d020c | DE | 可用 | 1.882 | 1.882 / 1.816 / 2.170 | 5/5 | 1203 | 1250 | — | Ruk1ng001/clash |
| 德国 1-3MB/s 827122 | DE | 可用 | 1.133 | 1.133 / 1.056 / 1.829 | 5/5 | 1078 | 1125 | — | Surfboardv2ray/tg、MohammadBahemmat/all |
| 德国 <1MB/s 61aee7 | DE | 可用 | 0.955 | 0.846 / 1.135 / 0.955 | 5/5 | 1078 | 1218 | — | 上代复测、Barabama/merged |
| 德国 1-3MB/s c1e6f2 | DE | 可用 | 1.742 | 1.690 / 1.742 / 2.040 | 5/5 | 1297 | 1344 | — | Ruk1ng001/clash |
| 德国 1-3MB/s ec5131 | DE | 可用 | 1.454 | 1.446 / 1.524 / 1.454 | 5/5 | 1313 | 1297 | — | 上代复测、Barabama/merged |
| 德国 1-3MB/s 70464a | DE | 可用 | 1.556 | 1.790 / 1.438 / 1.556 | 5/5 | 1282 | 1250 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 德国 1-3MB/s 2ed194 | DE | 可用 | 1.778 | 1.399 / 1.778 / 1.796 | 5/5 | 1438 | 1281 | — | Barabama/merged、ermaozi/get_subscribe、zhangkai/passcro、mahdibland/merged |
| 德国 1-3MB/s 0b20fc | DE | 可用 | 1.484 | 1.484 / 1.673 / 1.471 | 5/5 | 1469 | 1546 | — | 上代复测、Barabama/merged |
| 德国 1-3MB/s 37cebb | DE | 可用 | 1.497 | 0.804 / 1.501 / 1.497 | 5/5 | 1531 | 1531 | — | recent_pool_retest |
| 德国 1-3MB/s e8375e | DE | 可用 | 1.125 | 0.288 / 1.188 / 1.125 | 5/5 | 1344 | 1344 | — | Ruk1ng001/clash |
| 芬兰 1-3MB/s 44bc2a | FI | 可用 | 1.925 | 1.862 / 1.955 / 1.925 | 5/5 | 1125 | 1093 | — | farshid78/all |
| 法国 1-3MB/s 03f798 | FR | 可用 | 1.636 | 1.679 / 1.620 / 1.636 | 5/5 | 1204 | 1218 | — | 上代复测、Ruk1ng001/clash |
| 法国 1-3MB/s 67b649 | FR | 可用 | 1.615 | 1.615 / 1.641 / 1.556 | 5/5 | 1218 | 1219 | — | 上代复测、Ruk1ng001/clash |
| 法国 1-3MB/s ea1d6f | FR | 可用 | 1.620 | 1.511 / 1.620 / 1.651 | 5/5 | 1204 | 1077 | — | 上代复测 |
| 法国 1-3MB/s 092651 | FR | 可用 | 1.625 | 1.454 / 1.646 / 1.625 | 5/5 | 1015 | 1204 | — | 上代复测、Ruk1ng001/clash |
| 法国 1-3MB/s 9b426e | FR | 可用 | 2.275 | 2.573 / 2.217 / 2.275 | 5/5 | 1235 | 1265 | 视频优先 | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 法国 1-3MB/s cba865 | FR | 可用 | 2.000 | 1.741 / 2.236 / 2.000 | 5/5 | 1359 | 1358 | — | 上代复测、Barabama/merged |
| 法国 1-3MB/s 388e90 | FR | 可用 | 1.882 | 1.882 / 2.246 / 1.712 | 5/5 | 1500 | 1579 | — | Barabama/merged |
| 法国 1-3MB/s 8c70dc | FR | 可用 | 2.107 | 2.107 / 2.198 / 0.968 | 5/5 | 1485 | 2406 | — | Barabama/merged |
| 英国 1-3MB/s b3d6f0 | GB | 可用 | 1.939 | 1.939 / 1.835 / 2.404 | 5/5 | 844 | 1016 | — | Surfboardv2ray/tg、MohammadBahemmat/all |
| 英国 1-3MB/s 641d95 | GB | 可用 | 1.561 | 1.519 / 1.585 / 1.561 | 5/5 | 1438 | 1391 | — | 上代复测 |
| 印尼 1-3MB/s 3dd98b | ID | 可用 | 1.747 | 1.690 / 1.747 / 1.911 | 5/5 | 1391 | 1452 | — | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 印尼 1-3MB/s 675f70 | ID | 可用 | 2.573 | 3.011 / 0.661 / 2.573 | 5/5 | 937 | 1593 | — | Barabama/merged、Ruk1ng001/clash |
| 印尼 1-3MB/s d9899a | ID | 不通 | 1.135 | 1.135 / 1.848 / 0.583 | 5/5 | 719 | — | — | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 印尼 1-3MB/s 75edfc | ID | 不通 | 1.293 | 0.262 / 1.293 / 1.730 | 5/5 | 1422 | — | — | recent_pool_retest |
| 荷兰 1-3MB/s 4425a1 | NL | 可用 | 2.107 | 2.098 / 2.107 / 2.143 | 5/5 | 1016 | 1156 | 视频优先 | ermaozi/get_subscribe、ALIILAPRO/v2ray、ermaozi/v2ray、node-sub-zixf、farshid78/all |
| 荷兰 1-3MB/s e9b681 | NL | 可用 | 1.855 | 1.855 / 1.533 / 1.954 | 5/5 | 1188 | 1031 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s 63229a | NL | 可用 | 1.855 | 1.855 / 2.064 / 1.695 | 5/5 | 1172 | 1358 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s 199999 | NL | 可用 | 1.772 | 2.072 / 1.772 / 1.673 | 5/5 | 1266 | 1343 | — | 上代复测、Barabama/merged.txt、SoulBoy/free-nodes-clash |
| 荷兰 1-3MB/s 641579 | NL | 可用 | 1.778 | 1.663 / 1.778 / 1.815 | 5/5 | 1282 | 1485 | — | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 荷兰 1-3MB/s a54afb | NL | 可用 | 1.663 | 1.663 / 1.790 / 1.636 | 5/5 | 1328 | 1343 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s e59533 | NL | 可用 | 1.493 | 1.542 / 1.493 / 1.492 | 5/5 | 1469 | 1313 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro |
| 荷兰 1-3MB/s 588d51 | NL | 可用 | 1.663 | 1.663 / 1.753 / 1.463 | 5/5 | 1453 | 1468 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s 771b97 | NL | 可用 | 1.497 | 1.695 / 1.497 / 1.323 | 5/5 | 1484 | 1233 | — | Barabama/merged |
| 荷兰 1-3MB/s d468f4 | NL | 可用 | 1.510 | 1.538 / 1.290 / 1.510 | 5/5 | 1391 | 1467 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s 1dac4a | NL | 可用 | 1.502 | 1.502 / 1.108 / 1.695 | 5/5 | 1281 | 1467 | — | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 <1MB/s 5aac8d | NL | 可用 | 0.990 | 1.140 / 0.986 / 0.990 | 5/5 | 1297 | 1297 | — | 上代复测、Ruk1ng001/clash、Barabama/merged.txt |
| 荷兰 1-3MB/s 0bc1f2 | NL | 可用 | 1.004 | 0.874 / 1.004 / 1.829 | 5/5 | 1468 | 1453 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 荷兰 1-3MB/s e504b1 | NL | 可用 | 1.646 | 1.977 / 1.646 / 1.620 | 5/5 | 1375 | 1625 | — | 上代复测、Barabama/merged |
| 荷兰 1-3MB/s f3dd62 | NL | 可用 | 1.595 | 1.454 / 1.595 / 1.651 | 5/5 | 1360 | 1532 | — | 上代复测 |
| 荷兰 1-3MB/s 0b85c0 | NL | 可用 | 1.387 | 1.380 / 1.696 / 1.387 | 5/5 | 1563 | 1625 | — | Barabama/merged |
| 荷兰 1-3MB/s f1c97a | NL | 可用 | 1.575 | 1.205 / 1.575 / 1.580 | 5/5 | 1500 | 1593 | — | recent_pool_retest |
| 荷兰 1-3MB/s bbcb8f | NL | 可用 | 1.306 | 0.926 / 1.306 / 1.748 | 5/5 | 1469 | 1514 | — | Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s 24fc3c | NL | 可用 | 1.493 | 1.561 / 1.493 / 1.330 | 5/5 | 1704 | 2000 | — | recent_pool_retest |
| 荷兰 1-3MB/s f68857 | NL | 可用 | 1.585 | 1.585 / 1.277 / 1.620 | 5/5 | 1516 | 1827 | — | 上代复测、Barabama/merged、free18/v2ray、Ruk1ng001/clash、Barabama/merged.txt |
| 荷兰 1-3MB/s d75b1e | NL | 可用 | 1.571 | 0.344 / 1.571 / 1.741 | 5/5 | 1437 | 1500 | — | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 荷兰 1-3MB/s e23b21 | NL | 可用 | 1.438 | 1.636 / 0.202 / 1.438 | 5/5 | 1406 | 1577 | — | 上代复测 |
| 挪威 1-3MB/s fc7cc0 | NO | 可用 | 1.528 | 1.528 / 1.575 / 1.528 | 5/5 | 1218 | 1295 | — | ermaozi/get_subscribe、ALIILAPRO/v2ray、ermaozi/v2ray、node-sub-zixf、farshid78/all |
| 菲律宾 1-3MB/s 7c6a28 | PH | 不通 | 2.462 | 2.450 / 2.462 / 2.498 | 5/5 | 1266 | — | — | 上代复测、longyang1233/clash、Ruk1ng001/clash |
| 菲律宾 1-3MB/s 6f0ac7 | PH | 不通 | 1.323 | 1.323 / 1.344 / 0.933 | 5/5 | 1500 | — | — | 上代复测、longyang1233/clash、Ruk1ng001/clash |
| 波兰 1-3MB/s dfcc0f | PL | 可用 | 1.706 | 1.706 / 1.615 / 1.784 | 5/5 | 1344 | 1295 | — | Ruk1ng001/clash |
| 波兰 1-3MB/s a3b1ac | PL | 可用 | 1.430 | 1.430 / 1.213 / 1.446 | 5/5 | 1531 | 1593 | — | 上代复测 |
| 罗马尼亚 1-3MB/s 8a664d | RO | 可用 | 2.179 | 2.179 / 2.498 / 2.000 | 5/5 | 1344 | 1468 | 视频优先 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 2bd4fd | RO | 可用 | 2.207 | 1.925 / 2.207 / 2.426 | 5/5 | 1500 | 1483 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s b2af3b | RO | 可用 | 2.032 | 2.188 / 1.903 / 2.032 | 5/5 | 1313 | 1218 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 9d7779 | RO | 可用 | 2.115 | 2.115 / 1.889 / 2.133 | 5/5 | 1359 | 1422 | — | 上代复测、Barabama/merged |
| 罗马尼亚 1-3MB/s 19ab06 | RO | 可用 | 2.064 | 2.064 / 2.142 / 1.684 | 5/5 | 1359 | 1500 | — | recent_pool_retest |
| 罗马尼亚 1-3MB/s 1174d8 | RO | 可用 | 1.992 | 1.992 / 1.657 / 2.438 | 5/5 | 1391 | 1468 | — | 上代复测、Barabama/merged |
| 罗马尼亚 1-3MB/s 788320 | RO | 可用 | 1.772 | 1.533 / 2.107 / 1.772 | 5/5 | 1391 | 1468 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 35f7c2 | RO | 可用 | 1.876 | 1.410 / 2.426 / 1.876 | 5/5 | 1282 | 1437 | — | 上代复测、Barabama/merged |
| 罗马尼亚 1-3MB/s 26d5d5 | RO | 可用 | 2.064 | 2.064 / 2.152 / 1.369 | 5/5 | 1328 | 1500 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 117a6c | RO | 可用 | 2.236 | 2.236 / 1.354 / 2.404 | 5/5 | 1391 | 1406 | — | recent_pool_retest |
| 罗马尼亚 1-3MB/s 693ea8 | RO | 可用 | 1.120 | 2.226 / 1.120 / 1.062 | 5/5 | 1406 | 1359 | — | Barabama/merged |
| 罗马尼亚 1-3MB/s 600af0 | RO | 可用 | 1.917 | 1.917 / 2.090 / 0.908 | 5/5 | 1391 | 1469 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 1f1225 | RO | 可用 | 1.684 | 1.684 / 2.160 / 0.790 | 5/5 | 1375 | 1468 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 7b5e0e | RO | 可用 | 1.280 | 0.790 / 2.296 / 1.280 | 5/5 | 1281 | 1360 | — | 上代复测、Barabama/merged |
| 罗马尼亚 1-3MB/s 716212 | RO | 可用 | 1.303 | 2.276 / 0.721 / 1.303 | 5/5 | 1422 | 1296 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 <1MB/s 5e9331 | RO | 可用 | 0.849 | 1.977 / 0.696 / 0.849 | 5/5 | 1313 | 1500 | — | 上代复测、Barabama/merged |
| 罗马尼亚 <1MB/s dc46a9 | RO | 可用 | 0.698 | 0.681 / 2.016 / 0.698 | 5/5 | 1437 | 1483 | — | Barabama/merged |
| 罗马尼亚 1-3MB/s 3af70a | RO | 可用 | 1.323 | 0.644 / 1.323 / 1.992 | 5/5 | 1203 | 1454 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 872348 | RO | 可用 | 2.024 | 2.090 / 2.024 / 2.016 | 5/5 | 1625 | 1500 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s 559915 | RO | 可用 | 1.992 | 1.822 / 1.992 / 2.560 | 5/5 | 1281 | 1515 | — | 上代复测、Barabama/merged |
| 罗马尼亚 1-3MB/s 31aa04 | RO | 可用 | 1.790 | 1.809 / 1.790 / 0.801 | 5/5 | 1328 | 1577 | — | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 罗马尼亚 1-3MB/s dacb91 | RO | 可用 | 2.048 | 2.048 / 1.925 / 2.116 | 5/5 | 1375 | 1781 | — | Barabama/merged、Ruk1ng001/clash |
| 斯洛伐克 1-3MB/s 0d8eba | SK | 可用 | 2.179 | 2.151 / 2.426 / 2.179 | 5/5 | 859 | 875 | 网页优先、视频优先 | free18/v2ray、mfuu/sub.yaml、mfuu/sub、node-sub-zixf |
| 泰国 3-6MB/s 4e1dce | TH | 可用 | 4.698 | 4.698 / 4.923 / 4.489 | 5/5 | 641 | 687 | 网页优先、视频优先 | 上代复测 |
| 泰国 3-6MB/s bf46a3 | TH | 可用 | 4.698 | 4.698 / 4.739 / 4.415 | 5/5 | 734 | 657 | 网页优先、视频优先 | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 泰国 3-6MB/s 314dcf | TH | 可用 | 4.376 | 4.128 / 4.376 / 4.654 | 5/5 | 672 | 750 | 网页优先、视频优先 | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 泰国 1-3MB/s b0fe05 | TH | 可用 | 2.510 | 2.626 / 2.509 / 2.510 | 5/5 | 703 | 686 | 网页优先、视频优先 | 上代复测 |
| 泰国 3-6MB/s 68054f | TH | 可用 | 4.571 | 4.698 / 4.571 / 4.030 | 5/5 | 1047 | 671 | 视频优先 | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 泰国 3-6MB/s 933626 | TH | 不通 | 4.530 | 4.492 / 4.530 / 4.614 | 5/5 | 766 | — | — | 上代复测、longyang1233/clash、Ruk1ng001/clash |
| 泰国 1-3MB/s 9e7e2f | TH | 不通 | 1.701 | 1.701 / 1.484 / 1.790 | 5/5 | 1610 | — | — | Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 泰国 <1MB/s b2ad39 | TH | 不通 | 0.853 | 0.938 / 0.853 / 0.834 | 5/5 | 1610 | — | — | Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 泰国 1-3MB/s 1222fd | TH | 不通 | 1.784 | 1.790 / 0.190 / 1.784 | 5/5 | 1625 | — | — | Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 土耳其 1-3MB/s c6689e | TR | 可用 | 1.528 | 1.463 / 1.679 / 1.528 | 5/5 | 1500 | 1282 | — | Ruk1ng001/clash |
| 美国 1-3MB/s af1fd5 | US | 可用 | 2.977 | 2.977 / 3.012 / 2.876 | 5/5 | 718 | 717 | 网页优先、视频优先、美国优选 | free18/v2ray、mfuu/sub.yaml、mfuu/sub、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s eed95b | US | 可用 | 2.738 | 2.738 / 2.523 / 2.752 | 5/5 | 734 | 750 | 网页优先、视频优先、美国优选 | farshid78/all |
| 美国 1-3MB/s 44df67 | US | 可用 | 2.107 | 2.370 / 1.917 / 2.107 | 5/5 | 625 | 657 | 网页优先、美国优选 | free18/v2ray、mfuu/sub.yaml、mfuu/sub、Surfboardv2ray/tg、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s a16ca2 | US | 可用 | 1.796 | 1.796 / 1.712 / 1.947 | 5/5 | 672 | 750 | 网页优先、美国优选 | free18/v2ray、mfuu/sub.yaml、mfuu/sub、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s fef396 | US | 可用 | 1.848 | 1.695 / 2.613 / 1.848 | 5/5 | 703 | 734 | 网页优先、美国优选 | farshid78/all |
| 美国 <1MB/s 20236f | US | 可用 | 0.954 | 0.954 / 0.943 / 1.089 | 5/5 | 625 | 702 | 网页优先 | 上代复测、Barabama/merged、Barabama/cfmem、ermaozi01/clash、Ruk1ng001/clash |
| 美国 3-6MB/s 853b03 | US | 可用 | 3.012 | 2.995 / 3.121 / 3.012 | 5/5 | 844 | 828 | 网页优先、视频优先、美国优选 | Surfboardv2ray/tg、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s bc75d5 | US | 可用 | 2.892 | 2.892 / 2.892 / 2.893 | 5/5 | 828 | 875 | 网页优先、视频优先、美国优选 | ALIILAPRO/v2ray、farshid78/all |
| 美国 1-3MB/s 3e7223 | US | 可用 | 2.893 | 2.994 / 2.813 / 2.893 | 5/5 | 844 | 842 | 网页优先、视频优先、美国优选 | ALIILAPRO/v2ray、farshid78/all |
| 美国 1-3MB/s f83309 | US | 可用 | 2.909 | 2.960 / 2.909 / 2.767 | 5/5 | 844 | 891 | 网页优先、视频优先、美国优选 | ALIILAPRO/v2ray、farshid78/all |
| 美国 1-3MB/s 06ce0e | US | 可用 | 2.753 | 2.798 / 2.753 / 2.723 | 5/5 | 734 | 797 | 网页优先、视频优先、美国优选 | farshid78/all |
| 美国 1-3MB/s 5f3ff9 | US | 可用 | 2.586 | 2.474 / 2.586 / 2.586 | 5/5 | 985 | 968 | 网页优先、视频优先、美国优选 | ermaozi/get_subscribe、ALIILAPRO/v2ray、ermaozi/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s da2508 | US | 可用 | 2.586 | 2.462 / 2.626 / 2.586 | 5/5 | 812 | 781 | 网页优先、视频优先、美国优选 | mfuu/sub.yaml、mfuu/sub、node-sub-zixf |
| 美国 1-3MB/s ce4b26 | US | 可用 | 2.404 | 2.498 / 2.404 / 2.392 | 5/5 | 969 | 1000 | 网页优先、视频优先、美国优选 | ALIILAPRO/v2ray、farshid78/all |
| 美国 1-3MB/s d6f5e2 | US | 可用 | 2.381 | 2.381 / 2.416 / 2.370 | 5/5 | 735 | 766 | 网页优先、视频优先、美国优选 | farshid78/all |
| 美国 1-3MB/s e8c05c | US | 可用 | 2.360 | 2.497 / 2.360 / 2.275 | 5/5 | 797 | 827 | 网页优先、视频优先、美国优选 | farshid78/all |
| 美国 1-3MB/s 18662a | US | 可用 | 1.932 | 1.932 / 1.932 / 2.081 | 5/5 | 907 | 952 | 网页优先、美国优选 | Ruk1ng001/clash、Ruk1ng001/v2ray、ALIILAPRO/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s 7f3351 | US | 可用 | 1.736 | 2.207 / 1.730 / 1.736 | 5/5 | 687 | 765 | 网页优先、美国优选 | free18/v2ray、mfuu/sub.yaml、mfuu/sub、node-sub-zixf |
| 美国 1-3MB/s 1c978f | US | 可用 | 1.796 | 1.657 / 1.796 / 2.217 | 5/5 | 719 | 780 | 网页优先、美国优选 | ermaozi/get_subscribe、free18/v2ray、ermaozi/v2ray、node-sub-zixf、farshid78/all、mahdibland/merged |
| 美国 1-3MB/s 5fb643 | US | 可用 | 1.754 | 1.571 / 1.882 / 1.754 | 5/5 | 985 | 1000 | 网页优先、美国优选 | node-sub-zixf、farshid78/all |
| 美国 1-3MB/s 39d742 | US | 可用 | 1.882 | 1.882 / 1.547 / 1.939 | 5/5 | 843 | 859 | 网页优先、美国优选 | farshid78/all |
| 美国 1-3MB/s 48312f | US | 可用 | 1.766 | 1.766 / 1.869 / 1.547 | 5/5 | 797 | 811 | 网页优先、美国优选 | peasoft/NoMoreWalls、ermaozi/get_subscribe、cgp/list.yml、cgp/list.txt、ermaozi/v2ray、peasoft/raw.txt、node-sub-zixf、farshid78/all、mahdibland/merged |
| 美国 1-3MB/s 8eeb1c | US | 可用 | 1.917 | 2.048 / 1.917 / 1.323 | 5/5 | 734 | 766 | 网页优先、美国优选 | farshid78/all |
| 美国 1-3MB/s 6eeca8 | US | 可用 | 2.723 | 2.829 / 2.723 / 0.837 | 5/5 | 922 | 983 | 网页优先 | farshid78/all |
| 美国 3-6MB/s 7e6d95 | US | 可用 | 3.200 | 3.346 / 3.200 / 3.141 | 5/5 | 1015 | 969 | 视频优先、美国优选 | 上代复测、Barabama/merged、ermaozi/get_subscribe、Ruk1ng001/clash、zhangkai/passcro、mahdibland/merged |
| 美国 1-3MB/s 31c973 | US | 可用 | 2.599 | 2.599 / 2.652 / 2.535 | 5/5 | 922 | 1015 | 视频优先、美国优选 | ermaozi/get_subscribe、ALIILAPRO/v2ray、ermaozi/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s 2ad6e2 | US | 可用 | 2.415 | 2.498 / 2.370 / 2.415 | 5/5 | 1016 | 1032 | 视频优先、美国优选 | ermaozi/get_subscribe、ALIILAPRO/v2ray、ermaozi/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s f99e21 | US | 可用 | 2.216 | 2.170 / 2.216 / 2.626 | 5/5 | 1078 | 1047 | 视频优先、美国优选 | ermaozi/get_subscribe、ALIILAPRO/v2ray、ermaozi/v2ray、node-sub-zixf、farshid78/all |
| 美国 1-3MB/s e3a32f | US | 可用 | 2.107 | 2.107 / 2.275 / 2.099 | 5/5 | 1046 | 1047 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 5882b4 | US | 可用 | 2.107 | 2.226 / 2.107 / 2.082 | 5/5 | 1047 | 1046 | 视频优先、美国优选 | 上代复测、Barabama/merged |
| 美国 1-3MB/s 55e5dd | US | 可用 | 2.098 | 2.098 / 2.099 / 2.072 | 5/5 | 1047 | 1077 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 518e03 | US | 可用 | 2.082 | 2.048 / 2.142 / 2.082 | 5/5 | 1000 | 1062 | 视频优先、美国优选 | 上代复测 |
| 美国 1-3MB/s bd7b13 | US | 可用 | 2.073 | 2.197 / 2.073 / 2.048 | 5/5 | 1062 | 1093 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 6b31c0 | US | 可用 | 2.057 | 2.048 / 2.057 / 2.197 | 5/5 | 1047 | 1030 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s b59586 | US | 可用 | 2.197 | 2.197 / 2.032 / 2.216 | 5/5 | 1047 | 1078 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s faf754 | US | 可用 | 2.142 | 2.142 / 2.032 / 2.197 | 5/5 | 1047 | 1063 | 视频优先、美国优选 | 上代复测 |
| 美国 1-3MB/s 8c441a | US | 可用 | 2.081 | 2.081 / 2.098 / 2.032 | 5/5 | 1063 | 1108 | 视频优先、美国优选 | 上代复测 |
| 美国 1-3MB/s ded36b | US | 可用 | 2.040 | 2.031 / 2.040 / 2.170 | 5/5 | 1031 | 1063 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 7406cb | US | 可用 | 2.143 | 2.143 / 2.245 / 2.008 | 5/5 | 1047 | 1063 | 视频优先、美国优选 | 上代复测、Barabama/merged |
| 美国 1-3MB/s 48fa67 | US | 可用 | 2.107 | 2.007 / 2.107 / 2.286 | 5/5 | 1031 | 1046 | 视频优先、美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 3410b9 | US | 可用 | 2.072 | 2.000 / 2.107 / 2.072 | 5/5 | 1016 | 1094 | 视频优先、美国优选 | recent_pool_retest |
| 美国 1-3MB/s 12a108 | US | 可用 | 2.048 | 2.048 / 1.977 / 2.081 | 5/5 | 1031 | 1062 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s 73572c | US | 可用 | 2.032 | 2.032 / 1.969 / 2.082 | 5/5 | 1032 | 1031 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s e4d245 | US | 可用 | 2.064 | 1.946 / 2.116 / 2.064 | 5/5 | 1031 | 1046 | 美国优选 | 上代复测 |
| 美国 1-3MB/s fb5e2f | US | 可用 | 2.040 | 1.925 / 2.040 / 2.151 | 5/5 | 1031 | 1078 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s b91c8c | US | 可用 | 1.962 | 1.896 / 1.962 / 2.124 | 5/5 | 1046 | 1015 | 美国优选 | 上代复测、Ruk1ng001/clash |
| 美国 1-3MB/s 92bc2e | US | 可用 | 1.855 | 2.032 / 1.855 / 1.816 | 5/5 | 1047 | 1046 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s bdedf5 | US | 可用 | 2.073 | 2.073 / 2.107 / 1.646 | 5/5 | 1063 | 983 | 美国优选 | 上代复测、Barabama/merged、Ruk1ng001/clash |
| 美国 1-3MB/s fcb9f6 | US | 可用 | 1.533 | 1.684 / 1.471 / 1.533 | 5/5 | 1172 | 1125 | 美国优选 | Ruk1ng001/clash |
| 美国 1-3MB/s 515fa4 | US | 可用 | 1.724 | 1.407 / 1.724 / 2.133 | 5/5 | 1093 | 1125 | 美国优选 | Surfboardv2ray/tg、MohammadBahemmat/all |
| 美国 1-3MB/s 4cbb54 | US | 可用 | 1.615 | 1.615 / 2.151 / 1.377 | 5/5 | 1235 | 1157 | 美国优选 | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 美国 1-3MB/s b34f5e | US | 可用 | 1.506 | 1.519 / 1.293 / 1.506 | 5/5 | 1094 | 1109 | 美国优选 | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ALIILAPRO/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、farshid78/all、snakem982/source、MohammadBahemmat/all |
| 美国 1-3MB/s d44bf3 | US | 可用 | 2.256 | 2.256 / 2.426 / 1.753 | 5/5 | 1297 | 1329 | 美国优选 | 上代复测、Barabama/merged |
| 美国 1-3MB/s 756e4d | US | 可用 | 1.712 | 1.556 / 1.712 / 1.760 | 5/5 | 1265 | 1250 | 美国优选 | Ruk1ng001/clash |
| 美国 1-3MB/s 517ac1 | US | 可用 | 1.630 | 1.528 / 1.630 / 1.646 | 5/5 | 1562 | 1561 | — | recent_pool_retest |
| 美国 1-3MB/s b7b3ba | US | 可用 | 2.370 | 1.631 / 2.370 / 2.599 | 5/5 | 1063 | 1812 | — | 上代复测 |
| 美国 1-3MB/s cb24ca | US | 可用 | 2.498 | 2.738 / 2.498 / 0.499 | 5/5 | 907 | 983 | — | peasoft/NoMoreWalls、cgp/list.yml、cgp/list.txt、Surfboardv2ray/tg、ALIILAPRO/v2ray、peasoft/raw.txt、roosterkid/vless、node-sub-zixf、farshid78/all、snakem982/source、MohammadBahemmat/all |
| 美国 1-3MB/s 57f806 | US | 可用 | 2.626 | 0.000 / 2.667 / 2.626 | 5/5 | 906 | 983 | — | farshid78/all |
| 美国 3-6MB/s cf30e3 | US | 不通 | 3.180 | 3.180 / 3.141 / 3.283 | 5/5 | 1234 | — | — | Barabama/merged、Barabama/cfmem、ermaozi01/clash、Ruk1ng001/clash、Surfboardv2ray/tg、ALIILAPRO/v2ray、Barabama/merged.txt、farshid78/all、MohammadBahemmat/all、mahdibland/merged |
| 美国 3-6MB/s d760cb | US | 不通 | 3.368 | 3.390 / 2.667 / 3.368 | 5/5 | 1171 | — | — | 上代复测、Barabama/merged |
| 越南 1-3MB/s 3653ef | VN | 可用 | 2.040 | 2.048 / 2.040 / 1.855 | 5/5 | 1390 | 1422 | — | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 越南 1-3MB/s e30c86 | VN | 可用 | 1.848 | 1.848 / 1.492 / 1.939 | 5/5 | 1375 | 1453 | — | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 越南 <1MB/s 534074 | VN | 可用 | 0.783 | 1.125 / 0.783 / 0.552 | 5/5 | 1406 | 1422 | — | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |
| 越南 <1MB/s 4d435d | VN | 不通 | 0.691 | 0.826 / 0.646 / 0.691 | 5/5 | 1375 | — | — | 上代复测、Barabama/merged、longyang1233/clash、Ruk1ng001/clash |

## 淘汰统计

{"slow_or_download_unstable": 45, "final_recheck_failed": 1, "runtime_untested": 157, "invalid_config": 50, "prescreen_skipped_dead_endpoint": 5226, "prescreen_failed": 13205, "connection_or_region_failed": 45, "exit_in_excluded_region": 6}

下载测试累计读取 5361203246 字节。
URI 保守导出 59 个，无法无损表达 154 个；完整节点以 YAML 为准。
其中 v2rayN 可导入 59 个（亚洲 15 个）；http 类节点 v2rayN 不支持该协议，只保留在 YAML 中。
本轮按出口地区排除 0 个（排除地区：CN）。
