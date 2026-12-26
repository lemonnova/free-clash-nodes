# 分流规则来源

作者：blackmatrix7；仓库：https://github.com/blackmatrix7/ios_rule_script
固定提交：0b6897dc17e0c513d25449c935a9694818e32f0c
快照获取：2026-12-22T15:50:30.074606+00:00

源列表原样保存；许可证全文见 [LICENSE](LICENSE)。

- [OpenAI](https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/0b6897dc17e0c513d25449c935a9694818e32f0c/rule/Clash/OpenAI/OpenAI.list)  35 条
- [Telegram](https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/0b6897dc17e0c513d25449c935a9694818e32f0c/rule/Clash/Telegram/Telegram.list)  46 条
- [YouTube](https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/0b6897dc17e0c513d25449c935a9694818e32f0c/rule/Clash/YouTube/YouTube.list)  183 条
- [China](https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/0b6897dc17e0c513d25449c935a9694818e32f0c/rule/Clash/China/China.list)  3721 条

## 手机与桌面端的国内直连

订阅内置 China 清单中的国内域名后缀。通用云服务和部分国际站按实际 IP 判断。
微信支付、小红书短链、哔哩哔哩图片、淘宝资源、抖音、拼多多和钉钉等补充域名选自 ChinaMaxNoIP。
微软商店、微软下载和 NVIDIA 中国下载只匹配完整主机名。

先匹配 Google、GitHub、Telegram 等服务的明确域名，再匹配国内域名和 .cn、服务 IP 网段及大陆 GeoIP。
Telegram 内的国内链接仍按目标域名分流。进程名和关键词不参与匹配；宽 ASN 放在大陆 GeoIP 之后。
同一个云服务商的 ASN 可同时包含大陆和海外地址。大陆地址优先直连，海外地址按服务 ASN 交给「手动选择」。
阿里云、腾讯云的共享云和 CDN 后缀以及华为云海外区域不强制直连，按实际目标 IP 所在地区分流。

## 补充依据

下表固定核对时的文件和 SHA-256。ChinaMaxNoIP 与上述规则使用相同许可，MetaCubeX 仅用于逐项交叉核对。

| 文件 | SHA-256 |
| --- | --- |
| [ChinaMaxNoIP](https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/0b6897dc17e0c513d25449c935a9694818e32f0c/rule/Clash/ChinaMaxNoIP/ChinaMaxNoIP.list) | `f7aa6107cccc145f47d02e0958472245ffd6b1fdf12cf1955ce0c8db54c24e09` |
| [MetaCubeX 国内域名](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/e3cc6f2a78092bb9cd4edbdd86555443951fd714/geo/geosite/classical/cn.list) | `8a8cae983529a97e7d25421b2406edd4686d6581a0f78d4942ea7cc0c50612b9` |
| [MetaCubeX 中国区服务](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/e3cc6f2a78092bb9cd4edbdd86555443951fd714/geo/geosite/classical/category-companies@cn.list) | `b2e0ce8054c981da854a3b6f1f7af8264ef8f24ba083dda81d58667c6281e9c0` |

## UDP 分流

Mihomo 遇到无法转发 UDP 的节点时会继续匹配下一条规则。每条指定代理的服务规则后紧跟相同条件的 REJECT，防止请求落入其他策略。国内直连规则之后，其他 UDP 交给「手动选择」，所选线路不支持时拒绝该数据报。用户主动选择 DIRECT 时仍走直连。
