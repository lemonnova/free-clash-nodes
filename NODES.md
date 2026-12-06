# 节点明细（全部实测）

每个节点都跑过两步独立验证：**真实出网**（`cloudflare.com/cdn-cgi/trace` 读出口国和 IP）与 **真实下行**（`speed.cloudflare.com` 下载 8MB，3 轮取中位数）。节点名里的地区是实测出口国，不是原始订阅里写的地区。

**保留 125 个 / 淘汰 101 个。** 淘汰标准：没有真实出网，或 3 轮里少于 2 轮真的下载到字节，或中位下行 < 0.1 MB/s。

**地区分布：** 🇺🇸US 27 · 🇷🇴RO 25 · 🇳🇱NL 18 · 🇩🇪DE 13 · 🇫🇷FR 10 · 🇭🇰HK 6 · 🇹🇼TW 4 · 🇱🇹LT 3 · 🇸🇪SE 3 · 🇯🇵JP 2 · 🇰🇷KR 2 · 🇸🇬SG 2 · 🇹🇭TH 2 · 🇨🇳CN 1 · 🇫🇮FI 1 · 🇮🇱IL 1 · 🇮🇹IT 1 · 🇲🇽MX 1 · 🇵🇱PL 1 · 🇷🇺RU 1 · 🇹🇷TR 1

| 节点 | 真实出口 | 中位下行 | 三轮下行 (MB/s) | 协议 | 出口 IP |
|---|---|---|---|---|---|
| CN-01 [2.83MB/s] | 🇨🇳 CN | **2.83 MB/s** | 2.83 / 2.59 / 3.14 | wireguard | 104.28.208.136 |
| DE-01 [2.77MB/s] | 🇩🇪 DE | **2.77 MB/s** | 1.16 / 3.14 / 2.77 | hysteria2 | 31.77.8.4 |
| DE-02 [2.69MB/s] | 🇩🇪 DE | **2.69 MB/s** | 2.62 / 2.69 / 2.92 | vless | 185.255.115.58 |
| DE-03 [1.79MB/s] | 🇩🇪 DE | **1.79 MB/s** | 1.80 / 1.57 / 1.79 | http | 158.173.154.1 |
| DE-04 [1.74MB/s] | 🇩🇪 DE | **1.74 MB/s** | 1.91 / 1.67 / 1.74 | http | 158.173.154.5 |
| DE-05 [1.68MB/s] | 🇩🇪 DE | **1.68 MB/s** | 1.68 / 1.60 / 1.75 | http | 158.173.154.4 |
| DE-06 [1.57MB/s] | 🇩🇪 DE | **1.57 MB/s** | 1.71 / 1.57 / 1.47 | http | 158.173.154.3 |
| DE-07 [0.33MB/s] | 🇩🇪 DE | **0.33 MB/s** | 0.33 / 0.06 / 0.37 | vless | 185.255.115.58 |
| DE-08 [0.26MB/s] | 🇩🇪 DE | **0.26 MB/s** | 0.33 / 0.23 / 0.26 | ss | 163.123.193.23 |
| DE-09 [0.20MB/s] | 🇩🇪 DE | **0.20 MB/s** | 0.18 / 0.21 | ss | 163.123.193.23 |
| DE-10 [0.20MB/s] | 🇩🇪 DE | **0.20 MB/s** | 0.11 / 0.30 | ss | 163.123.193.23 |
| DE-11 [0.19MB/s] | 🇩🇪 DE | **0.19 MB/s** | 0.19 / 0.22 / 0.12 | ss | 163.123.193.23 |
| DE-12 [0.19MB/s] | 🇩🇪 DE | **0.19 MB/s** | 0.22 / 0.16 | ss | 163.123.193.23 |
| DE-13 [0.11MB/s] | 🇩🇪 DE | **0.11 MB/s** | 0.12 / 0.10 | ss | 163.123.193.24 |
| FI-01 [4.94MB/s] | 🇫🇮 FI | **4.94 MB/s** | 1.85 / 4.94 / 5.46 | hysteria2 | 104.28.254.18 |
| FR-01 [2.69MB/s] | 🇫🇷 FR | **2.69 MB/s** | 2.46 / 2.91 / 2.69 | vless | 108.165.186.38 |
| FR-02 [2.41MB/s] | 🇫🇷 FR | **2.41 MB/s** | 2.32 / 2.41 / 2.98 | vless | 51.75.127.75 |
| FR-03 [2.35MB/s] | 🇫🇷 FR | **2.35 MB/s** | 1.19 / 3.25 / 2.35 | anytls | 62.210.124.132 |
| FR-04 [2.33MB/s] | 🇫🇷 FR | **2.33 MB/s** | 2.33 / 1.24 / 2.51 | vless | 51.75.127.75 |
| FR-05 [2.32MB/s] | 🇫🇷 FR | **2.32 MB/s** | 2.33 / 2.10 / 2.32 | http | 87.98.174.157 |
| FR-06 [2.21MB/s] | 🇫🇷 FR | **2.21 MB/s** | 2.21 / 2.24 / 1.34 | vless | 51.255.37.164 |
| FR-07 [2.18MB/s] | 🇫🇷 FR | **2.18 MB/s** | 2.18 / 2.02 / 2.53 | http | 87.98.174.157 |
| FR-08 [1.95MB/s] | 🇫🇷 FR | **1.95 MB/s** | 1.73 / 1.95 / 2.33 | vless | 51.255.37.164 |
| FR-09 [1.84MB/s] | 🇫🇷 FR | **1.84 MB/s** | 2.05 / 1.84 / 1.64 | vless | 51.255.37.164 |
| FR-10 [0.15MB/s] | 🇫🇷 FR | **0.15 MB/s** | 0.12 / 0.18 / 0.15 | hysteria | 62.210.124.132 |
| HK-01 [7.92MB/s] | 🇭🇰 HK | **7.92 MB/s** | 2.14 / 11.46 / 7.92 | hysteria2 | 45.196.221.235 |
| HK-02 [4.63MB/s] | 🇭🇰 HK | **4.63 MB/s** | 1.34 / 4.63 / 5.29 | hysteria2 | 45.196.221.235 |
| HK-03 [2.61MB/s] | 🇭🇰 HK | **2.61 MB/s** | 1.17 / 2.61 / 3.41 | hysteria2 | 45.196.221.235 |
| HK-04 [2.21MB/s] | 🇭🇰 HK | **2.21 MB/s** | 1.08 / 2.21 / 2.51 | hysteria2 | 45.196.221.235 |
| HK-05 [0.60MB/s] | 🇭🇰 HK | **0.60 MB/s** | 0.25 / 0.60 / 6.10 | anytls | 203.218.76.22 |
| HK-06 [0.57MB/s] | 🇭🇰 HK | **0.57 MB/s** | 0.79 / 0.47 / 0.57 | anytls | 112.118.37.232 |
| IL-01 [1.40MB/s] | 🇮🇱 IL | **1.40 MB/s** | 1.40 / 1.73 / 0.99 | http | 62.90.77.18 |
| IT-01 [1.32MB/s] | 🇮🇹 IT | **1.32 MB/s** | 1.60 / 1.05 | socks5 | 69.16.157.245 |
| JP-01 [2.51MB/s] | 🇯🇵 JP | **2.51 MB/s** | 2.27 / 2.88 / 2.51 | socks5 | 103.248.150.238 |
| JP-02 [0.69MB/s] | 🇯🇵 JP | **0.69 MB/s** | 0.69 / 0.63 / 1.08 | http | 2602:f864:222:a001:be24:11ff:fee4:b90a |
| KR-01 [0.73MB/s] | 🇰🇷 KR | **0.73 MB/s** | 0.40 / 0.73 / 0.74 | vless | 151.245.106.49 |
| KR-02 [0.43MB/s] | 🇰🇷 KR | **0.43 MB/s** | 0.41 / 0.56 / 0.43 | vless | 151.245.106.49 |
| LT-01 [1.92MB/s] | 🇱🇹 LT | **1.92 MB/s** | 1.92 / 1.51 / 1.96 | vless | 138.124.65.101 |
| LT-02 [1.06MB/s] | 🇱🇹 LT | **1.06 MB/s** | 1.06 / 0.29 / 1.24 | vless | 138.124.65.101 |
| LT-03 [0.97MB/s] | 🇱🇹 LT | **0.97 MB/s** | 0.97 / 1.39 / 0.49 | vless | 138.124.65.101 |
| MX-01 [0.26MB/s] | 🇲🇽 MX | **0.26 MB/s** | 0.06 / 0.26 / 0.34 | socks5 | 144.225.47.8 |
| NL-01 [2.09MB/s] | 🇳🇱 NL | **2.09 MB/s** | 2.10 / 1.43 / 2.09 | http | 185.246.153.42 |
| NL-02 [1.87MB/s] | 🇳🇱 NL | **1.87 MB/s** | 1.87 / 1.51 / 1.95 | http | 84.17.47.146 |
| NL-03 [1.83MB/s] | 🇳🇱 NL | **1.83 MB/s** | 1.60 / 1.90 / 1.83 | http | 84.17.47.123 |
| NL-04 [1.76MB/s] | 🇳🇱 NL | **1.76 MB/s** | 1.54 / 1.81 / 1.76 | http | 84.17.47.146 |
| NL-05 [1.71MB/s] | 🇳🇱 NL | **1.71 MB/s** | 1.71 / 0.69 / 1.80 | http | 84.17.47.124 |
| NL-06 [1.69MB/s] | 🇳🇱 NL | **1.69 MB/s** | 2.08 / 0.85 / 1.69 | vless | 192.142.8.99 |
| NL-07 [1.67MB/s] | 🇳🇱 NL | **1.67 MB/s** | 1.66 / 1.67 / 1.77 | http | 84.17.47.148 |
| NL-08 [1.64MB/s] | 🇳🇱 NL | **1.64 MB/s** | 1.75 / 0.51 / 1.64 | http | 84.17.47.149 |
| NL-09 [1.62MB/s] | 🇳🇱 NL | **1.62 MB/s** | 1.62 / 1.65 / 1.47 | http | 84.17.47.126 |
| NL-10 [1.60MB/s] | 🇳🇱 NL | **1.60 MB/s** | 1.62 / 1.60 / 1.56 | http | 84.17.47.147 |
| NL-11 [1.59MB/s] | 🇳🇱 NL | **1.59 MB/s** | 1.65 / 0.48 / 1.59 | http | 84.17.47.123 |
| NL-12 [1.59MB/s] | 🇳🇱 NL | **1.59 MB/s** | 1.47 / 1.61 / 1.59 | http | 5.255.118.82 |
| NL-13 [1.55MB/s] | 🇳🇱 NL | **1.55 MB/s** | 1.26 / 1.55 / 1.89 | http | 84.17.47.149 |
| NL-14 [1.35MB/s] | 🇳🇱 NL | **1.35 MB/s** | 0.84 / 1.35 / 1.68 | http | 84.17.47.147 |
| NL-15 [1.00MB/s] | 🇳🇱 NL | **1.00 MB/s** | 1.21 / 0.55 / 1.00 | http | 51.158.243.91 |
| NL-16 [0.82MB/s] | 🇳🇱 NL | **0.82 MB/s** | 0.82 / 0.64 / 1.59 | http | 84.17.47.125 |
| NL-17 [0.27MB/s] | 🇳🇱 NL | **0.27 MB/s** | 0.27 / 0.13 / 0.35 | http | 84.17.47.148 |
| NL-18 [0.15MB/s] | 🇳🇱 NL | **0.15 MB/s** | 0.48 / 0.15 / 0.10 | vless | 82.27.77.227 |
| PL-01 [3.27MB/s] | 🇵🇱 PL | **3.27 MB/s** | 1.77 / 4.31 / 3.27 | vless | 185.225.191.147 |
| RO-01 [2.36MB/s] | 🇷🇴 RO | **2.36 MB/s** | 2.90 / 2.36 / 2.05 | http | 193.176.84.27 |
| RO-02 [2.01MB/s] | 🇷🇴 RO | **2.01 MB/s** | 2.01 / 1.87 / 2.36 | http | 193.176.84.31 |
| RO-03 [1.98MB/s] | 🇷🇴 RO | **1.98 MB/s** | 1.98 / 0.40 / 2.33 | http | 193.176.84.25 |
| RO-04 [1.91MB/s] | 🇷🇴 RO | **1.91 MB/s** | 1.99 / 1.91 / 0.46 | http | 193.176.84.19 |
| RO-05 [1.90MB/s] | 🇷🇴 RO | **1.90 MB/s** | 1.91 / 1.38 / 1.90 | http | 193.176.84.20 |
| RO-06 [1.89MB/s] | 🇷🇴 RO | **1.89 MB/s** | 0.77 / 1.89 / 2.14 | http | 193.176.84.21 |
| RO-07 [1.88MB/s] | 🇷🇴 RO | **1.88 MB/s** | 1.88 / 1.92 / 1.45 | http | 193.176.84.36 |
| RO-08 [1.83MB/s] | 🇷🇴 RO | **1.83 MB/s** | 2.08 / 1.83 / 1.77 | http | 193.176.84.30 |
| RO-09 [1.69MB/s] | 🇷🇴 RO | **1.69 MB/s** | 2.40 / 1.69 / 0.46 | http | 193.176.84.33 |
| RO-10 [1.65MB/s] | 🇷🇴 RO | **1.65 MB/s** | 1.56 / 1.65 / 1.85 | http | 193.176.84.27 |
| RO-11 [1.50MB/s] | 🇷🇴 RO | **1.50 MB/s** | 1.26 / 1.50 / 2.04 | http | 193.176.84.26 |
| RO-12 [1.47MB/s] | 🇷🇴 RO | **1.47 MB/s** | 2.06 / 1.38 / 1.47 | http | 193.176.84.24 |
| RO-13 [1.39MB/s] | 🇷🇴 RO | **1.39 MB/s** | 0.19 / 1.39 / 2.05 | http | 193.176.84.23 |
| RO-14 [1.33MB/s] | 🇷🇴 RO | **1.33 MB/s** | 1.33 / 2.03 / 0.54 | http | 193.176.84.25 |
| RO-15 [1.32MB/s] | 🇷🇴 RO | **1.32 MB/s** | 0.52 / 1.32 / 1.62 | http | 193.176.84.34 |
| RO-16 [1.29MB/s] | 🇷🇴 RO | **1.29 MB/s** | 1.53 / 1.29 / 0.17 | http | 193.176.84.31 |
| RO-17 [1.19MB/s] | 🇷🇴 RO | **1.19 MB/s** | 1.15 / 1.99 / 1.19 | http | 193.176.84.37 |
| RO-18 [1.01MB/s] | 🇷🇴 RO | **1.01 MB/s** | 1.01 / 1.50 / 0.84 | http | 193.176.84.35 |
| RO-19 [0.95MB/s] | 🇷🇴 RO | **0.95 MB/s** | 0.95 / 1.21 / 0.48 | http | 193.176.84.34 |
| RO-20 [0.92MB/s] | 🇷🇴 RO | **0.92 MB/s** | 0.92 / 1.66 / 0.66 | http | 193.176.84.36 |
| RO-21 [0.82MB/s] | 🇷🇴 RO | **0.82 MB/s** | 0.82 / 0.73 / 1.79 | http | 193.176.84.39 |
| RO-22 [0.79MB/s] | 🇷🇴 RO | **0.79 MB/s** | 0.79 / 2.01 / 0.36 | http | 193.176.84.26 |
| RO-23 [0.74MB/s] | 🇷🇴 RO | **0.74 MB/s** | 0.74 / 0.35 / 1.46 | http | 193.176.84.23 |
| RO-24 [0.51MB/s] | 🇷🇴 RO | **0.51 MB/s** | 0.51 / 0.09 / 1.38 | http | 193.176.84.33 |
| RO-25 [0.32MB/s] | 🇷🇴 RO | **0.32 MB/s** | 1.65 / 0.32 / 0.19 | http | 193.176.84.40 |
| RU-01 [1.81MB/s] | 🇷🇺 RU | **1.81 MB/s** | 1.76 / 1.81 / 1.93 | http | 2a00:b700::5:6b |
| SE-01 [2.14MB/s] | 🇸🇪 SE | **2.14 MB/s** | 2.14 / 2.27 / 1.89 | vless | 136.148.211.30 |
| SE-02 [0.40MB/s] | 🇸🇪 SE | **0.40 MB/s** | 0.40 / 0.37 / 0.43 | vless | 143.14.50.248 |
| SE-03 [0.21MB/s] | 🇸🇪 SE | **0.21 MB/s** | 0.13 / 0.21 / 0.25 | vless | 143.14.50.248 |
| SG-01 [3.12MB/s] | 🇸🇬 SG | **3.12 MB/s** | 3.12 / 2.79 / 3.69 | http | 178.171.23.238 |
| SG-02 [0.13MB/s] | 🇸🇬 SG | **0.13 MB/s** | 0.13 / 0.14 / 0.13 | http | 154.26.139.24 |
| TH-01 [4.61MB/s] | 🇹🇭 TH | **4.61 MB/s** | 4.69 / 4.61 / 4.02 | socks5 | 103.14.164.202 |
| TH-02 [0.21MB/s] | 🇹🇭 TH | **0.21 MB/s** | 0.21 / 0.09 / 0.36 | socks5 | 87.84.49.245 |
| TR-01 [0.44MB/s] | 🇹🇷 TR | **0.44 MB/s** | 1.12 / 0.44 / 0.30 | ss | 194.87.41.228 |
| TW-01 [1.15MB/s] | 🇹🇼 TW | **1.15 MB/s** | 1.27 / 1.15 / 1.15 | anytls | 60.249.85.31 |
| TW-02 [0.87MB/s] | 🇹🇼 TW | **0.87 MB/s** | 0.79 / 0.88 / 0.87 | anytls | 61.224.88.170 |
| TW-03 [0.48MB/s] | 🇹🇼 TW | **0.48 MB/s** | 0.52 / 0.14 / 0.48 | http | 61.223.106.68 |
| TW-04 [0.36MB/s] | 🇹🇼 TW | **0.36 MB/s** | 0.40 / 0.36 / 0.26 | anytls | 220.130.58.136 |
| US-01 [3.28MB/s] | 🇺🇸 US | **3.28 MB/s** | 3.28 / 3.11 / 3.33 | http | 2606:4700:7:: |
| US-02 [3.23MB/s] | 🇺🇸 US | **3.23 MB/s** | 2.99 / 3.24 / 3.23 | http | 2606:4700:7:: |
| US-03 [2.74MB/s] | 🇺🇸 US | **2.74 MB/s** | 2.98 / 2.47 / 2.74 | vmess | 107.175.54.116 |
| US-04 [2.65MB/s] | 🇺🇸 US | **2.65 MB/s** | 2.44 / 2.65 / 2.71 | vmess | 107.175.54.116 |
| US-05 [2.51MB/s] | 🇺🇸 US | **2.51 MB/s** | 2.31 / 2.51 / 2.56 | http | 138.199.35.201 |
| US-06 [2.21MB/s] | 🇺🇸 US | **2.21 MB/s** | 2.73 / 1.83 / 2.21 | http | 138.199.35.204 |
| US-07 [2.19MB/s] | 🇺🇸 US | **2.19 MB/s** | 2.15 / 2.27 / 2.19 | http | 138.199.35.214 |
| US-08 [2.17MB/s] | 🇺🇸 US | **2.17 MB/s** | 2.55 / 2.17 / 1.95 | http | 138.199.35.196 |
| US-09 [2.13MB/s] | 🇺🇸 US | **2.13 MB/s** | 2.37 / 2.08 / 2.13 | http | 138.199.35.212 |
| US-10 [2.09MB/s] | 🇺🇸 US | **2.09 MB/s** | 0.03 / 2.09 / 2.40 | http | 23.133.176.14 |
| US-11 [2.06MB/s] | 🇺🇸 US | **2.06 MB/s** | 2.14 / 1.80 / 2.06 | http | 138.199.35.206 |
| US-12 [2.05MB/s] | 🇺🇸 US | **2.05 MB/s** | 2.03 / 2.05 / 2.12 | http | 138.199.35.198 |
| US-13 [1.92MB/s] | 🇺🇸 US | **1.92 MB/s** | 2.04 / 1.66 / 1.92 | http | 138.199.35.213 |
| US-14 [1.86MB/s] | 🇺🇸 US | **1.86 MB/s** | 0.40 / 2.19 / 1.86 | http | 138.199.35.202 |
| US-15 [1.84MB/s] | 🇺🇸 US | **1.84 MB/s** | 2.29 / 1.55 / 1.84 | http | 138.199.35.203 |
| US-16 [1.52MB/s] | 🇺🇸 US | **1.52 MB/s** | 1.88 / 0.26 / 1.52 | vmess | 172.245.106.236 |
| US-17 [1.44MB/s] | 🇺🇸 US | **1.44 MB/s** | 1.87 / 1.44 / 1.22 | socks5 | 216.132.114.27 |
| US-18 [1.43MB/s] | 🇺🇸 US | **1.43 MB/s** | 0.58 / 2.28 | vmess | 107.175.54.116 |
| US-19 [1.19MB/s] | 🇺🇸 US | **1.19 MB/s** | 1.19 / 1.00 / 1.54 | http | 2604:9cc0:1c23::c |
| US-20 [0.90MB/s] | 🇺🇸 US | **0.90 MB/s** | 0.90 / 1.26 / 0.28 | vless | 72.56.41.134 |
| US-21 [0.88MB/s] | 🇺🇸 US | **0.88 MB/s** | 0.55 / 1.01 / 0.88 | hysteria | 198.200.57.141 |
| US-22 [0.84MB/s] | 🇺🇸 US | **0.84 MB/s** | 0.84 / 0.92 / 0.83 | hysteria | 198.200.57.141 |
| US-23 [0.42MB/s] | 🇺🇸 US | **0.42 MB/s** | 0.20 / 0.42 / 0.54 | anytls | 186.241.66.95 |
| US-24 [0.34MB/s] | 🇺🇸 US | **0.34 MB/s** | 0.04 / 0.38 / 0.34 | http | 198.2.214.3 |
| US-25 [0.19MB/s] | 🇺🇸 US | **0.19 MB/s** | 0.14 / 0.21 / 0.19 | hysteria | 137.175.82.40 |
| US-26 [0.14MB/s] | 🇺🇸 US | **0.14 MB/s** | 0.12 / 0.15 / 0.14 | hysteria | 137.175.82.40 |
| US-27 [0.14MB/s] | 🇺🇸 US | **0.14 MB/s** | 0.13 / 0.15 | vless | 173.214.164.110 |

## 被淘汰的节点

| 原始名称 | 淘汰原因 |
|---|---|
| 🇹🇼_TW_台湾_IPV4 (2) | 0.09 MB/s < 0.1 floor |
| 🇭🇰HK_3｜3.0MB/s | only 0 round(s) moved bytes: URLError |
| Japan Klayer LLC | no real egress: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1000)> |
| @DeltaKroneckerGithub_3021_IPV4 | 0.07 MB/s < 0.1 floor |
| YFZ 505 @Outline_Vpn | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| @cnetvpn 🇹🇷 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| Channel : @Daily_Configs################################################ | 0.01 MB/s < 0.1 floor |
| 🇺🇸US_8｜1.8MB/s | no real egress: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1000)> |
| 🇲🇽MX_1｜3.5MB/s | 0.03 MB/s < 0.1 floor |
| 🇲🇽MX_2｜2.0MB/s | 0.05 MB/s < 0.1 floor |
| 🇹🇭TH_1｜1.2MB/s | 0.09 MB/s < 0.1 floor |
| 🇨🇲CM_1｜1.9MB/s | no real egress: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1000)> |
| 🇨🇦CA_1｜2.5MB/s | no real egress: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1000)> |
| 🇩🇪 德国 ｜ DEU 3 | 0.08 MB/s < 0.1 floor |
| 🇪🇸 西班牙 ｜ ESP 2 | 0.03 MB/s < 0.1 floor |
| 🇬🇧_英国 (6) | 0.08 MB/s < 0.1 floor |
| 🇺🇸_美国 (31) | 0.01 MB/s < 0.1 floor |
| 🇦🇪_阿拉伯联合酋长国 (16) | 0.03 MB/s < 0.1 floor |
| @OutlineReleasedKey############################################################## | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🌐 Freenetvt########### | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🌐 Freenetvt############ | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| @outline_ir# | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| United State Nato | no real egress: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1000)> |
| @outline_ir## | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| filembad-332 | 0.08 MB/s < 0.1 floor |
| 🔥Join+Telegram:@Farah_VPN🟣######################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################## | 0.01 MB/s < 0.1 floor |
| 🔥Join+Telegram:@Farah_VPN🟣################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################### | no real egress: URLError: <urlopen error _ssl.c:983: The handshake operation timed out> |
| 🇪🇸ES西班牙丨yoyapai.com | 0.10 MB/s < 0.1 floor |
| US美国(mibei77.com 米贝节点分享) (16) | 0.08 MB/s < 0.1 floor |
| AU澳大利亚(mibei77.com 米贝节点分享) | 0.03 MB/s < 0.1 floor |
| 🇹🇭TH_1｜299KB/s｜K001-260618 [c6bc9706b37b] | 0.01 MB/s < 0.1 floor |
| 🇲🇽MX_1｜73KB/s｜R002-260618 [8153d1b7016b] | 0.10 MB/s < 0.1 floor |
| 分享日记_329 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇳🇱NL_8｜2.8MB/s | 0.01 MB/s < 0.1 floor |
| vless-2116129283 | only 0 round(s) moved bytes: URLError |
| 🇫🇷FR-51.38.99.96-2002 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇰🇷KR-221.155.18.236-3055 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇯🇵JP-152.175.38.196-3066 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇹🇼TW-220.128.128.151-3077 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇹🇼TW-220.128.135.193-3146 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇹🇼TW-220.128.128.151-3191 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇯🇵JP-152.175.38.179-3199 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇯🇵JP-152.175.36.18-3208 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇹🇼TW-220.128.128.151-3213 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇰🇷KR-119.193.22.132-3266 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇹🇼TW-220.128.135.193-3269 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇹🇼TW-60.250.152.229-3271 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇯🇵JP-152.175.38.171-3275 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇹🇼TW-60.250.152.229-3315 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇯🇵JP-152.175.38.29-3321 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇯🇵JP-152.175.36.33-3348 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇰🇷KR-119.193.22.132-3395 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇹🇼TW-60.250.152.229-3427 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇯🇵JP-152.175.38.197-3457 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇹🇼TW-220.128.128.151-3466 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇹🇼TW-60.250.152.229-3485 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇯🇵JP-152.175.36.141-3486 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇹🇼TW-60.250.80.130-3488 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇹🇼TW-220.128.128.151-3534 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇭🇰HK-20.187.85.198-4840 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇸🇬SG-43.160.197.160-5245 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇭🇰HK-83.229.121.78-5298 | no real egress: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1000)> |
| 🇸🇬SG-81.28.13.92-5313 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇺🇸US-66.163.114.114-5323 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇺🇸US-66.163.114.166-5325 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇳🇱NL-194.124.216.187-5333 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇸🇬SG-18.140.67.76-5765 | no real egress: URLError: <urlopen error [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1000)> |
| 🇺🇸 美国 ｜ USA #2 | 0.01 MB/s < 0.1 floor |
| 🇳🇱NL_14｜1.3MB/s｜R002-260618 [8283f01b7654] | no real egress: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1000)> |
| 🇮🇪IE_1｜2.4MB/s | no real egress: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1000)> |
| 🇹🇼 🇨🇳 台湾 ｜ TWN | only 0 round(s) moved bytes: URLError |
| 🇰🇷KR-158.247.253.243-5317 | no real egress: untested |
| D🔴🇰🇷hos[📺🎮]_dokng.com_f7be86c8 | only 1 round(s) moved bytes:  |
| trojan-2112140897 | no real egress: untested |
| U⚪🏳️ukn_dokng.com_016d9dc7 | no real egress: untested |
| D🔴🇮🇹hos[🤖💬🔮🧩]_dokng.com_a7740ab5 | no real egress: untested |
| D🔴🇮🇹hos[🤖💬🔮🧩]_dokng.com_25decbaa | no real egress: untested |
| D🔴🇺🇸hos[🐙]_dokng.com_4e17894f | 0.06 MB/s < 0.1 floor |
| 🇺🇸 机场推荐:dafei.de 美国 26_IPV4 | 0.04 MB/s < 0.1 floor |
| US美国(mibei77.com 米贝节点分享) (29) | 0.03 MB/s < 0.1 floor |
| DE德国(mibei77.com 米贝节点分享) (7) | only 1 round(s) moved bytes:  |
| 🇺🇸US_12｜115KB/s｜K001-260618 [569c66c77b5f] | 0.06 MB/s < 0.1 floor |
| 🇺🇸US_16｜245KB/s｜K001-260618 [5947239cc5a1] | no real egress: untested |
| 🇷🇺RU_1｜812KB/s｜R002-260618 [5aeebd4fdf60] | 0.04 MB/s < 0.1 floor |
| 🇺🇸US_10｜266KB/s｜K001-260618 [8f7dcc7502fb] | no real egress: untested |
| ❓Other_4｜72KB/s｜R002-260618 [a23f6ba6c1b1] | no real egress: untested |
| 🇪🇸ES_2｜95KB/s｜P002-260618 [1d3b625af21c] | no real egress: untested |
| 🇬🇪GE_1｜483KB/s｜P002-260618 [835e84656430] | no real egress: untested |
| 🇦🇱AL_1｜297KB/s｜P002-260618 [94b592c34383] | no real egress: untested |
| 🇨🇿CZ_1｜402KB/s｜R002-260618 [dea96bfbdd9e] | 0.06 MB/s < 0.1 floor |
| 🇦🇱AL_2｜249KB/s｜R002-260618 [eab9c246042a] | no real egress: untested |
| 西班牙_753A50 | 0.05 MB/s < 0.1 floor |
| US美国(mibei77.com 米贝节点分享) (4)_2 | 0.01 MB/s < 0.1 floor |
| US美国(mibei77.com 米贝节点分享) (18)_2 | 0.01 MB/s < 0.1 floor |
| ❓Other_3｜69KB/s｜P002-260618 [3ddd56489581] | no real egress: untested |
| ❓Other_9｜214KB/s｜K001-260618 [4d53191135c0] | no real egress: untested |
| 🇺🇸US_8｜95KB/s｜P002-260618 [56c60dd2bbed] | no real egress: untested |
| ❓Other_2｜391KB/s｜R002-260618 [bd90fe996d42] | no real egress: untested |
| ❓Other_13｜161KB/s｜M003-260806 [dfc704c6bd97] | no real egress: untested |
| 🇹🇼_台湾 | only 0 round(s) moved bytes: URLError |
| 🇹🇼_台湾 (4) | only 0 round(s) moved bytes: URLError |
