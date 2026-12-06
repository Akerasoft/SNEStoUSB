#!/usr/bin/env python3
"""Akerasoft 2026: crystal track geometry and saved-ground projection screening."""
import argparse, hashlib, heapq, json, math
from pathlib import Path
from net_aliases import canonical_net, net_names
from ground_fill_audit import parse, get, children, pt, polygon, Polygon, LAYERS
from esd_return_audit import transform


def shortest(graph, start, finish):
    queue = [(0., start)]; best = {start: 0.}
    while queue:
        dist, node = heapq.heappop(queue)
        if dist != best[node]: continue
        if node == finish: return dist
        for other, length in graph.get(node, []):
            d = dist + length
            if d < best.get(other, math.inf):
                best[other] = d; heapq.heappush(queue, (d, other))
    raise ValueError('No endpoint-connected route')


def node(p, layer): return (round(p[0], 5), round(p[1], 5), layer)


def audit(board):
    raw = board.read_bytes(); root = parse(raw.decode('utf-8-sig'))
    names = net_names(root)
    def net(n):
        v=get(n,'net',[''])[0]; return names.get(v,canonical_net(v))
    polys={l:[] for l in LAYERS}
    for z in children(root,'zone'):
        if canonical_net(get(z,'net_name',[net(z)])[0])!='GND': continue
        l=get(z,'layer',get(z,'layers',[]))[0]
        for f in children(z,'filled_polygon'): polys[l].append(Polygon(polygon(f)))
    if not all(polys.values()): raise ValueError('Saved ground polygons required on both layers')
    def covered(l,p): return any(poly.contains(p) for poly in polys[l])
    pads={}; values={}
    for f in children(root,'footprint'):
        ref=next(x[2] for x in f if isinstance(x,list) and x[:2] in (['property','Reference'],['fp_text','reference']))
        if ref not in ('U1','Y1','C6','C7'): continue
        values[ref]=next(x[2] for x in f if isinstance(x,list) and x[:2] in (['property','Value'],['fp_text','value']))
        loc=get(f,'at'); a=float(loc[2]) if len(loc)>2 else 0.
        for p in children(f,'pad'):
            pads[f'{ref}.{p[1]}']={'center_mm':transform(pt(get(p,'at')),pt(loc),a),'size_mm':pt(get(p,'size')),'net':net(p)}
    result={}
    for n, ids in [('XTAL1',('U1.1','Y1.1','C6.1')),('XTAL2',('U1.2','Y1.3','C7.1'))]:
        if any(pads[i]['net']!=n for i in ids): raise ValueError('Unexpected oscillator net assignment')
        if any(net(s)==n for s in children(root,'arc')): raise ValueError('Arcs unsupported')
        graph={}; by_layer={l:0. for l in LAYERS}; cov={l:0. for l in LAYERS}
        def edge(a,b,d):
            graph.setdefault(a,[]).append((b,d)); graph.setdefault(b,[]).append((a,d))
        for s in children(root,'segment'):
            if net(s)!=n: continue
            a,b=pt(get(s,'start')),pt(get(s,'end')); l=get(s,'layer')[0]; d=math.dist(a,b)
            edge(node(a,l),node(b,l),d); by_layer[l]+=d
            count=max(1,math.ceil(d/.05)); opposite=LAYERS[1-LAYERS.index(l)]
            for i in range(count):
                t=(i+.5)/count; p=(a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1]))
                if covered(opposite,p): cov[l]+=d/count
        vias=[pt(get(v,'at')) for v in children(root,'via') if net(v)==n]
        for v in vias: edge(node(v,'F.Cu'),node(v,'B.Cu'),0.)
        m,y,c=[node(pads[i]['center_mm'],'F.Cu') for i in ids]
        result[n]={'MCU_to_crystal_mm':shortest(graph,m,y),'crystal_to_cap_mm':shortest(graph,y,c),'MCU_to_cap_mm':shortest(graph,m,c),'total_by_layer_mm':by_layer,'opposite_ground_covered_mm':cov,'signal_vias_mm':vias}
    ground_vias=[pt(get(v,'at')) for v in children(root,'via') if net(v)=='GND']
    ground={}
    for label in ['U1.3','Y1.2','Y1.4','C6.2','C7.2']:
        if pads[label]['net']!='GND': raise ValueError('Unexpected ground pad')
        p=pads[label]['center_mm']; v=min(ground_vias,key=lambda v:math.dist(p,v))
        ground[label]={'nearest_ground_via_mm':v,'center_distance_mm':math.dist(p,v),'pad_center_in_top_fill':covered('F.Cu',p)}
    # Centerline samples within nominal Y1 5 x 3.2 mm body; only a screen, not copper extent.
    a,b=pads['Y1.1']['center_mm'],pads['Y1.3']['center_mm']; cx,cy=(a[0]+b[0])/2,(a[1]+b[1])/2
    under={}
    for s in children(root,'segment'):
        n=net(s); l=get(s,'layer')[0]
        if n in ('XTAL1','XTAL2','GND'): continue
        a,b=pt(get(s,'start')),pt(get(s,'end')); d=math.dist(a,b); count=max(1,math.ceil(d/.05))
        k=sum(abs(a[0]+(i+.5)/count*(b[0]-a[0])-cx)<=2.5 and abs(a[1]+(i+.5)/count*(b[1]-a[1])-cy)<=1.6 for i in range(count))
        if k: under[f'{l}:{n}']=under.get(f'{l}:{n}',0.)+k*d/count
    return {'board_sha256':hashlib.sha256(raw).hexdigest(),'status':'SCREEN_ONLY','values':values,'pads':{k:v for k,v in pads.items() if k.startswith(('Y1.','C6.','C7.')) or k in ('U1.1','U1.2','U1.3')},'oscillator_nets':result,'ground_pad_screen':ground,'unrelated_trace_centerline_under_Y1_mm':under,'limitations':['Planar centerline lengths exclude via barrels and pad interiors; graph assumes segment endpoint joins.','Opposite-layer projection and nearest-via distance do not establish electrical return path or parasitic capacitance.','Body screen assumes the current unrotated 5 x 3.2 mm footprint; excludes pads/vias and trace width.','No startup, frequency, drive level, negative resistance or assembly approval.']}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('board',type=Path);p.add_argument('--output',type=Path);a=p.parse_args()
    try: data=json.dumps(audit(a.board),indent=2)+'\n'
    except (ValueError,KeyError,IndexError,OSError) as e:p.exit(1,f'Crystal audit failed: {e}\n')
    if a.output:a.output.write_text(data,encoding='utf-8')
    print(data,end='')
