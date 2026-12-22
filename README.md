# 5GC 交互图册 · 5G 核心网信令流程中文可视化

[![在线访问](https://img.shields.io/badge/%E5%9C%A8%E7%BA%BF%E7%9B%B4%E6%8E%A5%E7%9C%8B-GitHub%20Pages-2ea44f)](https://kflyb.github.io/5gc-interactive-atlas/)
[![许可](https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF-%E5%86%85%E5%AE%B9%20CC%20BY--NC%204.0%20%C2%B7%20%E4%BB%A3%E7%A0%81%20MIT-blue)](./LICENSE-CONTENT.md)
[![单文件](https://img.shields.io/badge/%E5%8D%95%E6%96%87%E4%BB%B6-%E7%A6%BB%E7%BA%BF%E5%8F%AF%E7%94%A8-informational)](https://kflyb.github.io/5gc-interactive-atlas/)

一个**单文件、离线可用**的 5G 核心网（5GC）学习与讲解材料。用浏览器打开 `index.html`（图册版）或 `ring.html`（星环版）即可，不需要安装任何环境、不需要联网。

面向：刚接触 5GC 的研发 / 测试 / 运维人员，以及需要对外讲清楚"一条 PDU 会话到底经过了哪些网元、发了什么消息"的汇报场景。

## 在线直接看（不用下载）

**图册版（精确、报文并排）：** https://kflyb.github.io/5gc-interactive-atlas/
**星环版（三维、彩虹信令）：** https://kflyb.github.io/5gc-interactive-atlas/ring.html

点开就能看，手机、平板、电脑都能用，发给别人只需要发网址。

两个版本的分工：图册版适合逐条对照报文讲解；星环版适合开场演示、讲"谁连谁、一条流程怎么走"，可以拖动旋转、点网元看职责、播放流程看彩虹光点流动。

## 内容

### 1. 网元关系（13 个网元）
按接入侧、控制面核心、用户面、SBA 服务网元、公共服务分区绘制，点任意网元即可看到：

- 它连出的全部接口 / 参考点，以及每条接口上跑的协议
- **功能要点**：核心职责、关键参数、在本流程中的动作、源码入口
- 在 `free5GC` 与 `open5gs` 两套开源实现里的对应目录（例如 AMF 的 `gmm-sm.c`、SMF 的 `n4-build.c`）

### 2. 流程总览 + 11 条信令流程逐步动画

| # | 流程 | 条数 | 规范 |
|---|---|---|---|
| ① | PDU 会话建立 | 16 | TS 23.502 §4.3.2.2.1 |
| ② | 初始注册 | 17 | TS 23.502 §4.2.2.2.2 |
| ③ | 去注册 | 9 | TS 23.502 §4.2.2.3 |
| ④ | 服务请求（UE 触发 / 空闲态 → 连接态） | 14 | TS 23.502 §4.2.3.2 |
| ⑤ | 寻呼（网络触发） | 18 | TS 23.502 §4.2.3.3 |
| ⑥ | AN 释放 | 8 | TS 23.502 §4.2.6 |
| ⑦ | PDU 会话修改 | 11 | TS 23.502 §4.3.3.2 |
| ⑧ | PDU 会话释放 | 13 | TS 23.502 §4.3.4.2 |
| ⑨ | N2 切换 | 17 | TS 23.502 §4.9.1.3 |
| ⑩ | 用量上报与策略闭环 | 8 | TS 32.291 / TS 29.507 |
| ⑪ | Xn 切换 | 12 | TS 23.502 §4.9.1.2 |

共 **143 条报文实例**。每一步都能看到：

- 时序图上的这一条消息（当前步高亮，带光晕与流动方向）
- 右侧面板的**报文实例**：按 Wireshark 风格解析成字段树（`├─` 缩进、中英值并列），不是裸十六进制
- 逐字段解读：这条消息为什么带这个 IE、值从哪来
- 关键参数与协议归属（N1 / N2 / N4 / SBI）

### 3. 参数手册
SUPI、SUCI、GPSI、DNN、S-NSSAI、F-TEID、PDR / FAR / QER / URR、Session-AMBR 等参数，标注它出现在哪几步、由谁生成。

### 4. 源码地图
`free5GC`（Go）与 `open5gs`（C）的目录对照、15 个 NF 的一一对应、网元支持矩阵。

## 用法

1. 打开 **https://kflyb.github.io/5gc-interactive-atlas/** 直接看；
2. 需要离线 / 内网演示时，把 `index.html`（图册版）或 `ring.html`（星环版）另存为本地文件
3. 双击用 Chrome / Edge 打开（离线可用，文件自包含，无外部依赖）
4. 汇报时按 `F11` 全屏；右侧报文区可「放大」「复制」

## 仓库结构

| 路径 | 说明 |
|---|---|
| `index.html` | 图册版（Pages 首页，288 KB，自包含） |
| `ring.html` | 星环版（三维网元拓扑 + 彩虹信令） |
| `5G核心网流程与网元说明.docx` | 图文版说明文档，适合打印/离线传阅 |
| `01_会话建立时序图.png`、`02_网元接口关系图.png` | 静态大图，可直接插进 PPT |
| `tools/` | 生成脚本与模板，与阅读无关，可忽略 |

## 关于报文示例

所有报文按 3GPP 规范的消息结构 + `open5gs` / `free5GC` 源码实现整理（如 `src/smf/n4-build.c`、`NFs/amf/internal/gmm`、`lib/nas/5gs/message.h`），是**用于讲解的教学示例，不是现网抓包**。TEID、SEID、PTI、序列号等取值为示意。

统一示例场景：PLMN 460/01 · SUPI `imsi-460010000000001` · DNN `internet` · S-NSSAI SST=1 / SD=000001 · PDU Session ID 5 · UE IP `10.45.0.1`。

## 相关开源项目

- [free5GC](https://github.com/free5gc/free5gc) — Go 实现的 5GC（R15/R16）
- [open5gs](https://github.com/open5gs/open5gs) — C 实现的 5GC / EPC
- [UERANSIM](https://github.com/aligungr/UERANSIM) — 开源 UE 与 gNB 模拟器（无硬件也能跑通全流程）
- [telekom/5g-trace-visualizer](https://github.com/telekom/5g-trace-visualizer) — 抓包转 SVG 时序图
- [gollumw/TelcoLadder](https://github.com/gollumw/TelcoLadder) — pcap 信令分析与失败归因

## 许可协议

本仓库采用**内容与代码分离**的双许可：

| 范围 | 涉及文件 | 许可 |
|---|---|---|
| 文档与图文内容 | 各 `.md`、`.docx`、`.png`，以及 HTML 页面内的文字说明、流程图、报文示例 | **CC BY-NC 4.0**（署名 · 非商业性使用）— 见 [LICENSE-CONTENT.md](./LICENSE-CONTENT.md) |
| 程序代码 | HTML 内的 HTML/CSS/JS、`tools/gen_*.py` | **MIT** — 见 [LICENSE](./LICENSE) |

简单说：**学习、转载、课堂讲解、内部培训都可以，注明出处即可；不能拿去卖钱或做收费交付。** 需要商用请单独联系作者授权。

## 声明

本材料为个人学习整理，与上述开源项目无隶属关系；3GPP 规范文本版权归 3GPP 所有，文中条款号仅作引用。