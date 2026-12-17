# -*- coding: utf-8 -*-
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r"C:\Users\unicom\Doubao\chats\2026-12-16\new-chat\5GC材料"
D1 = os.path.join(OUT, "01_会话建立时序图.png")
D2 = os.path.join(OUT, "02_网元接口关系图.png")

doc = Document()

def portrait(sec):
    sec.orientation = WD_ORIENT.PORTRAIT
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.4)
    sec.top_margin = Cm(2.2); sec.bottom_margin = Cm(2.2)

def landscape(sec):
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width, sec.page_height = Cm(29.7), Cm(21)
    sec.left_margin = sec.right_margin = Cm(2.0)
    sec.top_margin = Cm(1.3); sec.bottom_margin = Cm(1.0)

portrait(doc.sections[0])

st = doc.styles["Normal"]
st.font.name = "Times New Roman"
st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
st.paragraph_format.line_spacing = 1.45
st.paragraph_format.space_after = Pt(4)

def set_font(run, name="宋体", size=10.5, bold=False, color=None):
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    run.bold = bold
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    if color:
        run.font.color.rgb = color

def H(text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(13 if level == 1 else 9)
    p.paragraph_format.space_after = Pt(5)
    r = p.add_run(text)
    set_font(r, "微软雅黑", 14.5 if level == 1 else 11.5, True, RGBColor(0x1F, 0x3B, 0x5C))
    return p

def P(text, size=10.5, indent=0.74):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(indent)
    p.paragraph_format.space_after = Pt(5)
    r = p.add_run(text)
    set_font(r, "宋体", size)
    return p

def BULLET(text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.left_indent = Cm(0.8)
    r = p.add_run(text)
    set_font(r, "宋体", 10.5)

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:fill"), hexcolor)
    tcPr.append(sh)

def table(headers, rows, widths, fs=9, head_fs=9.5):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    tblPr = t._tbl.tblPr
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
    hdr = t.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ""
        p = hdr[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(h)
        set_font(r, "微软雅黑", head_fs, True, RGBColor(0xFF, 0xFF, 0xFF))
        shade(hdr[i], "1F3B5C")
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            p = cells[i].paragraphs[0]
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.12
            r = p.add_run(str(v))
            set_font(r, "宋体", fs)
    for i, w in enumerate(widths):
        for row in t.rows:
            row.cells[i].width = Cm(w)
    return t

def caption(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    r = p.add_run(text)
    set_font(r, "微软雅黑", 9.5, False, RGBColor(0x55, 0x55, 0x55))

# ================= 封面区（纵向） =================
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(6)
r = p.add_run("5G 核心网研读材料")
set_font(r, "微软雅黑", 11, False, RGBColor(0x70, 0x80, 0x90))

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(4)
r = p.add_run("PDU 会话建立流程　与　free5GC 网元接口")
set_font(r, "微软雅黑", 20, True, RGBColor(0x1F, 0x3B, 0x5C))

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(2)
r = p.add_run("依据 3GPP TS 23.502 / 23.501，并与 open5gs、free5GC 开源实现逐条对应")
set_font(r, "微软雅黑", 10, False, RGBColor(0x60, 0x60, 0x60))

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(16)
r = p.add_run("2026 年 12 月")
set_font(r, "宋体", 9.5, False, RGBColor(0x88, 0x88, 0x88))

H("一、PDU 会话建立流程（UE 主动发起）", 1)
P("PDU 会话是 UE 接入 5GC 后真正能收发数据的“通道”。整条建立流程按 TS 23.502 §4.3.2.2.1 定义，"
  "本质上是四件事按顺序办完：给这条会话建一个上下文（SM Context）、确认用户有权用这个 DNN 和切片、"
  "把用户面隧道在 UPF 侧打通、把无线侧承载与 QoS 规则下发到 gNB 和 UE。")
P("这份材料包含两张图：一张把 PDU 会话建立的十六条消息画成时序图并配参数解释，一张把 free5GC 的十五个网元按角色分区画成接口关系图。两张图都按 A4 横向排版，可直接放进汇报材料或单独投影。")
P("读图顺序：先在横向页通读大图，再回到纵向页看分阶段解释、参数表与网元职责表。")

# ================= 图1（横向） =================
s = doc.add_section(WD_SECTION.NEW_PAGE)
landscape(s)
doc.add_picture(D1, width=Cm(22.0))
doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
caption("图 1　PDU 会话建立时序图（①—⑯ 为消息顺序，虚线为响应消息）")

# ================= 表 1（纵向） =================
s = doc.add_section(WD_SECTION.NEW_PAGE)
portrait(s)

H("1.1　四个阶段各自在解决什么问题", 2)
table(
    ["阶段", "步骤", "核心动作", "失败会怎样"],
    [
        ["① 请求与上下文创建", "①—②",
         "UE 发 NAS 请求；AMF 选 SMF，调 Nsmf_PDUSession_CreateSMContext 建立 SM 上下文",
         "SMF 无响应或拒绝，AMF 回 NAS 拒绝"],
        ["② 签约与策略", "③—⑥",
         "SMF 从 UDM 取会话管理签约（允许的 DNN/S-NSSAI、会话 AMBR）；从 PCF 取 PCC 与 QoS 规则",
         "DNN 未签约则拒绝；PCF 不可达时按本地策略兜底"],
        ["③ 用户面建立（N4）", "⑦—⑧",
         "SMF 通过 PFCP 在 UPF 上装 PDR/FAR/QER/URR，UPF 返回 N3 侧 F-TEID",
         "PFCP 无响应则定时器超时，SMF 发起拒绝（open5gs 中为 SMF_TIMER_PFCP_NO_ESTABLISHMENT_RESPONSE）"],
        ["④ 接入侧建立（N2/空口）", "⑨—⑮",
         "SMF 把 N2 SM 信息与 NAS 接受消息交给 AMF；AMF 下发 gNB；gNB 建无线承载并回 AN Tunnel Info；SMF 再把下行隧道信息改到 UPF",
         "gNB 资源不足则 N2 拒绝，SMF 释放已建的 N4 会话"],
        ["⑤ 数据通路", "⑯", "UE ↔ gNB ↔ UPF ↔ DN 三段隧道贯通，GTP-U 承载", "—"],
    ],
    widths=[3.0, 1.5, 7.0, 4.7], fs=8.6)

H("1.2　关键参数说明", 2)
P("下面这些标识贯穿整条流程，是看日志、抓包、对规范时最常打交道的字段。")
table(
    ["参数 / 标识", "环节", "含义与作用", "由谁决定或分配"],
    [
        ["SUPI", "②③", "用户永久标识（5GC 内部使用，形态如 imsi-46000…）", "归属 UDM/UDR 存有"],
        ["SUCI", "①", "SUPI 的加密形式，空口不传明文 SUPI", "UE 用归属网公钥加密"],
        ["GPSI", "③⑥", "对外标识（MSISDN 或外部 ID），供 NEF/AF 侧引用", "UDM 维护 SUPI↔GPSI 映射"],
        ["PDU Session ID", "①②⑦⑨⑩", "会话编号（1—15），UE 侧唯一，贯穿 N1/N2/N4", "UE 分配"],
        ["S-NSSAI", "①②", "切片标识（SST + 可选 SD），决定选哪个切片实例的 SMF/UPF", "UE 请求，AMF 按签约与本地配置选网元"],
        ["DNN", "①②", "数据网络名（如 internet），决定 UPF 选择与地址池", "UE 请求，须在签约范围内"],
        ["SM Context ID / URI", "②起全程", "SMF 为本次会话创建的上下文句柄，AMF 后续用它引用", "SMF 生成"],
        ["N1 SM 容器", "①⑨", "UE 与 SMF 之间的 NAS SM 消息，AMF 只做透明转发", "UE / SMF"],
        ["N2 SM 信息", "⑨⑩", "给 gNB 的会话参数：PDU Session ID、QoS Flow 列表、UPF 侧 N3 隧道信息", "SMF 组装"],
        ["F-TEID", "⑦⑧⑫⑭", "隧道端点＝IP 地址＋TEID。UPF 侧、gNB 侧各一个，成对描述 N3 隧道两端", "UPF / gNB 各自分配"],
        ["AN Tunnel Info", "⑫⑬", "gNB 侧 N3 地址与 TEID，SMF 用它把 UPF 的下行指向 gNB", "gNB 分配"],
        ["PFCP Session ID（SEID）", "⑦⑧⑭", "N4 上标识一条 PFCP 会话，SMF 与 UPF 各持一个对端 SEID", "SMF 与 UPF 各自分配"],
        ["PDR / FAR / QER / URR", "⑦", "N4 会话的四类规则：怎么匹配报文、往哪转发、限速多少、如何计费上报", "SMF 下发，UPF 执行"],
        ["QFI", "⑨⑩⑫", "QoS Flow 标识，GTP-U 扩展头中携带，一个会话可含多条", "SMF/PCF 决定，gNB 与 UE 映射到 DRB"],
        ["5QI", "⑥⑨", "标准化的 QoS 特征索引（时延、丢包率、调度优先级等）", "PCF 下发，SMF 实例化"],
        ["ARP", "⑥⑨", "分配保留优先级：抢占能力、被抢占脆弱性、是否可抢占", "PCF 下发"],
        ["Session-AMBR", "③⑥⑨", "本会话上下行聚合最大速率，在 UPF 与 UE 两侧同时限速", "签约数据与 PCF 决策取小"],
        ["UE IP 地址", "⑦⑧", "分配给 UE 的地址，由 UPF 地址池分配或 DN 侧提供", "SMF 请求，UPF/DN 落实"],
    ],
    widths=[3.4, 2.1, 7.2, 3.5], fs=8.4)

H("1.3　与 open5gs 源码的对应关系", 2)
P("若要与团队对着代码讲，以下位置可直接定位（open5gs 仓库 src/smf/ 下）：")
table(
    ["步骤", "代码位置", "做了什么"],
    [
        ["①", "gsm-sm.c: gsm_handle_pdu_session_establishment_request", "解析 N1 SM 请求，进入 wait_5gc_sm_policy_association 状态"],
        ["③④", "gsm-sm.c 同一状态内（约 767 行分支）", "向 Nudm_SDM 订阅会话管理签约"],
        ["⑤⑥", "gsm-sm.c（约 847 行）→ smf_npcf_smpolicycontrol_handle_create", "请求并接收 Npcf_SMPolicyControl 决策，随后置 wait_pfcp_establishment"],
        ["⑦", "npcf-handler.c（约 892 行）→ pfcp-path.c: smf_5gc_pfcp_send_session_establishment_request", "策略到位后立即下发 N4 会话建立请求"],
        ["⑧", "gsm-sm.c: smf_5gc_n4_handle_session_establishment_response", "收到 PFCP 响应，组装 NAS 接受消息与 N2 SM 信息"],
        ["⑨", "gsm-sm.c: ngap_build_pdu_session_resource_setup_request_transfer + smf_namf_comm_send_n1_n2_message_transfer", "把 N1/N2 消息一并投递给 AMF"],
        ["⑫⑬⑭", "收到 N2 响应后进入 operational 状态，再发 PFCP Session Modification", "把 gNB 侧隧道信息写回 UPF，下行打通"],
    ],
    widths=[1.1, 8.9, 6.2], fs=8.2)

# ================= 二、free5GC =================
H("二、free5GC 网元构成与接口关系", 1)
P("free5GC 采用标准 5GC 架构：控制面全部服务化（SBA），网元之间用 HTTP/2 + JSON 互调；用户面仍是 "
  "PFCP（N4）加 GTP-U（N3/N9）。其 15 个网元可归为四类——接入侧网关、控制面核心、SBI 服务网元、公共服务，"
  "另有 webconsole 管理台。")
P("为避免连线互相缠绕，下图把 SBI 域画成一个整体分区：域内网元两两按需互调，AMF、SMF 通过 SBI 访问它们，"
  "具体调用了哪些服务列在图的右上角。")

# ================= 图2（横向） =================
s = doc.add_section(WD_SECTION.NEW_PAGE)
landscape(s)
doc.add_picture(D2, width=Cm(19.6))
doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
caption("图 2　free5GC 网元构成与接口关系（15 个网元 + 管理台）")

# ================= 表 2/3（纵向） =================
s = doc.add_section(WD_SECTION.NEW_PAGE)
portrait(s)

H("2.1　15 个网元各自负责什么", 2)
table(
    ["网元", "中文名称", "主要职责", "对外主要接口"],
    [
        ["AMF", "接入与移动性管理功能", "注册管理、连接管理、可达性管理、N1/N2 终结、NAS 加解密、选 SMF", "N1、N2、N8、N11、N12、N15、N22"],
        ["SMF", "会话管理功能", "PDU 会话建立/修改/释放、UE IP 分配、UPF 选择、N4 控制、计费触发", "N4、N7、N10、N11、N40、Nbsf"],
        ["UPF", "用户面功能", "GTP-U 隧道终结、报文转发与路由、QoS 执行、用量统计、DN 互连", "N3、N4、N6、N9"],
        ["AUSF", "鉴权服务功能", "执行 5G-AKA / EAP-AKA' 鉴权，向 UDM 取鉴权向量", "N12、N13"],
        ["UDM", "统一数据管理", "签约数据、鉴权凭证、用户标识映射、会话与切片签约的统一入口", "N8、N10、N13、N35"],
        ["UDR", "统一数据存储", "实际的数据仓库，存放签约、策略、鉴权、上下文等结构化数据", "N35、N36、N37"],
        ["PCF", "策略控制功能", "接入与移动性策略、会话管理策略（PCC/QoS 规则）、计费策略", "N7、N15、N5（经 NEF）"],
        ["NSSF", "网络切片选择功能", "为 UE 选择允许的 S-NSSAI 与对应切片实例（AMF 集合）", "N22"],
        ["BSF", "绑定支持功能", "记录 UE 会话与 PCF 的绑定关系，供后续网元找到同一个 PCF", "Nbsf、N7（间接）"],
        ["CHF", "计费功能", "融合在线/离线计费，接收用量上报并生成话单", "N40"],
        ["NEF", "网络开放功能", "把 5GC 能力（事件、QoS、位置等）以 API 形式开放给外部 AF", "Nnef、N33、N6"],
        ["NRF", "网络仓储功能", "所有网元的注册中心与发现服务，SBA 的“服务目录”", "Nnrf"],
        ["SCP", "服务通信代理", "SBI 消息的中转与路由，支持间接通信、负载均衡、安全域隔离", "Nscp"],
        ["TNGF", "可信非 3GPP 接入网关", "Wi-Fi 等可信非 3GPP 接入的 N2/N3 终结（VoWiFi 关键网元）", "NWt、N2、N3"],
        ["N3IWF", "非 3GPP 互通功能", "不可信 Wi-Fi 等接入的 IPsec 隧道终结与 N2/N3 终结", "NWu、N2、N3"],
    ],
    widths=[1.6, 3.7, 7.4, 3.5], fs=8.3)

H("2.2　接口一览：控制面与用户面分开看", 2)
table(
    ["接口", "连接关系", "协议 / 说明"],
    [
        ["N1", "UE ↔ AMF", "NAS（5GMM + 5GSM），逻辑接口，实际经 N2 与空口承载"],
        ["N2", "gNB / TNGF / N3IWF ↔ AMF", "NGAP（SCTP 承载），承载 NAS 与 PDU 会话资源管理"],
        ["N3", "gNB / TNGF / N3IWF ↔ UPF", "GTP-U，用户面隧道，每个会话一条或多条"],
        ["N4", "SMF ↔ UPF", "PFCP（UDP 8805），下发 PDR/FAR/QER/URR"],
        ["N6", "UPF ↔ DN", "普通 IP 转发，接互联网或企业网"],
        ["N9", "UPF ↔ UPF", "GTP-U，多 UPF 级联（ULCL、本地分流）时使用"],
        ["N11", "AMF ↔ SMF", "Nsmf_PDUSession 服务（CreateSMContext / UpdateSMContext / ReleaseSMContext）"],
        ["N8 / N10", "AMF / SMF ↔ UDM", "Nudm_UECM、Nudm_SDM（取签约、登记会话）"],
        ["N12 / N13", "AMF ↔ AUSF ↔ UDM", "Nausf_UEAuthentication、Nudm_UEAuthentication"],
        ["N7 / N15", "SMF / AMF ↔ PCF", "Npcf_SMPolicyControl、Npcf_AMPolicyControl"],
        ["N22", "AMF ↔ NSSF", "Nnssf_NSSelection（选切片）"],
        ["N35", "UDM ↔ UDR", "Nudr_DataRepository，UDM 实际读写数据的地方"],
        ["N40", "SMF ↔ CHF", "Nchf_ConvergedCharging（计费）"],
        ["Nbsf", "SMF / PCF ↔ BSF", "Nbsf_Management，登记与查询 PCF 绑定"],
        ["Nnrf / Nscp", "全网元 ↔ NRF / SCP", "注册与发现、SBI 间接通信（HTTP/2 代理）"],
        ["NWt / NWu", "UE ↔ TNGF / N3IWF", "非 3GPP 接入隧道（NWu 为 IPsec）"],
    ],
    widths=[2.2, 5.6, 8.4], fs=8.5)

H("2.3　与 open5gs 的差异（选型时注意）", 2)
BULLET("open5gs 同时支持 4G EPC 与 5GC，网元更精简，但缺 NEF、CHF、TNGF、N3IWF、NWDAF、NSSAAF、LMF。")
BULLET("free5GC 只做 5GC，但 NEF、CHF、TNGF、N3IWF 齐全，VoWiFi、能力开放、融合计费场景可直接落地。")
BULLET("两者都没有 NWDAF（网络数据分析）与 LMF（定位管理），涉及智能运维或定位课题需另行补齐。")
BULLET("许可证不同：open5gs 为 AGPL-3.0，商用需评估；free5GC 为 Apache-2.0，Linux Foundation 托管，商用更省心。")

path = os.path.join(OUT, "5G核心网流程与网元说明.docx")
doc.save(path)
print("saved:", path)

