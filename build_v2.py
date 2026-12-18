import json, os

D = r"C:\Users\unicom\Doubao\chats\2026-12-16\new-chat\5GC材料"
tpl = open(os.path.join(D, "_tpl_v2.html"), encoding="utf-8").read()
data = json.load(open(os.path.join(D, "data_v2.json"), encoding="utf-8"))
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
assert "__DATA__" in tpl
out = tpl.replace("__DATA__", blob)
dst = os.path.join(D, "5GC星环.html")
open(dst, "w", encoding="utf-8").write(out)
print("written", dst, os.path.getsize(dst), "bytes")