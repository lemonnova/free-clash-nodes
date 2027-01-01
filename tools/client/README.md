# 用自己的网络筛选 Clash 线路

[下载复测脚本](https://lemonnova.github.io/free-clash-nodes/tools/client/local_adapt.py) · [自动选线订阅](https://lemonnova.github.io/free-clash-nodes/sub/auto.yaml) · [查看或对比报告](https://lemonnova.github.io/free-clash-nodes/#local)

线路名里的 MB/s 是发布端测得的下载速度。你当前使用的宽带和网络出口可能与发布端或其他用户不同，同一条线路的表现也会随时间变化。**本机工具在当前网络上检查 Google HTTPS 是否可用并测量请求延迟，不测本机网速或 UDP 可用性。**

可以直接导入自动选线版，选「跨区自动」让 Mihomo 每 3 分钟检查最多 36 个候选。要逐条筛选整个订阅，请在实际使用的网络上运行 `local_adapt.py`。

## Windows 快速开始

准备 Python 3.12 和较新的 Mihomo 内核。已安装 Clash Verge Rev 时，工具会从 PATH 和常见安装目录寻找 `verge-mihomo.exe`。本项目的原始配置可以直接用 Python 标准库读取。

使用新版订阅时请同步更新脚本。本机复测保留订阅里的国内直连与 UDP 分流规则。测试通过表示 HTTPS 可用，语音、游戏等 UDP 服务仍取决于节点和客户端支持。

首次运行和后续复测默认都从本项目的 GitHub Pages 在线下载 [auto.yaml](https://lemonnova.github.io/free-clash-nodes/sub/auto.yaml)。如需离线读取订阅，请提前保存这份文件，按下方说明指定文件路径。实际复测仍需联网访问 Google。

在脚本所在的文件夹打开 PowerShell。网络标签由你自填，会写入报告。用「网络A」这样的代号，别填真实姓名、地址、工作单位或 Wi-Fi 名称。

```powershell
py -3.12 -B -X utf8 local_adapt.py --label "网络A"
```

如果已将 `.py` 关联到 Python，也可以双击脚本，输入代号或按回车跳过。用 Windows 便携版时，解压后双击 `ClashLocal.exe` 即可运行。便携版自带 Python 运行环境，Mihomo 内核由本机提供。

- 默认地址超时或服务临时中断时，脚本会尝试 [GitHub Raw 备用地址](https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/sub/auto.yaml)。两处更新时间可能相差几分钟。指定其他订阅地址时只从该地址下载。
- 要跳过订阅下载，将 `auto.yaml` 放在脚本所在文件夹，运行时加上 `--source auto.yaml`，也可将文件拖到便携版程序图标上。
- 找不到内核时，指定内核路径，例如 `--binary ".\verge-mihomo.exe"`。双击运行时也可以把内核文件拖进提示窗口。
- 在 Clash Verge 的「订阅」页导入生成的本地文件 `clash-local.yaml`。首次使用请选择「手动选择 → 跨区自动」。展开地区组可指定单条线路，点回「自动切换 · 地区名」恢复同地区故障转移。
- 配置是这次测试的快照。换宽带或线路失效后，重新运行并导入新文件。本轮普通线路全失败时只写报告，已有配置会保留。

## 比较两条宽带

1. 两次复测使用同一份 `auto.yaml`。若使用两台电脑，将文件复制到各自的脚本目录。尽量在相近时段用相同轮数全量检测，避免把订阅更新或时段差异误判成宽带差异。
2. 在第一条宽带上运行下面的命令。换到另一条宽带后，改用另一个代号和输出文件名再运行一次，保留两份报告。

```powershell
py -3.12 -B -X utf8 local_adapt.py --source auto.yaml --label "网络A" --rounds 2 --output network-a.yaml
```

3. 在[报告对比页](https://lemonnova.github.io/free-clash-nodes/#local)选择 `network-a.local-report.json`，再点「添加对比」选择另一份报告。页面按地区展示通过条数、受测条数和最低延迟。仅当订阅文件摘要和检测轮数一致、两边都是全量检测时，才显示通过率差值。

### 报告与分享

对比页在浏览器本地读取所选 JSON 报告，清空或关闭页面即可结束对比。报告在本地读取，不代表复测程序全程离线。即使用本地订阅，程序也会通过受测线路发出 HTTPS 请求。

报告省略节点名、服务器地址、账号、密码和订阅链接，但会保留自填标签、完成时间、来源文件 SHA-256、检查数量、失败原因统计和地区汇总。**请勿公开完整本机报告、终端截图或报告页面截图。** 订阅和本机生成的 YAML 都含线路连接参数，请勿公开这些文件。

与他人交换结果时，只需摘录大致测试时段、轮数、受测条数、通过条数和地区最低延迟。结果只反映当时的网络状况，换宽带或隔一段时间后，请在当前网络重新检测。

## 检测和排序

- 脚本启动临时 Mihomo 进程，按节点分配仅本机可用的端口。每个请求经指定节点建立 HTTPS 隧道，验证目标证书。测试结束后关闭临时进程，系统代理和当前的 Clash Verge 配置由用户管理。系统级 TUN、VPN 或网关转发可能影响实际出口。
- 每轮要求 Google `/generate_204` 返回 204，并且 Google 首页返回 200 和正常页面。重定向、异常流量页、证书错误和超时都算失败。首轮通过的节点再测一次。每条线路按两轮 204 耗时中较大的一次排序，节点名称里的 MB/s 仍是发布端的下载测速值。
- 跨区候选先覆盖地区，再兼顾协议、账号和入口的分散程度。这样，同一段网络发生拥堵时，手机还能尝试其他入口。地区选择器只在本地区内切换，直连仅供手选。
- 入口分组按 IPv4 的前 24 位、IPv6 的前 48 位或完整域名估算。域名忽略大小写和末尾的点，分组时无需查询 DNS。多组入口仍可能共用上游线路。公开统计只显示组数。
- 发布端在同等条件下优先选上次已入选、本轮双目标连接 5/5 成功、三轮下载每轮至少 0.5 MB/s 且通过 Google 检查的线路。抽测时会参考订阅中的跨区候选。本机生成的配置只用本次通过复测的线路，按本机延迟重新排序。
- Gemini 首选和备用都要在每轮通过 Google 和 `/app`、`/?hl=en-GB` 两个匿名网页入口。通过复测的备用可在「🚀 Gemini」中点「🛟 Gemini 备用」手选。只有备用通过时，默认跟随「手动选择」。
- 报告中的 Gemini 通过数包含首选和备用，同一配置按节点名计一次。登录后的服务状态取决于账号和当时的网络环境。
- 报告按 204、首页、Gemini 分别统计失败原因。验证页、同意页和其他重定向会分开显示。工具遇到跳转就停止，报告只记录分类和次数。旧报告沿用当时的分类。
- TLS 握手失败、超时等表示失败发生的环节。两次实测的时间、网络出口和节点状态都可能影响结果。

## 命令行选项

| 选项 | 用途 |
|---|---|
| `--source` | 默认抓取本项目 `sub/auto.yaml`。也支持本项目的主配置、普通节点和亚洲子订阅的本地文件或 HTTPS 地址 |
| `--binary` | 指定 Mihomo 可执行文件路径 |
| `--label` | 自填网络代号，最多 40 个字符，会写入报告 |
| `--output` | 生成的本地配置，默认 `clash-local.yaml` |
| `--report` | 指定汇总文件，默认与输出配置同名，后缀为 `.local-report.json` |
| `--workers` | 并发数 1 到 16，默认 6 |
| `--rounds` | 默认 2 轮，传入 1 可快速初测 |
| `--max-nodes` | 默认检查全部。传入正整数可先抽测，优先覆盖不同地区 |

在仓库根目录运行离线测试。

```powershell
py -3.12 -B -X utf8 -m unittest discover -s tools/client
```

### 自行构建 Windows 便携版

在 Windows x64 的 Python 3.12 虚拟环境内安装 PyInstaller。读取转换过的普通 YAML 时另需 PyYAML。下面的命令在仓库根目录执行。

```powershell
py -3.12 -m PyInstaller --clean --console --onefile --noupx --name ClashLocal tools/client/local_adapt.py
```

应用的分流规则和许可见[派生配置说明](../../rules/DERIVED_CONFIGS.md)。
