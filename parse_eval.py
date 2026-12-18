import json, os, re

D = r"C:\Users\unicom\Doubao\chats\2026-12-16\new-chat\5GC材料"
raw = open(os.path.join(D, "eval_out.txt"), encoding="utf-8", errors="replace").read()

line = None
for ln in raw.splitlines():
    s = ln.strip()
    if s.startswith("eval:"):
        line = s[len("eval:"):].strip()
        break
if line is None:
    raise SystemExit("no eval line found")

outer = json.loads(line)
data = json.loads(outer["result"])
out = os.path.join(D, "data_v2.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, separators=(",", ":"))

print("nodes", len(data["nodes"]), "edges", len(data["edges"]), "flows", len(data["flows"]))
print("steps", sum(len(f["steps"]) for f in data["flows"]))
print("bytes", os.path.getsize(out))
print("sample node:", json.dumps(data["nodes"][2], ensure_ascii=False)[:180])
print("sample step:", json.dumps(data["flows"][0]["steps"][0], ensure_ascii=False)[:200])