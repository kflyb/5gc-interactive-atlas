import os, math

OUT = r"C:\Users\unicom\Doubao\chats\2026-12-16\new-chat\5GC材料"
FONT = "'Microsoft YaHei','微软雅黑',sans-serif"

def text_w(s, size):
    return sum(size * (0.55 if ord(c) < 128 else 1.0) for c in s)

W, H = 1300, 1140
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
svg.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
svg.append(f'<text x="{W/2}" y="50" font-family="{FONT}" font-size="27" font-weight="bold" fill="#1a1a1a" text-anchor="middle">图 2　free5GC 网元构成与接口关系</text>')
svg.append(f'<text x="{W/2}" y="80" font-family="{FONT}" font-size="14.5" fill="#555" text-anchor="middle">15 个网元 + 管理台；控制面为服务化架构（SBA），用户面为 PFCP / GTP-U</text>')

C_ACC, C_CTRL, C_USER, C_DATA = "#4a6b8a", "#1f4e79", "#8a5a2b", "#2e7d6b"
L_ACC, L_CTRL, L_USER = "#5b7a99", "#1f4e79", "#a06a35"

def box(name, x, y, w, h, color, sub=None, fs=16):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{color}"/>'
    if sub:
        s += f'<text x="{x+w/2}" y="{y+h/2-3}" font-family="{FONT}" font-size="{fs}" font-weight="bold" fill="#fff" text-anchor="middle">{name}</text>'
        s += f'<text x="{x+w/2}" y="{y+h/2+17}" font-family="{FONT}" font-size="12" fill="#d8e4ef" text-anchor="middle">{sub}</text>'
    else:
        s += f'<text x="{x+w/2}" y="{y+h/2+6}" font-family="{FONT}" font-size="{fs}" font-weight="bold" fill="#fff" text-anchor="middle">{name}</text>'
    return s

def poly(pts, color, dashed=False, width=1.9):
    d = " ".join(f"{'M' if i==0 else 'L'}{x},{y}" for i, (x, y) in enumerate(pts))
    dash = 'stroke-dasharray="7 5"' if dashed else ''
    s = f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" {dash} stroke-linejoin="round"/>'
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    ang = math.atan2(y2-y1, x2-x1)
    L, Wd = 11, 5.5
    p2 = (x2 - L*math.cos(ang) + Wd*math.sin(ang), y2 - L*math.sin(ang) - Wd*math.cos(ang))
    p3 = (x2 - L*math.cos(ang) - Wd*math.sin(ang), y2 - L*math.sin(ang) + Wd*math.cos(ang))
    s += f'<polygon points="{x2},{y2} {p2[0]},{p2[1]} {p3[0]},{p3[1]}" fill="{color}"/>'
    return s

def lab(t, x, y, color, size=13.0, anchor="middle"):
    tw = text_w(t, size)
    bx = x - tw/2 - 4 if anchor == "middle" else (x - 4 if anchor == "start" else x - tw - 4)
    s = f'<rect x="{bx}" y="{y-size-1}" width="{tw+8}" height="{size+6}" fill="#ffffff" opacity="0.96"/>'
    s += f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{t}</text>'
    return s

svg.append(box("UE", 70, 140, 140, 54, C_ACC))
svg.append(box("(R)AN", 70, 250, 140, 54, C_ACC))
svg.append(box("TNGF", 70, 372, 140, 54, C_ACC, "可信非3GPP"))
svg.append(box("N3IWF", 70, 480, 140, 54, C_ACC, "不可信非3GPP"))
svg.append(poly([(140, 194), (140, 250)], L_ACC))
svg.append(lab("N1 (NAS)", 150, 226, L_ACC, 12.5, "start"))

svg.append(box("AMF", 320, 250, 180, 62, C_CTRL))
svg.append(box("SMF", 700, 250, 180, 62, C_CTRL))
svg.append(poly([(210, 277), (320, 277)], L_ACC))
svg.append(lab("N2 (NGAP)", 265, 266, L_ACC, 12.5))

svg.append(box("UPF", 570, 470, 170, 62, C_USER))
svg.append(box("DN", 870, 470, 150, 62, C_USER))
svg.append(poly([(740, 501), (870, 501)], L_USER))
svg.append(lab("N6", 805, 492, L_USER, 12.5))

svg.append(poly([(205, 386), (320, 296)], L_ACC))
svg.append(lab("N2", 250, 332, L_ACC, 12.0))
svg.append(poly([(205, 500), (320, 306)], L_ACC))
svg.append(lab("N2", 232, 404, L_ACC, 12.0))

svg.append(poly([(210, 300), (570, 486)], L_USER, True, 2.4))
svg.append(lab("N3 (GTP-U)", 355, 358, L_USER, 12.5))
svg.append(poly([(210, 400), (570, 498)], L_USER, True))
svg.append(lab("N3", 415, 428, L_USER, 12.0))
svg.append(poly([(210, 508), (570, 512)], L_USER, True))
svg.append(lab("N3", 430, 530, L_USER, 12.0))

svg.append(poly([(500, 281), (700, 281)], L_CTRL))
svg.append(lab("N11", 600, 271, L_CTRL, 12.5))
svg.append(poly([(790, 312), (655, 470)], L_CTRL))
svg.append(lab("N4 (PFCP)", 745, 372, L_CTRL, 12.5))

svg.append(f'<rect x="60" y="630" width="1150" height="300" rx="12" fill="#f4f7fb" stroke="#b4c6e7" stroke-width="1.6"/>')
svg.append(f'<text x="85" y="660" font-family="{FONT}" font-size="15.5" font-weight="bold" fill="{C_CTRL}">5GC 服务化架构（SBA）域</text>')
svg.append(f'<text x="330" y="660" font-family="{FONT}" font-size="12.5" fill="#5a6b7c">域内网元按需互相调用（HTTP/2 + JSON），全部向 NRF 注册，可经 SCP 间接通信</text>')

svg.append(poly([(410, 312), (410, 630)], L_CTRL, False, 2.4))
svg.append(poly([(790, 312), (790, 630)], L_CTRL, False, 2.4))

nfs1 = [("AUSF", "Nausf"), ("UDM", "Nudm"), ("PCF", "Npcf"), ("NSSF", "Nnssf"), ("NEF", "Nnef")]
nfs2 = [("UDR", "Nudr"), ("CHF", "Nchf"), ("BSF", "Nbsf"), ("NRF", "Nnrf"), ("SCP", "Nscp")]
xs = [85, 310, 535, 760, 985]
for i, (n, s) in enumerate(nfs1):
    svg.append(box(n, xs[i], 682, 200, 66, C_DATA, s))
for i, (n, s) in enumerate(nfs2):
    color = "#6b4c9a" if n in ("NRF", "SCP") else C_DATA
    svg.append(box(n, xs[i], 792, 200, 66, color, s))

notes = [
    ("AMF / SMF 对域内网元的服务化调用：", True),
    ("N8 → UDM　　N10 → UDM　　N12 → AUSF", False),
    ("N15 → PCF　　N22 → NSSF　　N7 → PCF", False),
    ("Nbsf → BSF　　N40 → CHF　　N35 → UDR", False),
    ("N11 → SMF（会话管理服务）", False),
]
ny = 150
for t, bold in notes:
    svg.append(f'<text x="900" y="{ny}" font-family="{FONT}" font-size="{13 if bold else 12.5}" font-weight="{("bold" if bold else "normal")}" fill="{("#1a1a1a" if bold else "#444")}">{t}</text>')
    ny += 25

svg.append(f'<rect x="60" y="970" width="1150" height="130" rx="10" fill="#fafbfd" stroke="#dde5ee"/>')
leg = [
    (C_ACC, "接入侧 / 非 3GPP 网关"),
    (C_CTRL, "控制面核心（AMF、SMF）"),
    (C_DATA, "SBI 服务网元"),
    ("#6b4c9a", "公共服务（NRF、SCP）"),
    (C_USER, "用户面（UPF、DN）"),
]
lx = 85
for color, t in leg:
    svg.append(f'<rect x="{lx}" y="{995}" width="15" height="15" rx="3" fill="{color}"/>')
    svg.append(f'<text x="{lx+22}" y="{1007}" font-family="{FONT}" font-size="13" fill="#333">{t}</text>')
    lx += 228
svg.append(f'<text x="85" y="1042" font-family="{FONT}" font-size="12.6" fill="#555">注 1：蓝色实线为控制面接口，橙色虚线为用户面承载；N1 为 NAS 逻辑接口，实际承载于 N2（NGAP）之上。</text>')
svg.append(f'<text x="85" y="1066" font-family="{FONT}" font-size="12.6" fill="#555">注 2：UE 经 NWt 接入 TNGF、经 NWu 接入 N3IWF，两者再分别以 N2 接 AMF、以 N3 接 UPF；管理台（webconsole）经 NRF 与各网元接口完成配置。</text>')
svg.append('</svg>')

html = f'''<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>{''.join(svg)}</body></html>'''
open(os.path.join(OUT, "diagram2.html"), "w", encoding="utf-8").write(html)
open(os.path.join(OUT, "diagram2.svg"), "w", encoding="utf-8").write(''.join(svg))
print("ok")
