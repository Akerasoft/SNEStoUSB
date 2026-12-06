#!/usr/bin/env python3
"""Endpoint-only filtered supply audit; no component or zone conduction model."""
import argparse,json,math,hashlib
from pathlib import Path
from net_aliases import canonical_net, net_names
from ground_fill_audit import parse,get,children,pt
from esd_return_audit import transform
from power_path_audit import node,add,path,resistance

def audit(board):
    raw=board.read_bytes(); r=parse(raw.decode('utf-8-sig')); nets=net_names(r); net=lambda x:nets.get(get(x,'net',[''])[0],canonical_net(get(x,'net',[''])[0])); g={n:{} for n in ('5V','AVCC_FILTERED','UCAP')}; pads={}; seen=set(); dup=0
    for f in children(r,'footprint'):
        ref=next(x[2] for x in f if isinstance(x,list) and x[:2] in (['property','Reference'],['fp_text','reference'])); loc=get(f,'at'); ang=float(loc[2]) if len(loc)>2 else 0
        for p in children(f,'pad'):
            n=net(p);xy=transform(pt(get(p,'at')),pt(loc),ang);ls=['F.Cu','B.Cu'] if p[2]=='thru_hole' else ['F.Cu']; k=ref+'.'+p[1]
            if k in pads:continue
            pads[k]=(n,[node(xy,l) for l in ls])
            if n in g and len(ls)==2:add(g[n],*pads[k][1],0.,0.)
    for s in children(r,'segment'):
        n=net(s)
        if n not in g:continue
        a,b=pt(get(s,'start')),pt(get(s,'end'));l=get(s,'layer')[0];w=float(get(s,'width')[0]);u,v=node(a,l),node(b,l);key=(n,*sorted((u,v)),w)
        if key in seen:dup+=1;continue
        seen.add(key);d=math.dist(a,b);add(g[n],u,v,d,resistance(d,w))
    for v in children(r,'via'):
        n=net(v)
        if n in g:
            p=pt(get(v,'at'));add(g[n],node(p,'F.Cu'),node(p,'B.Cu'),0.,0.)
    expected={'U1.4':'5V','U1.31':'5V','U1.32':'AVCC_FILTERED','FB1.1':'5V','FB1.2':'AVCC_FILTERED','C4.1':'AVCC_FILTERED','C4.2':'GND','U1.27':'UCAP','J2.1':'5V','J2.2':'SNES_CLK','J2.3':'SNES_LATCH','J2.4':'SNES_DATA','J2.7':'GND'}
    for k,n in expected.items():
        if pads[k][0]!=n:raise ValueError('Unexpected net '+k)
    if {k for k,p in pads.items() if p[0]=='AVCC_FILTERED'}!={'U1.32','FB1.2','C4.1'}:raise ValueError('Filtered supply membership mismatch')
    starts=sum([pads['J1.'+p][1] for p in ('A4','A9','B4','B9')],[])
    for p in ('A4','A9','B4','B9'):
        if pads['J1.'+p][0]!='5V':raise ValueError('VBUS pad net mismatch')
    main={k:path(g['5V'],starts,p[1]) for k,p in pads.items() if p[0]=='5V'}
    fil={k:path(g['AVCC_FILTERED'],pads['FB1.2'][1],pads[k][1]) for k in ('U1.32','C4.1')}
    caps={a+'->'+b:path(g[pads[a][0]],pads[a][1],pads[b][1]) for a,b in [('U1.27','C1.1'),('U1.4','C3.1'),('U1.31','C2.1'),('U1.32','C4.1')]}
    # Exact copper endpoint graphs do not model ferrite conduction or cross-net geometrical shorts.
    if dup:raise ValueError('Duplicate power segment records')
    return {'status':'SCREEN_ONLY','board_sha256':hashlib.sha256(raw).hexdigest(),'expected_pad_nets':expected,'VBUS_paths':main,'filtered_paths_from_FB1_output':fil,'decoupling_supply_paths':caps,'duplicate_power_segment_records':dup,'limitations':['Endpoint graphs only; cross-net geometry, zones, bead impedance and physical continuity not modeled.','DC trace estimates assume 35 um copper at 20 C and omit via barrels, pad spreading, contacts and return paths.','KiCad DRC, schematic parity, physical testing and filter characterization required.']}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('board',type=Path);p.add_argument('--output',type=Path);a=p.parse_args();s=json.dumps(audit(a.board),indent=2)+'\n';print(s,end='');
    if a.output:a.output.write_text(s,encoding='utf-8')
