"""Verify the front-side horizontal reflection of the v0.93 connector candidate."""
import json, argparse
from pathlib import Path
from connector_library_audit import audit, load, kids, get, pos, padmap, ref, sha

def mirror_audit(root):
    previous=audit(root)
    old=root/'design-candidates/connector-v0.93'; new=root/'design-candidates/connector-v0.94'
    rel='Akerasoft_SNES.pretty/SNES_CONN.kicad_mod'
    a,b=load(old/rel),load(new/rel)
    assert get(a,'layer')==get(b,'layer')==['F.Cu']
    def reflected(xy): return (26.5-float(xy[0]),float(xy[1]))
    def xy(n,k):return tuple(map(float,get(n,k)[:2]))
    oldpads,newpads=padmap(a),padmap(b); assert set(oldpads)==set(newpads)==set(range(1,8))
    board=load(root/'design-candidates/rollback-v0.89/SNEStoUSB.kicad_pcb'); j=next(x for x in kids(board,'footprint') if ref(x)=='J2'); anchor=pos(j); active=padmap(j)
    mapping=[]
    for i,p in oldpads.items():
        q=newpads[i]; assert pos(q)==reflected(pos(p))==pos(active[i]); assert p[1:4]==q[1:4]
        for k in ('size','drill','layers'):assert get(p,k)==get(q,k)
        mapping.append({'pin':i,'mirrored_local_mm':pos(q),'active_absolute_mm':tuple(x+y for x,y in zip(anchor,pos(q))),'active_net':next(x['active_net'] for x in previous['pad_mapping'] if x['pin']==i)})
    for k in ('fp_line','fp_rect','fp_text'):
        aa,bb=kids(a,k),kids(b,k); assert len(aa)==len(bb)
        for u,v in zip(aa,bb):
            assert get(u,'layer')==get(v,'layer')
            if k=='fp_rect': assert {reflected(xy(u,'start')),reflected(xy(u,'end'))}=={(xy(v,'end')[0],xy(v,'start')[1]),(xy(v,'start')[0],xy(v,'end')[1])}
            elif k=='fp_line':
                assert xy(v,'start')==reflected(xy(u,'start')); assert xy(v,'end')==reflected(xy(u,'end'))
            else:
                assert u[1:3]==v[1:3]; assert xy(v,'at')==reflected(xy(u,'at')); assert get(u,'effects')==get(v,'effects')
    for f in ['SNEStoUSB.kicad_sch','SNEStoUSB.kicad_pro','sym-lib-table','fp-lib-table','Akerasoft_SNES.kicad_sym','source-originals/SNES_CONN.kicad_mod','source-originals/New_Library.kicad_sym','SNES_CONN_numbering_only.kicad_mod']:
        assert sha(old/f)==sha(new/f),f
    return {'status':'STATIC_ONLY','transform':'x_new=26.5-x_old; y_new=y_old','placement_anchor_mm':anchor,'rotation_deg':0,'layer':'F.Cu','pad_mapping':sorted(mapping,key=lambda x:x['pin']),'footprint_sha256':sha(new/rel),'active_board_sha256':sha(root/'design-candidates/rollback-v0.89/SNEStoUSB.kicad_pcb'),'body_outline_y_mm':[0,4.5],'limitations':['No physical fit/continuity or actual KiCad ERC/DRC performed. The supplied outline is not a measured housing envelope.','The 1.3 mm drill and smaller round pads require physical and DRC checks before PCB integration.']}
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]); ap.add_argument('--output',type=Path); args=ap.parse_args(); s=json.dumps(mirror_audit(args.root),indent=2)+'\n'; print(s,end='');
    if args.output:args.output.write_text(s)
