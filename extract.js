(() => {
  const nodes = Object.entries(NODES).map(([id, n]) => ({
    id: id, cn: n.cn, z: n.z, sub: n.sub || '', desc: n.desc || '',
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
  return JSON.stringify({ nodes: nodes, edges: edges, flows: flows });
})()