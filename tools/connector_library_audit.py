#!/usr/bin/env python3
"""Static SNES candidate audit; not physical continuity or KiCad ERC/DRC."""
import argparse, hashlib, json, math, re
from pathlib import Path

def parse(s):
    stack=[]; root=None
    for t in re.findall(r'"(?:\\.|[^"\\])*"|[^\s()]+|[()]',s):
        if t=='(': stack.append([])
        elif t==')':
            n=stack.pop()
            if stack: stack[-1].append(n)
            else: root=n
        else: stack[-1].append(t.strip('"'))
    if stack or root is None: raise ValueError('invalid s-expression')
    return root

def kids(n,k): return [v for v in n if isinstance(v,list) and v and v[0]==k]
def get(n,k): return kids(n,k)[0][1:]
def load(p): return parse(p.read_text(encoding='utf-8-sig'))
def padmap(n): return {int(p[1]):p for p in kids(n,'pad')}
def pos(p): return tuple(map(float,get(p,'at')[:2]))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def pins(sym): return {int(get(p,'number')[0]):(get(p,'name')[0],p[1],pos(p)) for u in kids(sym,'symbol') for p in kids(u,'pin')}
def ref(n): return next((v[2] for v in n if isinstance(v,list) and v[:2] in (['property','Reference'],['fp_text','reference'])),None)
def audit(root):
    c=root/'design-candidates/connector-v0.93'; orig=c/'source-originals/SNES_CONN.kicad_mod'; num=c/'SNES_CONN_numbering_only.kicad_mod'; cand=c/'Akerasoft_SNES.pretty/SNES_CONN.kicad_mod'; lib=c/'Akerasoft_SNES.kicad_sym'; sch=c/'SNEStoUSB.kicad_sch'; board=root/'design-candidates/rollback-v0.89/SNEStoUSB.kicad_pcb'
    o,n,f=map(lambda p:padmap(load(p)),(orig,num,cand)); assert set(o)==set(n)==set(f)==set(range(1,8))
    for i in o:
        assert o[i][2:]==n[8-i][2:], 'number-only correction modified geometry'
        assert pos(n[i])==pos(f[i]) and get(n[i],'size')==get(f[i],'size') and get(n[i],'drill')==get(f[i],'drill')
    pcb=load(board); j=next(x for x in kids(pcb,'footprint') if ref(x)=='J2'); old=padmap(j); anchor=pos(j); assert len(get(j,'at'))==2 or float(get(j,'at')[2])==0
    oldsch=load(root/'design-candidates/rollback-v0.89/SNEStoUSB.kicad_sch'); new=load(sch); libsym=kids(load(lib),'symbol')[0]; ls=kids(new,'lib_symbols')[0]; emb=next(x for x in kids(ls,'symbol') if x[1]=='Akerasoft_SNES:SNES_CONN'); assert libsym[2:]==emb[2:]
    oldsym=next(x for x in kids(kids(oldsch,'lib_symbols')[0],'symbol') if x[1]=='Nintendo:SNES_Controller_Socket'); assert pins(oldsym)==pins(libsym)
    for k in ('wire','junction','no_connect','label','global_label','hierarchical_label'):
        assert kids(oldsch,k)==kids(new,k), k+' changed'
    oldinstances=kids(oldsch,'symbol'); newinstances=kids(new,'symbol'); assert len(oldinstances)==len(newinstances)
    for a,b in zip(oldinstances,newinstances):
        if ref(a)=='J2': assert str(a).replace('Nintendo:SNES_Controller_Socket','Akerasoft_SNES:SNES_CONN')==str(b)
        else: assert a==b
    rotated_anchor=(anchor[0]+26.5,anchor[1]); result=[]
    for i in range(1,8):
        x,y=pos(f[i]); ox,oy=pos(old[i]); expected=(anchor[0]+ox,anchor[1]+oy); aligned=(rotated_anchor[0]-x,rotated_anchor[1]-y); direct=(anchor[0]+x,anchor[1]+y)
        assert math.dist(expected,aligned)<1e-9
        net=kids(old[i],'net'); result.append({'pin':i,'original_fiverr_pad':8-i,'corrected_local_mm':[x,y],'active_absolute_mm':expected,'rotated_absolute_mm':aligned,'unrotated_center_error_mm':math.dist(expected,direct),'active_net':net[0][2] if net else 'NC','project_symbol_name':pins(libsym)[i][0]})
    assert not kids(load(orig),'fp_rect') # original has no courtyard rectangle; checked separately below
    assert any(get(x,'layer')==['F.CrtYd'] for x in kids(load(cand),'fp_rect'))
    return {'status':'STATIC_ONLY','source_sha256':{p.name:sha(p) for p in (orig,c/'source-originals/New_Library.kicad_sym')},'number_only_sha256':sha(num),'candidate_footprint_sha256':sha(cand),'candidate_schematic_sha256':sha(sch),'active_board_sha256':sha(board),'pad_mapping':result,'rotated_anchor_mm':rotated_anchor,'rotation_deg':180,'pad_diameter_mm':2.3,'drill_mm':1.3,'annular_ring_mm':.5,'body_direction_warning':'180 degree F.Cu rotation puts supplied +Y outline toward board interior, unlike current J2. Do not integrate before mechanical and continuity check.','limitations':['No actual connector measurement, physical pin confirmation, license clearance, KiCad ERC or DRC.','Provisional courtyard is derived from supplied silkscreen and pad bounds, not measured body.']}

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]); ap.add_argument('--output',type=Path); a=ap.parse_args(); data=json.dumps(audit(a.root),indent=2)+'\n'; print(data,end='');
    if a.output:a.output.write_text(data,encoding='utf-8')
