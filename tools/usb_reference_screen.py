#!/usr/bin/env python3
"""Akerasoft 2026. Standard-library geometric screen, not a field solver or zone fill.
Sample top USB trace centerlines against bottom non-ground tracks/vias. Pads, holes,
thermal reliefs, zone island removal and edge effects are omitted. Pair proximity
is distance only, not parallelism or coupling. Run on the active PCB.
"""
import argparse
import collections
import json
import math
from pathlib import Path
from net_aliases import canonical_net, net_names
from usb_routing_audit import parse, get, xy

USB = {'USB_DP', 'USB_DM', 'MCU_DP', 'MCU_DM'}
OPPOSITE = {'USB_DP':'USB_DM','USB_DM':'USB_DP','MCU_DP':'MCU_DM','MCU_DM':'MCU_DP'}
STEP = 0.025


def dist_segment(p, a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]
    norm = dx*dx+dy*dy
    u = max(0., min(1., ((p[0]-a[0])*dx+(p[1]-a[1])*dy)/norm)) if norm else 0.
    return math.hypot(p[0]-a[0]-u*dx, p[1]-a[1]-u*dy)


def screen(board):
    root = parse(board.read_text(encoding='utf-8-sig'))
    names = net_names(root)
    tracks, vias, zones = [], [], []
    for n in root:
        if not isinstance(n,list):
            continue
        net = names.get(get(n,'net',[''])[0], canonical_net(get(n,'net',[''])[0]))
        if n[0]=='segment':
            tracks.append((net,get(n,'layer')[0],xy(get(n,'start')),xy(get(n,'end')),float(get(n,'width')[0])))
        elif n[0]=='via':
            vias.append((net,xy(get(n,'at')),float(get(n,'size')[0]),get(n,'layers')))
        elif n[0]=='zone':
            zones.append(n)
        elif n[0]=='arc':
            raise ValueError('Arc geometry not supported by this screen')
    ground = [z for z in zones if canonical_net(get(z,'net_name',[''])[0])=='GND' and get(z,'layer')==['B.Cu']]
    if len(ground)!=1:
        raise ValueError('Expected exactly one bottom GND zone')
    clearance = float(get(get(ground[0],'connect_pads'),'clearance')[0])
    bottom = [(n,a,b,w/2) for n,l,a,b,w in tracks if l=='B.Cu' and n!='GND']
    bottom += [(n,p,p,d/2) for n,p,d,layers in vias if n!='GND' and 'B.Cu' in layers]
    res = {'board_thickness_mm':float(get(get(root,'general'),'thickness')[0]),'explicit_stackup':get(get(root,'setup'),'stackup') is not None,'zones':[{'net':get(z,'net_name'),'layer':get(z,'layer'),'saved_filled_polygons':sum(isinstance(x,list) and x[0]=='filled_polygon' for x in z)} for z in zones], 'zone_clearance_mm':clearance,'sampling_max_step_mm':STEP,'nets':{},'signal_vias':[]}
    for net in sorted(USB):
        selected=[t for t in tracks if t[0]==net]
        opposite=[t for t in tracks if t[0]==OPPOSITE[net]]
        out={'front_mm':0.,'back_mm':0.,'front_projected_near_bottom_nonground_mm':0.,'front_potential_void_nets':{},'same_layer_opposite_within_1mm_mm':0.,'widths_mm':sorted({t[4] for t in selected})}
        counts=collections.defaultdict(float)
        for _,layer,a,b,w in selected:
            length=math.dist(a,b)
            out['front_mm' if layer=='F.Cu' else 'back_mm']+=length
            samples=max(1,math.ceil(length/STEP)); delta=length/samples
            for i in range(samples):
                u=(i+.5)/samples; p=(a[0]+u*(b[0]-a[0]),a[1]+u*(b[1]-a[1]))
                if any(l==layer and dist_segment(p,c,d)<=1. for _,l,c,d,_ in opposite):
                    out['same_layer_opposite_within_1mm_mm']+=delta
                if layer=='F.Cu':
                    hit={n for n,c,d,r in bottom if dist_segment(p,c,d)<=r+clearance}
                    if hit:
                        out['front_projected_near_bottom_nonground_mm']+=delta
                        for n in hit: counts[n]+=delta
        out['front_potential_void_nets']=dict(sorted(counts.items()))
        res['nets'][net]=out
    for net,p,d,layers in vias:
        if net in USB:
            nearest=min((math.dist(p,q),q) for n,q,_,_ in vias if n=='GND')
            res['signal_vias'].append({'net':net,'at_mm':p,'nearest_ground_via_mm':nearest[0],'ground_via_at_mm':nearest[1]})
    return res


def microstrip(w,s,h,er,t):
    # First-order ideal uniform edge-coupled microstrip, TI SNLA187.
    z=87/math.sqrt(er+1.41)*math.log(5.98*h/(0.8*w+t))
    return 2*z*(1-0.48*math.exp(-0.96*s/h))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('board',nargs='?',type=Path,default=Path(__file__).resolve().parents[1]/'hardware'/'SNEStoUSB.kicad_pcb')
    args=parser.parse_args()
    result=screen(args.board)
    result['illustrative_uniform_microstrip_only']=[{'width_mm':.25,'gap_mm':s,'dielectric_height_mm':h,'er':er,'copper_mm':.035,'estimated_ohm':microstrip(.25,s,h,er,.035)} for h in (1.45,1.53) for er in (4.0,4.6) for s in (.2,.25)]
    print(json.dumps(result,indent=2))
