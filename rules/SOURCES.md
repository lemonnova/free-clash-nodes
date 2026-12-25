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
微信支付、小红书短链、抖音和飞书等应用的补充域名参考 [ChinaMaxNoIP](https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/0b6897dc17e0c513d25449c935a9694818e32f0c/rule/Clash/ChinaMaxNoIP/ChinaMaxNoIP.list)。
拼多多图片与消息、QQ 音乐、酷狗、快手小店和快递服务等域名也逐项比对了 MetaCubeX 的 [国内域名表](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/classical/cn.list)和[地理分类表](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/classical/geolocation-cn.list)。
高德、滴滴、飞书、钉钉、荣耀、小米、菜鸟和银联商务等服务的补充域名同时收录于 ChinaMaxNoIP 和 MetaCubeX 国内域名表。
微软商店、微软下载和 NVIDIA 中国下载按完整主机名直连，依据 ChinaMaxNoIP 和 [MetaCubeX 中国区服务表](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/classical/category-companies@cn.list)。
Google、GitHub 和专项服务的明确域名优先匹配。国内域名和 .cn 后缀优先于关键词。其余域名解析后按国内 IP 直连，最终交给「手动选择」。

## UDP 分流

Mihomo 遇到无法转发 UDP 的节点时会继续匹配下一条规则。每条指定代理的服务规则后紧跟相同条件的 REJECT，防止请求落入其他策略。国内直连规则之后，其他 UDP 交给「手动选择」，所选线路不支持时拒绝该数据报。用户主动选择 DIRECT 时仍走直连。
