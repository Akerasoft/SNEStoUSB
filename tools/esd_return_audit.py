#!/usr/bin/env python3
"""Akerasoft 2026. Geometric ESD/shield return screening on a saved KiCad board."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from net_aliases import canonical_net, net_names
from ground_fill_audit import parse, get, children, pt, polygon, Polygon, LAYERS

def capsule_samples(w,h,n=64):
    # Equally spaced along a capsule perimeter; circle is the zero straight-length case.
    swap=w>h
    if swap: w,h=h,w
    r=w/2; a=(h-w)/2; straight=2*a; arc=math.pi*r; perimeter=2*straight+2*arc
    for i in range(n):
        s=perimeter*(i+.5)/n
        if s<straight: x,y=r,-a+s
        elif s<straight+arc:
            t=(s-straight)/r; x,y=r*math.cos(t),a+r*math.sin(t)
        elif s<2*straight+arc: x,y=-r,a-(s-straight-arc)
        else:
            t=math.pi+(s-2*straight-arc)/r; x,y=r*math.cos(t),-a+r*math.sin(t)
        yield (y,x) if swap else (x,y)

def transform(p,origin,angle):
    t=math.radians(-angle); x,y=p
    return (origin[0]+x*math.cos(t)-y*math.sin(t),origin[1]+x*math.sin(t)+y*math.cos(t))

def audit(board):
    raw=board.read_bytes(); root=parse(raw.decode('utf-8-sig')); names=net_names(root)
    def net(n):
        v=get(n,'net',[''])[0]; return names.get(v,canonical_net(v))
    polys={l:[] for l in LAYERS}
    for z in children(root,'zone'):
        if canonical_net(get(z,'net_name',[net(z)])[0])!='GND':continue
        layers=get(z,'layers',get(z,'layer',[]))
        if len(layers)!=1 or layers[0] not in LAYERS:raise ValueError('Unsupported ground zone')
        for p in children(z,'filled_polygon'):polys[layers[0]].append(Polygon(polygon(p)))
    if any(not polys[l] for l in LAYERS):raise ValueError('Missing saved GND copper on one or both layers')
    def sample(points):
        return {l:sum(any(poly.contains(p) for poly in polys[l]) for p in points) for l in LAYERS}
    ground_vias=[v for v in children(root,'via') if net(v)=='GND']; j1=[]; d1=None
    for ft in children(root,'footprint'):
        ref=next(x[2] for x in ft if isinstance(x,list) and x[:2] in (['property','Reference'],['fp_text','reference']))
        if ref not in ('D1','J1'):continue
        loc=get(ft,'at'); origin=pt(loc); fa=float(loc[2]) if len(loc)>2 else 0.
        for p in children(ft,'pad'):
            if net(p)!='GND':continue
            pa=get(p,'at'); xy=transform(pt(pa),origin,fa); angle=float(pa[2]) if len(pa)>2 else fa
            if ref=='D1' and p[1]=='2':d1=xy
            if ref!='J1':continue
            if p[2]!='thru_hole' or p[3] not in ('circle','oval'):raise ValueError('Unexpected J1 ground pad geometry')
            w,h=map(float,get(p,'size')); drill=get(p,'drill'); dims=[float(x) for x in drill if x!='oval']; dw,dh=(dims*2 if len(dims)==1 else dims)
            if min(w-dw,h-dh)<=0:raise ValueError('Invalid pad annulus')
            # Mid-annulus, and an external contour 0.05 mm beyond pad edge. Neither proves a thermal connection.
            mid=[transform(q,xy,angle) for q in capsule_samples((w+dw)/2,(h+dh)/2)]
            outside=[transform(q,xy,angle) for q in capsule_samples(w+.1,h+.1)]
            j1.append({'pad':p[1],'center_mm':xy,'samples_per_contour':64,'mid_annulus_in_fill':sample(mid),'outside_pad_in_fill':sample(outside)})
    if d1 is None or len(j1)!=8:raise ValueError('Expected D1.2 and eight J1 ground pads')
    nearest=min(ground_vias,key=lambda v:math.dist(d1,pt(get(v,'at')))); xy=pt(get(nearest,'at')); rad=(float(get(nearest,'size')[0])+float(get(nearest,'drill')[0]))/4
    pts=[(xy[0]+rad*math.cos(i*math.tau/32),xy[1]+rad*math.sin(i*math.tau/32)) for i in range(32)]
    direct=[s for s in children(root,'segment') if net(s)=='GND' and get(s,'layer')==['F.Cu'] and ((math.dist(pt(get(s,'start')),d1)<1e-5 and math.dist(pt(get(s,'end')),xy)<1e-5) or (math.dist(pt(get(s,'end')),d1)<1e-5 and math.dist(pt(get(s,'start')),xy)<1e-5))]
    if len(direct)!=1:raise ValueError('Expected direct D1 ground segment to nearest via')
    return {'board_sha256':hashlib.sha256(raw).hexdigest(),'status':'SCREEN_ONLY','D1_ground':{'pad_center_mm':d1,'via_center_mm':xy,'direct_track_length_mm':math.dist(d1,xy),'direct_track_width_mm':float(get(direct[0],'width')[0]),'via_diameter_mm':float(get(nearest,'size')[0]),'via_drill_mm':float(get(nearest,'drill')[0]),'annulus_samples_per_layer':32,'via_annulus_in_fill':sample(pts)},'J1_ground_pads':j1,'limitations':['Saved zone polygons are not complete copper geometry: tracks, pad annuli and plated barrels are separate.','Contour sample counts are not thermal spoke counts or connectivity tests.','A low count does not establish disconnection; DRC and visual review remain necessary.','No ESD transient, return inductance, impedance, shield current or compliance simulation.']}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('board',type=Path);p.add_argument('--output',type=Path);args=p.parse_args()
    try: result=audit(args.board)
    except (ValueError,KeyError,IndexError,OSError) as e:p.exit(1,f'ESD audit failed: {e}\n')
    data=json.dumps(result,indent=2)+'\n'
    if args.output:args.output.write_text(data,encoding='utf-8')
    print(data,end='')
