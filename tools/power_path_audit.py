#!/usr/bin/env python3
"""Akerasoft 2026: endpoint-only DC power path and decoupling geometry screen."""
import argparse, hashlib, heapq, json, math, re
from pathlib import Path
from net_aliases import canonical_net, net_names
from ground_fill_audit import parse, get, children, pt
from esd_return_audit import transform

def node(p,l): return (round(p[0],5),round(p[1],5),l)
def add(g,a,b,length,ohms):
    g.setdefault(a,[]).append((b,length,ohms));g.setdefault(b,[]).append((a,length,ohms))
def path(g,starts,ends):
    q=[(0.,0.,s) for s in starts];heapq.heapify(q);best={s:0. for s in starts}
    while q:
        r,d,u=heapq.heappop(q)
        if r!=best[u]:continue
        if u in ends:return {'planar_mm':d,'trace_ohms_20C':r,'drop_mV_at_100mA':r*100}
        for v,dl,dr in g.get(u,[]):
            if r+dr<best.get(v,math.inf):best[v]=r+dr;heapq.heappush(q,(r+dr,d+dl,v))
    raise ValueError('No endpoint-connected power path')
def resistance(length,width,thickness=.035):
    if width<=0 or thickness<=0 or length<0:raise ValueError('Invalid copper geometry')
    return .00001724*length/(width*thickness)
def audit(board,firmware):
    raw=board.read_bytes();root=parse(raw.decode('utf-8-sig'));names=net_names(root)
    def net(n):
        v=get(n,'net',[''])[0];return names.get(v,canonical_net(v))
    pads={};values={};graphs={n:{} for n in ('5V','UCAP')};seen=set();duplicates=0
    for f in children(root,'footprint'):
        ref=next(x[2] for x in f if isinstance(x,list) and x[:2] in (['property','Reference'],['fp_text','reference']))
        values[ref]=next(x[2] for x in f if isinstance(x,list) and x[:2] in (['property','Value'],['fp_text','value']))
        loc=get(f,'at');angle=float(loc[2]) if len(loc)>2 else 0
        for p in children(f,'pad'):
            n=net(p);xy=transform(pt(get(p,'at')),pt(loc),angle);ls=['F.Cu','B.Cu'] if p[2]=='thru_hole' else ['F.Cu'];key=f'{ref}.{p[1]}'
            if key in pads:continue # duplicate shield pad labels not used
            pads[key]={'net':n,'center_mm':xy,'nodes':[node(xy,l) for l in ls]}
            if n in graphs and len(ls)==2:add(graphs[n],*pads[key]['nodes'],0.,0.)
    for s in children(root,'arc'):
        if net(s) in graphs:raise ValueError('Power arcs unsupported')
    for s in children(root,'segment'):
        n=net(s)
        if n not in graphs:continue
        a,b=pt(get(s,'start')),pt(get(s,'end'));l=get(s,'layer')[0];w=float(get(s,'width')[0]);u,v=node(a,l),node(b,l);key=(n,*sorted((u,v)),w)
        if key in seen:duplicates+=1;continue
        seen.add(key);d=math.dist(a,b);add(graphs[n],u,v,d,resistance(d,w))
    for v in children(root,'via'):
        n=net(v)
        if n in graphs:
            p=pt(get(v,'at'));add(graphs[n],node(p,'F.Cu'),node(p,'B.Cu'),0.,0.)
    expected={'U1.4':'5V','U1.31':'5V','U1.32':'5V','U1.27':'UCAP','U1.3':'GND','U1.28':'GND','J3.2':'5V','J2.1':'5V','D1.5':'5V','R1.1':'CC1','R2.1':'CC2','R1.2':'GND','R2.2':'GND'}
    for i in range(1,6):expected.update({f'C{i}.1':'UCAP' if i==1 else '5V',f'C{i}.2':'GND'})
    for p,n in expected.items():
        if pads[p]['net']!=n:raise ValueError(f'Unexpected net {p}')
    sources=['J1.'+p for p in ('A4','A9','B4','B9')]
    if any(pads[p]['net']!='5V' for p in sources):raise ValueError('Unexpected VBUS')
    starts=sum([pads[p]['nodes'] for p in sources],[])
    targets=['U1.4','U1.31','U1.32','C2.1','C3.1','C4.1','C5.1','D1.5','J2.1','J3.2']
    paths={p:path(graphs['5V'],starts,pads[p]['nodes']) for p in targets}
    caps={}
    for a,b in [('U1.27','C1.1'),('U1.4','C3.1'),('U1.31','C2.1'),('U1.32','C4.1')]:
        n=pads[a]['net'];caps[f'{a}->{b}']=path(graphs[n],pads[a]['nodes'],pads[b]['nodes'])
    desc=(firmware/'src/descriptors.c').read_text();main=(firmware/'src/main.c').read_text()
    m=re.search(r'\.MaxPowerConsumption\s*=\s*USB_CONFIG_POWER_MA\((\d+)\)',desc)
    if not m:raise ValueError('Power descriptor not found')
    return {'status':'SCREEN_ONLY','board_sha256':hashlib.sha256(raw).hexdigest(),'power_pad_nets':{p:pads[p]['net'] for p in expected},'component_values':{r:values[r] for r in ['C1','C2','C3','C4','C5','R1','R2']},'VBUS_paths':paths,'decoupling_supply_paths':caps,'duplicate_power_segment_records':duplicates,'descriptor_max_mA':int(m.group(1)),'application_suspend_handler_present':bool(re.search(r'\bvoid\s+EVENT_USB_Device_Suspend\s*\(',main)),'limitations':['Minimum modeled trace-resistance path from any VBUS pad; zero-cost via and plated-hole transitions; excludes cable, contacts, ground return, pad spreading, temperature, parallel paths and transient inductance. Not a measured voltage drop or circuit simulation.','Assumed 35 um copper and 20 C; endpoint graph only, no copper zone conduction.','Capacitor assignments are review choices, not exclusive electrical connections. No actual current, effective capacitance, voltage or compliance proof.']}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('board',type=Path);p.add_argument('--firmware',type=Path,default=Path('firmware'));p.add_argument('--output',type=Path);a=p.parse_args()
    try:s=json.dumps(audit(a.board,a.firmware),indent=2)+'\n'
    except (ValueError,KeyError,IndexError,OSError) as e:p.exit(1,f'Power audit failed: {e}\n')
    if a.output:a.output.write_text(s,encoding='utf-8')
    print(s,end='')
