#!/usr/bin/env python3
"""Akerasoft 2026: v0.85 local oscillator-ground connection and saved-fill screen."""
import argparse, hashlib, json, math
from pathlib import Path
from net_aliases import canonical_net, net_names
from ground_fill_audit import parse, get, children, pt, polygon, Polygon, LAYERS
from crystal_audit import audit as crystal_audit

EXPECTED = {'C6.2': ((112.8,114.0),(113.2,112.8)),
            'Y1.4': ((115.0,112.8),(115.0,111.6))}

def audit(board):
    raw=board.read_bytes(); root=parse(raw.decode('utf-8-sig'))
    names=net_names(root)
    def net(n):
        v=get(n,'net',[''])[0]; return names.get(v,canonical_net(v))
    crystal=crystal_audit(board)
    polys={l:[] for l in LAYERS}
    for z in children(root,'zone'):
        if canonical_net(get(z,'net_name',[net(z)])[0])!='GND': continue
        l=get(z,'layer',get(z,'layers',[]))[0]
        for f in children(z,'filled_polygon'): polys[l].append(Polygon(polygon(f)))
    if not all(polys.values()): raise ValueError('Missing saved ground fill')
    def near(a,b): return math.dist(a,b)<.0001
    result={}
    for label,(pad,xy) in EXPECTED.items():
        actual=crystal['pads'][label]
        if actual['net']!='GND' or not near(actual['center_mm'],pad): raise ValueError(f'Unexpected pad {label}')
        vs=[v for v in children(root,'via') if net(v)=='GND' and near(pt(get(v,'at')),xy)]
        if len(vs)!=1: raise ValueError(f'Expected one GND via at {xy}')
        v=vs[0]; size=float(get(v,'size')[0]); drill=float(get(v,'drill')[0]); radius=(size+drill)/4
        if abs(size-.6)>1e-6 or abs(drill-.3)>1e-6 or set(get(v,'layers'))!=set(LAYERS): raise ValueError('Unexpected via geometry')
        ts=[t for t in children(root,'segment') if net(t)=='GND' and get(t,'layer')==['F.Cu'] and ((near(pt(get(t,'start')),pad) and near(pt(get(t,'end')),xy)) or (near(pt(get(t,'end')),pad) and near(pt(get(t,'start')),xy)))]
        if len(ts)!=1 or abs(float(get(ts[0],'width')[0])-.25)>1e-6: raise ValueError(f'Expected direct GND trace for {label}')
        samples=[(xy[0]+radius*math.cos(i*math.tau/32),xy[1]+radius*math.sin(i*math.tau/32)) for i in range(32)]
        result[label]={'via_mm':xy,'direct_trace_mm':math.dist(pad,xy),'via_size_mm':size,'via_drill_mm':drill,'samples_per_layer':32,'annulus_samples_inside_saved_ground':{l:sum(any(p.contains(q) for p in polys[l]) for q in samples) for l in LAYERS}}
    return {'status':'SCREEN_ONLY','board_sha256':hashlib.sha256(raw).hexdigest(),'local_ground_connections':result,'limitations':['Samples are geometric only; DRC and physical oscillator startup/drive/EMC tests remain required.','No via-barrel inductance or return-path impedance measurement.']}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('board',type=Path);p.add_argument('--output',type=Path);a=p.parse_args()
    try: data=json.dumps(audit(a.board),indent=2)+'\n'
    except (ValueError,KeyError,IndexError,OSError) as e:p.exit(1,f'Oscillator ground audit failed: {e}\n')
    if a.output:a.output.write_text(data,encoding='utf-8')
    print(data,end='')
