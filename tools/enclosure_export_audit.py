"""Verify and position the specific v0.108 KiCad STEP export (CadQuery 2.8).
This is a nominal geometric screen, not a mechanical qualification.
"""
import argparse, hashlib, json, shutil
from pathlib import Path
import cadquery as cq
V=cq.Vector
EXPECTED='debe65f4bcbca02ee9cd2e2a3d4a674129b8358a18415f7438baa45b235fbc54'
TOL=1e-6

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def bounds(s):
    b=s.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def overlap(a,b):
    x,y=a.BoundingBox(),b.BoundingBox()
    if any(getattr(x,t+'max')<getattr(y,t+'min')-1e-7 or getattr(y,t+'max')<getattr(x,t+'min')-1e-7 for t in 'xyz'): return 0.
    return a.intersect(b).Volume()
def hits(a,parts): return {str(i):q for i,k in enumerate(parts) if (q:=overlap(a,k))>TOL}
def box(x,y,z,w,d,h):return cq.Solid.makeBox(w,d,h,V(x,y,z))
def run(source,previous,out,report):
    if sha(source)!=EXPECTED: raise ValueError('Unexpected STEP export; reidentify component indices and coordinate transform before reuse')
    out.mkdir(parents=True,exist_ok=True)
    base=cq.importers.importStep(str(previous/'Base.step')).val(); lid=cq.importers.importStep(str(previous/'Lid.step')).val().translate(V(0,0,23))
    raw=cq.importers.importStep(str(source)).val(); solids=[k.mirror('XZ').translate(V(-97.5,-97.5,6.005)) for k in raw.Solids()]
    assert len(solids)==109 and all(k.isValid() for k in solids)
    j1=cq.Compound.makeCompound(solids[41:75]);j2=cq.Compound.makeCompound(solids[81:96]);j3=cq.Compound.makeCompound(solids[31:38]); pcb=solids[108]
    b=pcb.BoundingBox();assert abs(b.xlen-60)<TOL and abs(b.ylen-55)<TOL
    assert abs(j2.BoundingBox().ymax-60)<TOL
    checks={'base':hits(base,solids),'lid':hits(lid,solids),'J2_vs_board':hits(pcb,solids[81:96]),'J2_other_components':{str(i):q for i,k in enumerate(solids[:-1]) if not 81<=i<96 and (q:=sum(overlap(k,x) for x in solids[81:96]))>TOL}}
    for n,x,y in [('H1',6.5,6.5),('H2',58.5,6.5),('H3',6.5,53.5),('H4',58.5,47.5)]:
        checks[n+'_head']=hits(cq.Solid.makeCylinder(3.2,4,V(x,y,7.6)),solids[:-1]);checks[n+'_driver']=hits(cq.Solid.makeCylinder(3.2,15.4,V(x,y,7.6)),solids[:-1])
    bores={str(i+1):overlap(cq.Solid.makeCylinder(.6,b.zlen,V(19.25+x,46,b.zmin)),pcb) for i,x in enumerate([0,4,8,12,18.5,22.5,26.5])}
    assert not any(checks.values()) and max(bores.values())<TOL
    # Aperture-only sweeps: arbitrary rectangular gauge, NOT a plug model.
    # Sweep the wall and 5 mm beyond it; test enclosure only, not mating contacts.
    gauges={
        'SNES_44x14':box(12,57.9,7.6,44,7.1,14),
        'USB_10x5':box(-5,17.5,8,7.1,10,5),
        'SNES_oversize_control_49x17':box(9.5,57.9,6.3,49,7.1,17),
        'USB_oversize_control_13x8':box(-5,16,6.5,7.1,13,8)}
    sweep={n:{'base_mm3':overlap(base,g),'lid_mm3':overlap(lid,g),'bounds_mm':bounds(g)} for n,g in gauges.items()}
    assert all(sweep[n]['base_mm3']<TOL and sweep[n]['lid_mm3']<TOL for n in ['SNES_44x14','USB_10x5'])
    assert all(sweep[n]['base_mm3']+sweep[n]['lid_mm3']>TOL for n in ['SNES_oversize_control_49x17','USB_oversize_control_13x8'])
    for n in ['Base.step','Base.stl','Lid.step','Lid.stl']:shutil.copyfile(previous/n,out/n)
    compound=cq.Compound.makeCompound(solids);cq.exporters.export(compound,str(out/'PCB_reference.step'))
    cq.exporters.export(j2,str(out/'SNES_connector_reference.step'))
    asm=cq.Assembly(name='SNEStoUSB_v0109_verified_export_reference');asm.add(base,name='Base',color=cq.Color(.7,.7,.7));asm.add(lid,name='Lid',color=cq.Color(.8,.8,.8));asm.add(pcb,name='PCB_substrate',color=cq.Color(.15,.5,.25));asm.add(j2,name='J2_detailed',color=cq.Color(.45,.47,.49));asm.add(cq.Compound.makeCompound(solids[:81]+solids[96:108]),name='Other_KiCad_export_components',color=cq.Color(.55,.56,.56));asm.export(str(out/'SNEStoUSB_Enclosure_reference.step'),exportType='STEP')
    counts={}
    for name,expected in [('PCB_reference.step',109),('SNES_connector_reference.step',15),('SNEStoUSB_Enclosure_reference.step',111)]:
        s=cq.importers.importStep(str(out/name)).val();counts[name]=len(s.Solids());assert counts[name]==expected and all(k.isValid() for k in s.Solids())
    r={'status':'NOMINAL_SCREEN_PASS','source_STEP_sha256':sha(source),'source_STEP_solids':109,'coordinate_transform':'mirror XZ, translate (-97.5,-97.5,6.005) mm; same verified enclosure frame; no J2 or bore edits','threshold_mm3':TOL,'bounds_mm':{n:bounds(s) for n,s in [('J1',j1),('J2',j2),('J3',j3),('PCB',pcb)]},'SNES_face_setback_mm':60-j2.BoundingBox().ymax,'USB_shell_protrusion_mm':-j1.BoundingBox().xmin,'J2_overhang_mm':j2.BoundingBox().ymax-b.ymax,'J2_lid_clearance_mm':23-j2.BoundingBox().zmax,'J2_terminal_floor_clearance_mm':j2.BoundingBox().zmin-2,'checks_mm3':checks,'SNES_bore_probe_mm3':bores,'aperture_only_gauges':sweep,'reimported_solid_counts':counts,'generated_sha256':{p.name:sha(p) for p in out.iterdir() if p.is_file()},'limitations':['Exact source STEP verified, but physical connector and passive model dimensions remain estimates.','Export substrate 1.51 mm vs nominal 1.6 mm; frame uses prior mounting-plane alignment.','Bounding gauge checks do not establish mating engagement, contact fit, overmold dimensions, insertion force or tolerances.','Screw and driver diameter assumed 6.4 mm; actual hardware not measured.','Transformed STEP reference groups colors by assembly rather than preserving original materials; original export archived.']}
    report.write_text(json.dumps(r,indent=2)+'\n');return r
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('previous',type=Path);p.add_argument('output',type=Path);p.add_argument('report',type=Path);a=p.parse_args();print(json.dumps(run(a.source,a.previous,a.output,a.report),indent=2))
