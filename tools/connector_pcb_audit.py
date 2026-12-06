"""Static comparison of isolated connector-v0.95 against validated active board."""
import argparse,json,math
from pathlib import Path
from connector_library_audit import load,kids,get,ref,padmap,pos,sha
from usb_routing_audit import audit as usb

def audit(root):
    c=root/'design-candidates/connector-v0.95'; a=root/'design-candidates/rollback-v0.89/SNEStoUSB.kicad_pcb'; b=c/'SNEStoUSB.kicad_pcb'
    old,new=load(a),load(b)
    def is_j2(x):return isinstance(x,list) and x[0]=='footprint' and ref(x)=='J2'
    assert [x for x in old if not is_j2(x)]==[x for x in new if not is_j2(x)]
    j,k=(next(x for x in t if is_j2(x)) for t in (old,new)); assert k[1]=='Akerasoft_SNES:SNES_CONN';assert get(k,'at')==get(j,'at');assert get(k,'layer')==['F.Cu']
    lib=load(c/'Akerasoft_SNES.pretty/SNES_CONN.kicad_mod'); oldpad,newpad,libpad=map(padmap,(j,k,lib));assert set(oldpad)==set(newpad)==set(libpad)==set(range(1,8))
    rows=[]
    for i in range(1,8):
        p,q,l=oldpad[i],newpad[i],libpad[i];assert pos(p)==pos(q)==pos(l);assert kids(p,'net')==kids(q,'net'); assert q[2:4]==l[2:4]
        for key in ('size','drill','layers'):assert get(q,key)==get(l,key)
        xy=tuple(x+y for x,y in zip(pos(k),pos(q)));net=kids(q,'net');netname=net[0][2] if net else 'NC'
        ends=[s for s in kids(new,'segment') if xy in [tuple(map(float,get(s,t))) for t in ('start','end')]]
        assert all(get(s,'net')[0]==net[0][1] for s in ends)
        assert len(ends)==(1 if i<=4 else 0)
        rows.append({'pin':i,'absolute_mm':xy,'net':netname,'track_endpoints':len(ends),'pad_size_mm':get(q,'size'),'drill_mm':float(get(q,'drill')[0])})
    for key in ('fp_line','fp_rect'):
        assert kids(k,key)==kids(lib,key)
    def bounds(f):
        rect=next(x for x in kids(f,'fp_rect') if get(x,'layer')==['F.CrtYd']);return tuple(map(float,get(rect,'start')+get(rect,'end')))
    x,y,X,Y=bounds(j);xx,yy,XX,YY=bounds(k);assert x<=xx<XX<=X and y<=yy<YY<=Y
    assert usb(a)==usb(b)
    sch=load(c/'SNEStoUSB.kicad_sch');s=next(x for x in kids(sch,'symbol') if ref(x)=='J2');assert get(s,'lib_id')==[k[1]];assert next(p[2] for p in kids(s,'property') if p[1]=='Footprint')==k[1]
    assert get(k,'path')==['/'+get(sch,'uuid')[0]+'/'+get(s,'uuid')[0]]
    assert not any('Nintendo:' in p.read_text() for p in (b,c/'SNEStoUSB.kicad_sch',c/'sym-lib-table',c/'fp-lib-table'))
    return {'status':'STATIC_ONLY','source_board_sha256':sha(a),'candidate_board_sha256':sha(b),'candidate_schematic_sha256':sha(c/'SNEStoUSB.kicad_sch'),'pad_mapping':rows,'unchanged_tracks':len(kids(new,'segment')),'unchanged_vias':len(kids(new,'via')),'old_courtyard_local_mm':[x,y,X,Y],'candidate_courtyard_local_mm':[xx,yy,XX,YY],'usb_routing_identical':True,'limitations':['J2 ground uses the bottom zone; fresh KiCad refill/DRC required.','Smaller holes and pads require physical fit, solderability and continuity verification.','No ERC, DRC, actual enclosure fit or redistribution clearance established.']}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--output',type=Path);a=p.parse_args();s=json.dumps(audit(a.root),indent=2)+'\n';print(s,end='');
    if a.output:a.output.write_text(s)
