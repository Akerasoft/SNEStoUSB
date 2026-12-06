#!/usr/bin/env python3
"""Akerasoft 2026. Screen saved KiCad GND polygons; not a DRC or field solver."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from net_aliases import canonical_net, net_names
from usb_routing_audit import parse, get

USB = {'USB_DP', 'USB_DM', 'MCU_DP', 'MCU_DM'}
LAYERS = ('F.Cu', 'B.Cu')
STEP = .05
STITCH = [(115.2375,120.15), (120.8209,112.6163)]

def children(n, key):
    return [x for x in n if isinstance(x,list) and x and x[0]==key]

def pt(v):
    return tuple(map(float,v[:2]))

def polygon(node):
    pts = [pt(x[1:]) for x in children(get(node,'pts',[]),'xy')]
    if len(pts)<3:
        raise ValueError('Invalid filled polygon')
    return pts

def area(p):
    return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1])))/2

class Polygon:
    def __init__(self,p):
        self.p=p
        self.bounds=(min(x for x,y in p),min(y for x,y in p),max(x for x,y in p),max(y for x,y in p))
        self.edges=list(zip(p,p[1:]+p[:1]))
    def contains(self,q):
        x,y=q; a,b,c,d=self.bounds
        if not (a<=x<=c and b<=y<=d): return False
        inside=False
        for (x1,y1),(x2,y2) in self.edges:
            if (y1>y)!=(y2>y) and x < (x2-x1)*(y-y1)/(y2-y1)+x1:
                inside=not inside
        return inside

def audit(board):
    raw=board.read_bytes(); root=parse(raw.decode('utf-8-sig'))
    names=net_names(root)
    def net(n):
        v=get(n,'net',[''])[0]
        return names.get(v,canonical_net(v))
    polys={l:[] for l in LAYERS}; zones=[]
    for z in children(root,'zone'):
        zn=canonical_net(get(z,'net_name',[net(z)])[0])
        if zn!='GND': continue
        layers=get(z,'layers',get(z,'layer',[]))
        if len(layers)!=1 or layers[0] not in LAYERS:
            raise ValueError('Unsupported GND zone layer configuration')
        layer=layers[0]; fills=children(z,'filled_polygon')
        if not fills: raise ValueError(f'GND zone {layer} has no saved filled polygons; refill and save first')
        p=[]
        for f in fills:
            if get(f,'layer',[layer]) != [layer]: raise ValueError('Unexpected filled polygon layer')
            p.append(Polygon(polygon(f)))
        polys[layer].extend(p)
        zones.append({'layer':layer,'filled_polygon_records':len(p),'sum_polygon_area_mm2':sum(area(x.p) for x in p)})
    if len(zones)!=2 or any(not polys[l] for l in LAYERS): raise ValueError('Expected one saved GND zone on each copper layer')
    def covered(layer,p): return any(poly.contains(p) for poly in polys[layer])
    nets={n:{l:{'track_mm':0.,'projected_over_opposite_ground_mm':0.,'projected_not_over_opposite_ground_mm':0.,'longest_uncovered_run_within_one_segment_mm':0.} for l in LAYERS} for n in sorted(USB)}
    if any(net(n) in USB for n in children(root,'arc')): raise ValueError('USB arcs unsupported')
    for s in children(root,'segment'):
        n=net(s)
        if n not in USB: continue
        l=get(s,'layer')[0]; a,b=pt(get(s,'start')),pt(get(s,'end')); length=math.dist(a,b)
        count=max(1,math.ceil(length/STEP)); delta=length/count
        out=nets[n][l]; out['track_mm']+=length; run=0.
        for i in range(count):
            u=(i+.5)/count; q=(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
            if covered(LAYERS[1-LAYERS.index(l)],q):
                out['projected_over_opposite_ground_mm']+=delta; run=0.
            else:
                out['projected_not_over_opposite_ground_mm']+=delta; run+=delta
                out['longest_uncovered_run_within_one_segment_mm']=max(run,out['longest_uncovered_run_within_one_segment_mm'])
    stitching=[]
    for expected in STITCH:
        matches=[v for v in children(root,'via') if net(v)=='GND' and math.dist(pt(get(v,'at')),expected)<.0001]
        if len(matches)!=1: raise ValueError(f'Expected GND stitch via at {expected}')
        v=matches[0]; p=pt(get(v,'at')); radius=(float(get(v,'size')[0])+float(get(v,'drill')[0]))/4
        if set(get(v,'layers'))!=set(LAYERS): raise ValueError('Unexpected stitching via layers')
        samples=[(p[0]+radius*math.cos(i*math.tau/32),p[1]+radius*math.sin(i*math.tau/32)) for i in range(32)]
        stitching.append({'at_mm':p,'annulus_sample_radius_mm':radius,'samples_per_layer':32,'samples_inside_saved_ground':{l:sum(covered(l,q) for q in samples) for l in LAYERS}})
    return {'board_sha256':hashlib.sha256(raw).hexdigest(),'status':'SCREEN_ONLY','sample_max_step_mm':STEP,'zones':zones,'usb_projection':nets,'stitching_via_annulus_samples':stitching,'limitations':['Polygon record counts are not island counts; summed polygon areas are not independently unioned.','Opposite-layer centerline projection is not electrical return-path continuity, impedance or compliance.','Annulus sampling is not proof of via connectivity or thermal quality.','Polygon boundaries, holes and cutouts use even-odd point inclusion; sampling can miss narrow gaps.','Inspect both layers in KiCad, ESD/shield and crystal regions, and verify DRC separately.']}

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('board',type=Path); ap.add_argument('--output',type=Path); args=ap.parse_args()
    try: result=audit(args.board)
    except (ValueError,KeyError,IndexError,OSError) as e: ap.exit(1,f'Ground fill audit failed: {e}\n')
    data=json.dumps(result,indent=2)+'\n'
    if args.output: args.output.write_text(data,encoding='utf-8')
    print(data,end='')
