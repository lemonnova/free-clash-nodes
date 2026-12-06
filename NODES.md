# 节点明细

全部节点都通过了两道实测：**真实出网**（经该节点访问 `cloudflare.com/cdn-cgi/trace`，
读取服务端返回的 `loc=` 得到真实出口国，而不是相信节点名）+ **带宽实测**
（经该节点下载 10 MB 文件，记录真实字节数与耗时）。

| 节点 | 真实出口 | 带宽 | 延迟 | 协议 | 出口 IP |
|---|---|---|---|---|---|
| SG-01 ／ 3.0MB/s ／ 265ms | SG | 3.01 MB/s | 265ms | trojan | 38.244.148.146 |
| HK-01 ／ 1.5MB/s ／ 59ms | HK | 1.51 MB/s | 59ms | anytls | 203.218.76.22 |
| HK-02 ／ 1.5MB/s ／ 53ms | HK | 1.48 MB/s | 53ms | anytls | 112.118.37.232 |
| SG-02 ／ 1.5MB/s ／ 403ms | SG | 1.47 MB/s | 403ms | vless | 2407:d840:51:1::20a |
| TW-01 ／ 1.0MB/s ／ 98ms | TW | 0.98 MB/s | 98ms | anytls | 220.130.58.136 |
| TW-02 ／ 0.9MB/s ／ 80ms | TW | 0.88 MB/s | 80ms | anytls | 211.22.180.127 |
| TW-03 ／ 0.9MB/s ／ 89ms | TW | 0.88 MB/s | 89ms | anytls | 111.247.41.5 |
| HK-03 ／ 0.2MB/s ／ 104ms | HK | 0.20 MB/s | 104ms | vless | 200.181.82.226 |
| DE-01 ／ 3.6MB/s ／ 231ms | DE | 3.62 MB/s | 231ms | ss | 163.123.193.23 |
| FR-01 ／ 3.3MB/s ／ 269ms | FR | 3.34 MB/s | 269ms | anytls | 62.210.124.132 |
| DE-02 ／ 3.3MB/s ／ 241ms | DE | 3.29 MB/s | 241ms | ss | 163.123.193.4 |
| NL-01 ／ 2.8MB/s ／ 204ms | NL | 2.83 MB/s | 204ms | vless | 192.142.8.101 |
| SE-01 ／ 2.8MB/s ／ 246ms | SE | 2.77 MB/s | 246ms | vless | 192.142.23.45 |
| EE-01 ／ 2.5MB/s ／ 241ms | EE | 2.54 MB/s | 241ms | vless | 94.159.98.82 |
| CH-01 ／ 2.5MB/s ／ 277ms | CH | 2.52 MB/s | 277ms | vless | 94.26.35.141 |
| NL-02 ／ 2.5MB/s ／ 204ms | NL | 2.48 MB/s | 204ms | vless | 164.37.224.239 |
| NL-03 ／ 2.5MB/s ／ 273ms | NL | 2.51 MB/s | 273ms | trojan | 82.22.146.190 |
| GB-01 ／ 2.5MB/s ／ 361ms | GB | 2.49 MB/s | 361ms | trojan | 89.125.212.188 |
| ES-01 ／ 2.5MB/s ／ 388ms | ES | 2.48 MB/s | 388ms | vless | 76.164.203.38 |
| RU-01 ／ 2.4MB/s ／ 362ms | RU | 2.37 MB/s | 362ms | vless | 2a09:bac5:5157:18fa::27d:112 |
| CN-01 ／ 2.5MB/s ／ 610ms | CN | 2.46 MB/s | 610ms | wireguard | 104.28.251.46 |
| CN-02 ／ 2.5MB/s ／ 626ms | CN | 2.46 MB/s | 626ms | wireguard | 104.28.208.136 |
| NL-04 ／ 2.2MB/s ／ 203ms | NL | 2.23 MB/s | 203ms | ss | 2a00:b703:fff1:209::1 |
| FR-02 ／ 2.2MB/s ／ 261ms | FR | 2.25 MB/s | 261ms | vless | 51.255.161.43 |
| DE-03 ／ 2.0MB/s ／ 277ms | DE | 1.97 MB/s | 277ms | vless | 104.28.164.226 |
| RU-02 ／ 1.8MB/s ／ 367ms | RU | 1.80 MB/s | 367ms | vless | 2a09:bac5:5157:18fa::27d:112 |
| US-01 ／ 1.8MB/s ／ 285ms | US | 1.76 MB/s | 285ms | vmess | 172.245.106.236 |
| US-02 ／ 1.8MB/s ／ 287ms | US | 1.75 MB/s | 287ms | vmess | 204.28.128.31 |
| DE-04 ／ 1.7MB/s ／ 295ms | DE | 1.71 MB/s | 295ms | trojan | 217.217.222.229 |
| US-03 ／ 1.6MB/s ／ 383ms | US | 1.64 MB/s | 383ms | vmess | 172.245.106.236 |
| DE-05 ／ 1.6MB/s ／ 242ms | DE | 1.58 MB/s | 242ms | ss | 163.123.193.24 |
| DE-06 ／ 1.2MB/s ／ 204ms | DE | 1.19 MB/s | 204ms | vless | 185.255.115.58 |
| US-04 ／ 1.2MB/s ／ 378ms | US | 1.23 MB/s | 378ms | hysteria | 198.200.57.141 |
| US-05 ／ 1.3MB/s ／ 582ms | US | 1.26 MB/s | 582ms | trojan | 108.181.5.183 |
| SE-02 ／ 1.2MB/s ／ 297ms | SE | 1.18 MB/s | 297ms | vless | 136.148.211.30 |
| US-06 ／ 1.3MB/s ／ 888ms | US | 1.31 MB/s | 888ms | anytls | 186.241.66.95 |
| US-07 ／ 1.1MB/s ／ 365ms | US | 1.13 MB/s | 365ms | hysteria | 2605:7280:7::2000:1202 |
| NL-05 ／ 1.0MB/s ／ 259ms | NL | 1.00 MB/s | 259ms | vless | 50.7.216.170 |
| US-08 ／ 0.9MB/s ／ 523ms | US | 0.95 MB/s | 523ms | vless | 173.214.164.110 |
| SE-03 ／ 0.7MB/s ／ 294ms | SE | 0.70 MB/s | 294ms | vless | 143.14.50.248 |
| CH-02 ／ 0.6MB/s ／ 310ms | CH | 0.58 MB/s | 310ms | vless | 94.26.35.58 |
| DE-07 ／ 0.5MB/s ／ 349ms | DE | 0.45 MB/s | 349ms | vless | 31.56.7.121 |
| FR-03 ／ 0.4MB/s ／ 406ms | FR | 0.44 MB/s | 406ms | hysteria | 62.210.124.132 |
| US-09 ／ 0.3MB/s ／ 215ms | US | 0.28 MB/s | 215ms | vless | 191.101.44.113 |
| NL-06 ／ 0.3MB/s ／ 355ms | NL | 0.27 MB/s | 355ms | vless | 82.27.77.227 |
| FI-01 ／ 0.3MB/s ／ 1542ms | FI | 0.32 MB/s | 1542ms | hysteria2 | 48.102.201.212 |
| PL-01 ／ 0.2MB/s ／ 447ms | PL | 0.25 MB/s | 447ms | vless | 82.139.231.3 |
| DE-08 ／ 0.7MB/s ／ 6485ms | DE | 0.72 MB/s | 6485ms | vless | 185.255.115.58 |
| US-10 ／ 0.2MB/s ／ 186ms | US | 0.19 MB/s | 186ms | hysteria | 137.175.82.40 |
| US-11 ／ 0.2MB/s ／ 248ms | US | 0.19 MB/s | 248ms | hysteria | 137.175.82.40 |
| NL-07 ／ 0.1MB/s ／ 293ms | NL | 0.12 MB/s | 293ms | vless | 165.231.99.10 |
| NL-08 ／ 0.1MB/s ／ 600ms | NL | 0.07 MB/s | 600ms | vless | 164.37.224.223 |
| CA-01 ／ 0.1MB/s ／ 347ms | CA | 0.06 MB/s | 347ms | anytls | 147.5.101.69 |
| NL-09 ／ 0.1MB/s ／ 894ms | NL | 0.06 MB/s | 894ms | vless | 193.233.127.62 |

## 亚洲汇总

| 地区 | 数量 | 最快节点 |
|---|---|---|
| 🇭🇰 香港 | 3 | HK-01 ／ 1.5MB/s ／ 59ms （1.51 MB/s） |
| 🇸🇬 新加坡 | 2 | SG-01 ／ 3.0MB/s ／ 265ms （3.01 MB/s） |
| 🇯🇵 日本 | 0 | **本轮无可用节点** |
| 🇰🇷 韩国 | 0 | **本轮无可用节点** |
| 🇹🇼 台湾 | 3 | TW-01 ／ 1.0MB/s ／ 98ms （0.98 MB/s） |
| 🇲🇴 澳门 | 0 | **本轮无可用节点** |

> 日本 / 韩国为空不是没找源：89 个 JP/KR 订阅 URL 里只有 6 个可用，
> 从中凑出 125 个候选，逐个真实出网 **0/125**；韩国在全量 5305 个候选里也只捞到 1 个
> 0.34 MB/s 的 hysteria2，且它在严格复测里同样握手失败。详见 README 第 3 节。
