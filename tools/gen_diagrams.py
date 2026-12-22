import os, math

OUT = r"C:\Users\unicom\Doubao\chats\2026-12-16\new-chat\5GC材料"
os.makedirs(OUT, exist_ok=True)

FONT = "'Microsoft YaHei','微软雅黑',sans-serif"

def text_w(s, size):
    w = 0.0
    for ch in s:
        w += size * (0.55 if ord(ch) < 128 else 1.0)
    return w

# =========================================================
# 图1：PDU 会话建立时序图
# =========================================================
W1, H1 = 1820, 1400
parts = [
    ("UE", 130), ("(R)AN", 380), ("AMF", 640), ("SMF", 900),
    ("UDM", 1120), ("PCF", 1320), ("UPF", 1540), ("DN", 1740),
]
COL_NAS   = "#1a7f5a"
COL_SBI   = "#1f4e79"
COL_N4    = "#c0504d"
COL_USER  = "#808080"

msgs = [
    (0, 2, ["① PDU Session Establishment Request", "（N1 SM：PDU Session ID、S-NSSAI、DNN）"], COL_NAS, False),
    (2, 3, ["② Nsmf_PDUSession_CreateSMContext Request", "（SUPI、S-NSSAI、DNN、N1 SM 容器）"], COL_SBI, False),
    (3, 4, ["③ Nudm_SDM_Get / Subscribe", "（取会话管理签约数据并订阅变更）"], COL_SBI, False),
    (4, 3, ["④ 签约数据响应"], COL_SBI, True),
    (3, 5, ["⑤ Npcf_SMPolicyControl_Create", "（请求会话策略）"], COL_SBI, False),
    (5, 3, ["⑥ 策略决策（PCC / QoS 规则、5QI、ARP）"], COL_SBI, True),
    (3, 6, ["⑦ PFCP Session Establishment Request", "（PDR / FAR / QER / URR）"], COL_N4, False),
    (6, 3, ["⑧ PFCP Session Establishment Response", "（UPF 侧 F-TEID、N3 隧道信息）"], COL_N4, True),
    (3, 2, ["⑨ Namf_Communication_N1N2MessageTransfer", "（NAS：Accept；N2：Resource Setup Request）"], COL_SBI, False),
    (2, 1, ["⑩ N2 PDU Session Resource Setup Request"], COL_NAS, False),
    (1, 0, ["⑪ RRC 重配置（无线承载建立）"], COL_NAS, False),
    (1, 2, ["⑫ PDU Session Resource Setup Response", "（AN Tunnel Info：gNB 侧 F-TEID）"], COL_NAS, True),
    (2, 3, ["⑬ Nsmf_PDUSession_UpdateSMContext（携带 AN 隧道信息）"], COL_SBI, False),
    (3, 6, ["⑭ PFCP Session Modification（下发下行 F-TEID）"], COL_N4, False),
    (3, 2, ["⑮ UpdateSMContext Response —— 会话建立完成"], COL_SBI, True),
    (0, 7, ["⑯ 用户面数据通路建立：UE ↔ (R)AN ↔ UPF ↔ DN（N3 / GTP-U）"], COL_USER, True),
]

y0, step = 190, 66
svg1 = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W1}" height="{H1}" viewBox="0 0 {W1} {H1}">']
svg1.append(f'<rect width="{W1}" height="{H1}" fill="#ffffff"/>')
svg1.append(f'<text x="{W1/2}" y="52" font-family="{FONT}" font-size="28" font-weight="bold" fill="#1a1a1a" text-anchor="middle">图 1　5G PDU 会话建立流程（UE 请求建立）</text>')
svg1.append(f'<text x="{W1/2}" y="84" font-family="{FONT}" font-size="15" fill="#555" text-anchor="middle">依据 3GPP TS 23.502 §4.3.2.2.1，对照 open5gs SMF 源码实现整理</text>')

# lifelines
bottom = y0 + step * len(msgs) + 20
for name, x in parts:
    svg1.append(f'<rect x="{x-62}" y="112" width="124" height="46" rx="6" fill="#1f4e79"/>')
    svg1.append(f'<text x="{x}" y="142" font-family="{FONT}" font-size="17" font-weight="bold" fill="#ffffff" text-anchor="middle">{name}</text>')
    svg1.append(f'<line x1="{x}" y1="158" x2="{x}" y2="{bottom}" stroke="#b4c6e7" stroke-width="1.4" stroke-dasharray="6 5"/>')

def arrow(x1, x2, y, color, dashed):
    dash = 'stroke-dasharray="7 5"' if dashed else ''
    head = f'<polygon points="{x2},{y} {x2-10 if x2>x1 else x2+10},{y-5} {x2-10 if x2>x1 else x2+10},{y+5}" fill="{color}"/>'
    return (f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{color}" stroke-width="1.9" {dash}/>' + head)

for i, (a, b, lines, color, dashed) in enumerate(msgs):
    y = y0 + i * step
    x1, x2 = parts[a][1], parts[b][1]
    svg1.append(arrow(x1, x2, y, color, dashed))
    cx = (x1 + x2) / 2
    maxw = max(text_w(l, 14.5) for l in lines)
    if abs(x2 - x1) < maxw + 30:
        cx = min(max(cx, maxw/2 + 20), W1 - maxw/2 - 20)
    bh = 19 * len(lines) + 6
    svg1.append(f'<rect x="{cx-maxw/2-6}" y="{y-bh-6}" width="{maxw+12}" height="{bh}" fill="#ffffff" opacity="0.93"/>')
    for j, l in enumerate(lines):
        size = 14.5 if j == 0 else 12.5
        fill = "#1a1a1a" if j == 0 else "#666"
        svg1.append(f'<text x="{cx}" y="{y-12-(len(lines)-1-j)*17}" font-family="{FONT}" font-size="{size}" fill="{fill}" text-anchor="middle">{l}</text>')

# legend
ly = bottom + 40
legend = [(COL_NAS, "NAS / N2 信令"), (COL_SBI, "SBI 服务化接口（HTTP/2 + JSON）"), (COL_N4, "N4（PFCP）"), (COL_USER, "用户面")]
lx = 120
svg1.append(f'<rect x="90" y="{ly-24}" width="{W1-180}" height="76" rx="8" fill="#f7f9fc" stroke="#d9e2ec"/>')
for color, label in legend:
    svg1.append(f'<line x1="{lx}" y1="{ly-6}" x2="{lx+40}" y2="{ly-6}" stroke="{color}" stroke-width="2.4"/>')
    svg1.append(f'<text x="{lx+48}" y="{ly-1}" font-family="{FONT}" font-size="13.5" fill="#333">{label}</text>')
    lx += 340
svg1.append(f'<text x="120" y="{ly+30}" font-family="{FONT}" font-size="13" fill="#666">注：虚线为响应或返回消息；实线为请求。</text>')
svg1.append('</svg>')

html1 = f'''<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0;padding:0}}</style></head>
<body>{''.join(svg1)}</body></html>'''
open(os.path.join(OUT, "diagram1.html"), "w", encoding="utf-8").write(html1)
open(os.path.join(OUT, "diagram1.svg"), "w", encoding="utf-8").write(''.join(svg1))

# =========================================================
# 图2：free5gc 15 网元接口关系图
# =========================================================
W2, H2 = 1720, 1200
boxes = {
    "UE":     (60, 150, 150, 58),
    "(R)AN":  (60, 250, 150, 58),
    "TNGF":   (60, 380, 150, 58),
    "N3IWF":  (60, 490, 150, 58),
    "AMF":    (400, 150, 190, 66),
    "SMF":    (400, 330, 190, 66),
    "AUSF":   (330, 520, 150, 56),
    "UDM":    (330, 620, 150, 56),
    "UDR":    (330, 720, 150, 56),
    "PCF":   (560, 520, 150, 56),
    "CHF":   (560, 620, 150, 56),
    "BSF":   (560, 720, 150, 56),
    "NSSF":  (760, 520, 150, 56),
    "NEF":   (760, 620, 150, 56),
    "UPF":  (1000, 330, 180, 66),
    "DN":   (1300, 330, 150, 66),
    "NRF":   (400, 880, 210, 56),
    "SCP":   (790, 880, 210, 56),
}
FILL = {"ctrl": "#1f4e79", "data": "#2e7d6b", "user": "#8a5a2b", "pub": "#6b4c9a", "acc": "#4a6b8a"}
kind = {"UE": "acc", "(R)AN": "acc", "TNGF": "acc", "N3IWF": "acc",
        "AMF": "ctrl", "SMF": "ctrl", "UPF": "user", "DN": "user",
        "NRF": "pub", "SCP": "pub"}
for k in ["AUSF", "UDM", "UDR", "PCF", "CHF", "BSF", "NSSF", "NEF"]:
    kind[k] = "data"

svg2 = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W2}" height="{H2}" viewBox="0 0 {W2} {H2}">']
svg2.append(f'<rect width="{W2}" height="{H2}" fill="#ffffff"/>')
svg2.append(f'<text x="{W2/2}" y="52" font-family="{FONT}" font-size="28" font-weight="bold" fill="#1a1a1a" text-anchor="middle">图 2　free5GC 网元构成与接口关系</text>')
svg2.append(f'<text x="{W2/2}" y="84" font-family="{FONT}" font-size="15" fill="#555" text-anchor="middle">共 15 个网元 + 管理台；控制面基于服务化架构（SBA），用户面基于 PFCP / GTP-U</text>')

def center(name):
    x, y, w, h = boxes[name]
    return x + w/2, y + h/2

def edge(a, b, label, color, dashed=False, lx=None, ly=None, curve=None):
    x1, y1 = center(a); x2, y2 = center(b)
    ax, ay, aw, ah = boxes[a]; bx, by, bw, bh = boxes[b]
    # 简化：从框边缘到框边缘
    dx, dy = x2-x1, y2-y1
    if abs(dx) > abs(dy):
        sx = ax+aw if dx > 0 else ax
        ex = bx if dx > 0 else bx+bw
        sy, ey = y1, y2
    else:
        sy = ay+ah if dy > 0 else ay
        ey = by if dy > 0 else by+bh
        sx, ex = x1, x2
    dash = 'stroke-dasharray="8 6"' if dashed else ''
    s = f'<line x1="{sx}" y1="{sy}" x2="{ex}" y2="{ey}" stroke="{color}" stroke-width="1.8" {dash} opacity="0.85"/>'
    mx = (sx+ex)/2 if lx is None else lx
    my = (sy+ey)/2 if ly is None else ly
    tw = text_w(label, 13)
    s += f'<rect x="{mx-tw/2-4}" y="{my-11}" width="{tw+8}" height="17" fill="#ffffff" opacity="0.92"/>'
    s += f'<text x="{mx}" y="{my+1}" font-family="{FONT}" font-size="13" fill="{color}" text-anchor="middle">{label}</text>'
    return s

L_CTRL = "#1f4e79"; L_ACC = "#4a6b8a"; L_DATA = "#2e7d6b"; L_USER = "#8a5a2b"; L_PUB = "#6b4c9a"

edges = [
    ("UE", "(R)AN", "N1 (NAS)", L_ACC),
    ("(R)AN", "AMF", "N2 (NGAP)", L_ACC),
    ("(R)AN", "UPF", "N3 (GTP-U)", L_USER, True),
    ("TNGF", "AMF", "N2", L_ACC, False, 300, 300),
    ("N3IWF", "AMF", "N2", L_ACC, False, 310, 415),
    ("TNGF", "UPF", "N3", L_USER, True, 700, 470),
    ("N3IWF", "UPF", "N3", L_USER, True, 760, 540),
    ("AMF", "SMF", "N11", L_CTRL),
    ("SMF", "UPF", "N4 (PFCP)", L_CTRL),
    ("UPF", "DN", "N6", L_USER),
    ("AMF", "AUSF", "N12", L_CTRL, False, 400, 320),
    ("AUSF", "UDM", "N13", L_DATA),
    ("UDM", "UDR", "N35", L_DATA),
    ("AMF", "UDM", "N8", L_CTRL, False, 300, 400),
    ("SMF", "UDM", "N10", L_CTRL, False, 300, 360),
    ("SMF", "PCF", "N7", L_CTRL),
    ("AMF", "PCF", "N15", L_CTRL, False, 700, 300),
    ("AMF", "NSSF", "N22", L_CTRL, False, 800, 300),
    ("SMF", "BSF", "Nbsf", L_CTRL, False, 700, 700),
    ("SMF", "CHF", "N40", L_CTRL, False, 690, 560),
    ("NEF", "UDM", "Nnef", L_DATA, True, 620, 660),
    ("NEF", "NSSF", "Nnef", L_DATA, True, 860, 590),
]
for e in edges:
    a, b, lb, c = e[0], e[1], e[2], e[3]
    ds = e[4] if len(e) > 4 else False
    lx = e[5] if len(e) > 5 else None
    ly = e[6] if len(e) > 6 else None
    svg2.append(edge(a, b, lb, c, ds, lx, ly))

# 公共平面（NRF / SCP）：用带注释的框表达，不用画 18 条线
svg2.append(f'<rect x="360" y="850" width="700" height="130" rx="10" fill="#f6f4fb" stroke="#c9bde0" stroke-dasharray="6 5"/>')
svg2.append(f'<text x="710" y="840" font-family="{FONT}" font-size="13" fill="{L_PUB}" text-anchor="middle">公共服务层</text>')

for name in ["NRF", "SCP"]:
    x, y, w, h = boxes[name]
    svg2.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{FILL[kind[name]]}"/>')
    svg2.append(f'<text x="{x+w/2}" y="{y+h/2+6}" font-family="{FONT}" font-size="16" font-weight="bold" fill="#fff" text-anchor="middle">{name}</text>')

for name, (x, y, w, h) in boxes.items():
    if name in ("NRF", "SCP"):
        continue
    svg2.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{FILL[kind[name]]}"/>')
    svg2.append(f'<text x="{x+w/2}" y="{y+h/2+6}" font-family="{FONT}" font-size="16" font-weight="bold" fill="#fff" text-anchor="middle">{name}</text>')

# 注释
svg2.append(f'<text x="1060" y="905" font-family="{FONT}" font-size="13" fill="#555">· 全部网元向 NRF 注册并相互发现（Nnrf）</text>')
svg2.append(f'<text x="1060" y="930" font-family="{FONT}" font-size="13" fill="#555">· 网元间可选择经 SCP 间接通信（Nscp）</text>')
svg2.append(f'<text x="1060" y="955" font-family="{FONT}" font-size="13" fill="#555">· 控制面均为 SBI（HTTP/2 + JSON）</text>')
svg2.append(f'<text x="1060" y="980" font-family="{FONT}" font-size="13" fill="#555">· 橙色虚线为用户面承载（GTP-U）</text>')

# 图例
leg = [(FILL["acc"], "接入侧"), (FILL["ctrl"], "控制面核心"), (FILL["data"], "数据 / 策略 / 计费"), (FILL["user"], "用户面"), (FILL["pub"], "公共服务")]
lx = 120
for color, label in leg:
    svg2.append(f'<rect x="{lx}" y="{1105}" width="16" height="16" rx="3" fill="{color}"/>')
    svg2.append(f'<text x="{lx+24}" y="{1118}" font-family="{FONT}" font-size="13.5" fill="#333">{label}</text>')
    lx += 250
svg2.append(f'<text x="120" y="1150" font-family="{FONT}" font-size="13" fill="#666">注：TNGF 为可信非 3GPP 接入网关（N2/N3/NWt），N3IWF 为不可信非 3GPP 接入网关（N2/N3/NWu）；UE 分别经 NWt、NWu 接入两者。</text>')
svg2.append('</svg>')

html2 = f'''<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0;padding:0}}</style></head>
<body>{''.join(svg2)}</body></html>'''
open(os.path.join(OUT, "diagram2.html"), "w", encoding="utf-8").write(html2)
open(os.path.join(OUT, "diagram2.svg"), "w", encoding="utf-8").write(''.join(svg2))

print("图1尺寸", W1, H1)
print("图2尺寸", W2, H2)
print("输出目录", OUT)
