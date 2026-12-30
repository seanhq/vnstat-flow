"""Sample the dedicated nftables table. Never modify other tables."""
import datetime, ipaddress, json, pathlib, re, subprocess, sys, time
P = pathlib.Path
preview = sys.argv[1:] == ['--preview']
cfg = json.loads(P('config.json' if preview else '/etc/vnstat-flow.json').read_text())
wan, tunnel = cfg['wan'], cfg['tunnel']
peers = cfg['peers']
labels = {'local': cfg['local_label']}
if not all(re.fullmatch(r'[A-Za-z0-9_.-]{1,15}', n) for n in (wan,tunnel)) or wan == tunnel:
    raise ValueError('Invalid interfaces')
rules = ['table inet vnstat_flow {']
transit = [' chain transit { type filter hook forward priority 20; policy accept;']
seen = set()
for key, peer in peers.items():
    if not re.fullmatch('[a-z][a-z0-9_]{0,23}',key) or key in ('local','constructor','prototype'):
        raise ValueError('Invalid peer ID')
    ip = ipaddress.IPv4Address(peer['ip'])
    if ip in seen:
        raise ValueError('Duplicate peer IP')
    seen.add(ip)
    labels[key] = peer['label']
    transit += [
        f'  iifname "{tunnel}" oifname "{wan}" ip saddr {ip} counter name {key}_tx',
        f'  iifname "{wan}" oifname "{tunnel}" ip daddr {ip} counter name {key}_rx']
for key,label in labels.items():
    if not re.fullmatch(r'[\w .-]{1,24}',label):
        raise ValueError('Invalid label')
    for direction in ('rx','tx'):
        rules.append(f' counter {key}_{direction} {{}}')
rules += transit + [' }']
port = int(cfg.get('exclude_udp_port') or 0)
mark = int(cfg.get('exclude_mark') or 0)
if not 0 <= port <= 65535 or not 0 <= mark <= 0xffffffff:
    raise ValueError('Invalid UDP port or mark')
for hook,iface,field,marktype,direction in [('input','iifname','dport','ct','rx'),('output','oifname','sport','meta','tx')]:
    rules.append(f' chain local_{hook} {{ type filter hook {hook} priority 20; policy accept;')
    if port:
        rules.append(f'  {iface} "{wan}" udp {field} {port} return')
    check = f'{marktype} mark & {mark} == 0 ' if mark else ''
    rules += [f'  {iface} "{wan}" {check}counter name local_{direction}', ' }']
script = '\n'.join(rules + ['}', ''])
if preview:
    print(script)
    sys.exit()
def counters():
    return json.loads(subprocess.check_output(['/usr/sbin/nft','-j','list','counters','inet','vnstat_flow']))['nftables']
created = subprocess.run(['/usr/sbin/nft','list','table','inet','vnstat_flow'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode != 0
if created:
    subprocess.run(['/usr/sbin/nft','-f','-'],input=script,text=True,check=True)
raw={c['name']:c['bytes'] for line in counters() if (c:=line.get('counter'))}
now=int(time.time())
boot=P('/proc/sys/kernel/random/boot_id').read_text().strip()
state=P('/var/lib/vnstat-flow/state.json')
db=json.loads(state.read_text()) if state.exists() else dict(start=now,interfaces=[])
prev=db.get('last',{}) if not created and db.get('boot')==boot else {}
month=int(datetime.datetime.fromtimestamp(now,datetime.UTC).replace(day=1,hour=0,minute=0,second=0).timestamp())
old = {i['name']:i for i in db['interfaces']}
db['interfaces'] = []
for name in [*peers, 'local']:
    item = old.get(name,dict(name=name,traffic=dict(total=dict(rx=0,tx=0))))
    item['label'] = labels[name]
    db['interfaces'].append(item)
    item['updated']=dict(timestamp=now)
    t=item['traffic']
    targets=[t['total']]
    for mode,stamp,limit in [('fiveminute',now//300*300,720),('hour',now//3600*3600,96),('day',now//86400*86400,62),('month',month,25)]:
        rows=t.setdefault(mode,[])
        if not rows or rows[-1]['timestamp']!=stamp:
            rows.append(dict(timestamp=stamp,rx=0,tx=0))
            del rows[:-limit]
        targets.append(rows[-1])
    for direction in ['rx','tx']:
        k=name+'_'+direction
        delta=raw[k]-prev.get(k,0)
        for target in targets:
            target[direction]+=delta if delta>=0 else raw[k]
db.update(last=raw,boot=boot)
tmp=state.with_suffix('.tmp')
tmp.write_text(json.dumps(db,separators=(',',':')))
tmp.replace(state)
