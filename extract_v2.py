import json, os

from shot import open_page

SRC = r"C:\Users\unicom\Doubao\chats\2026-12-16\new-chat\5GC材料\index.html"
OUT = r"C:\Users\unicom\Doubao\chats\2026-12-16\new-chat\5GC材料\data_v2.json"

JS = """(() => {
  const nodes = Object.entries(NODES).map(([id, n]) => ({
    id, cn: n.cn, z: n.z, sub: n.sub || '', desc: n.desc || '',
    ifaces: (n.ifaces || []).map(x => x[0]), dir: n.dir || '', o5: n.o5 || '',
    tip: n.tip || '', peers: n.peers || null
  }));
  const edges = EDGES.map(e => ({a: e.a, b: e.b, label: e.label, k: e.k, proto: e.proto || ''}));
  const flows = FLOWS.map(f => ({
    id: f.id, chip: f.chip, name: f.name, keys: f.keys,
    steps: f.steps.map(s => ({
      n: s.n, a: s.a, b: s.b, k: s.k, label: s.label, msg: s.msg,
      proto: s.proto, dir: s.dir || '', desc: s.desc || '', ps: s.ps || [], resp: !!s.resp
    }))
  }));
  return JSON.stringify({ nodes, edges, flows });
})()"""

with open_page(SRC, width=1440, height=900) as pg:
    raw = pg.evaluate(JS)

data = json.loads(raw)
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, separators=(",", ":"))

print("nodes", len(data["nodes"]), "edges", len(data["edges"]), "flows", len(data["flows"]))
print("steps", sum(len(f["steps"]) for f in data["flows"]))
print("bytes", os.path.getsize(OUT))