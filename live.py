"""Read kernel counters into a small tmpfs snapshot. No history writes."""
import json
from pathlib import Path
import subprocess
import time

def snapshot():
    cfg = json.loads(Path('/etc/vnstat-flow.json').read_text())
    result = subprocess.check_output(
        ['/usr/sbin/nft', '-j', 'list', 'counters', 'inet', 'vnstat_flow'], timeout=3)
    raw = {c['name']: c['bytes'] for row in json.loads(result)['nftables']
           if (c := row.get('counter'))}
    sources = {name: {d: raw[name+'_'+d] for d in ('rx','tx')}
               for name in [*cfg['peers'], 'local']}
    nets = {}
    for line in Path('/proc/net/dev').read_text().splitlines()[2:]:
        name, fields = line.split(':', 1)
        values = fields.split()
        nets[name.strip()] = dict(rx=int(values[0]), tx=int(values[8]))
    return dict(time=time.time(), sources=sources, networks=nets)

def rates(a, b):
    dt = b['time'] - a['time']
    if not 0 < dt <= 8:
        return {}
    out = {}
    for group in ('sources','networks'):
        out[group] = {}
        for key, row in b[group].items():
            prev = a[group].get(key)
            if prev and all(row[k] >= prev[k] for k in ('rx','tx')):
                out[group][key] = {k:round((row[k]-prev[k])/dt) for k in ('rx','tx')}
    return dict(time=b['time'], **out)

if __name__ == '__main__':
    path = Path('/run/vnstat-flow/live.json')
    last = snapshot()
    while True:
        time.sleep(2)
        current = snapshot()
        tmp = path.with_suffix('.tmp')
        tmp.write_text(json.dumps(rates(last,current)))
        tmp.replace(path)
        last = current
