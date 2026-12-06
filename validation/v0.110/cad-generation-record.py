from pathlib import Path
import cadquery as cq, json, zipfile, hashlib, shutil
import trimesh
D=Path('/mnt/data'); root=Path('/tmp/v110/SNEStoUSB'); g=root/'enclosure/generated-v0.110';v=root/'validation/v0.110';g.mkdir(parents=True,exist_ok=True);v.mkdir(parents=True,exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
with zipfile.ZipFile(D/'SNEStoUSB_Enclosure(1).FCStd') as z:
 for n in z.namelist():
  if n.endswith('.brp'):z.extract(n,v/'source-brep')
base,lid,pcb,envelope=[cq.Shape.importBrep(str(v/'source-brep'/f'{n}.Shape.brp')) for n in ['Base','Lid','PCB_reference','SNES_connector_envelope']]
assert all(s.isValid() for s in [base,lid,pcb,envelope]);assert len(pcb.Solids())==109
box=lambda x,y,z,a,b,c:cq.Solid.makeBox(a,b,c,cq.Vector(x,y,z))
def profile(x0,x1,z0,z1,y,depth):
 r=(z1-z0)/2; V=lambda x,z:cq.Vector(x,y,z)
 a,b,c,d,e=V(x0,z0),V(x1-r,z0),V(x1,z0+r),V(x1-r,z1),V(x0,z1)
 wire=cq.Wire.assembleEdges([cq.Edge.makeLine(a,b),cq.Edge.makeThreePointArc(b,c,d),cq.Edge.makeLine(d,e),cq.Edge.makeLine(e,a)])
 return cq.Solid.extrudeLinear(wire,[],cq.Vector(0,depth,0))
old_open=box(10,58,6.6,48,2,16.4)
new_cut=profile(11.5,56.5,7.1,22.1,57.9,2.2)
newbase=base.fuse(old_open).cut(new_cut).clean()
assert newbase.isValid() and len(newbase.Solids())==1
loss=base.cut(newbase).Volume();add=newbase.cut(base).Volume();assert loss<1e-6 and add>0
flange=profile(12,56,7.6,21.6,57.9,7.1)
big=profile(11,57,6.6,22.6,57.9,7.1)
inter=lambda a,b:sum(a.intersect(s).Volume() for s in b.Solids())
checks={'PCB_vs_base_mm3':inter(newbase,pcb),'PCB_vs_lid_mm3':inter(lid,pcb),'envelope_vs_base_mm3':inter(newbase,envelope),'envelope_vs_lid_mm3':inter(lid,envelope),'base_vs_lid_mm3':inter(newbase,lid),'nominal_D_gauge_vs_base_mm3':inter(newbase,flange),'nominal_D_gauge_vs_lid_mm3':inter(lid,flange)}
print('checks',checks,flush=True);assert all(x<1e-6 for x in checks.values())
positive=inter(newbase,big);assert positive>0
usb=box(-5,17.5,8,7.1,10,5);assert inter(newbase,usb)<1e-6
for s,n in [(newbase,'Base'),(lid,'Lid'),(pcb,'PCB_reference')]:
 cq.exporters.export(s,str(g/(n+'.step')))
 if n in ['Base','Lid']:
  ss=s if n=='Base' else s.translate((0,0,-23))
  ss.exportStl(str(g/(n+'.stl')),tolerance=0.025,angularTolerance=0.1)
assembly=cq.Compound.makeCompound([newbase,lid,pcb]);cq.exporters.export(assembly,str(g/'SNEStoUSB_Enclosure_reference.step'))
counts={}
for p in g.glob('*.step'):
 s=cq.importers.importStep(str(p)).val();assert s.isValid();counts[p.name]=len(s.Solids())
assert counts=={'Base.step':1,'Lid.step':1,'PCB_reference.step':109,'SNEStoUSB_Enclosure_reference.step':111}
mesh={}
for p in g.glob('*.stl'):
 m=trimesh.load_mesh(p);mesh[p.name]={'watertight':bool(m.is_watertight),'volume_mm3':float(m.volume),'bounds_mm':m.bounds.tolist()};assert m.is_watertight and m.volume>0
report={'source_FreeCAD_sha256':sha(D/'SNEStoUSB_Enclosure(1).FCStd'),'source_screenshot_sha256':sha(D/'SNEStoUSB_enclosure1.bmp'),'source_solids':{'base':1,'lid':1,'pcb':109,'envelope':1},'opening':{'width_mm':45,'height_mm':15,'round_end_radius_mm':7.5,'clearance_mm':0.5,'x_bounds_mm':[11.5,56.5],'z_bounds_mm':[7.1,22.1],'top_rail_mm':0.9,'wall_mm':2},'base_added_mm3':add,'base_removed_mm3':loss,'interference_checks':checks,'oversize_D_gauge_collision_mm3':positive,'usb_nominal_gauge_collision_mm3':inter(newbase,usb),'step_solid_counts':counts,'meshes':mesh,'generated_sha256':{p.name:sha(p) for p in g.iterdir()},'limitations':['Nominal photo-derived connector model; 0.5 mm clearance is a design choice, not verified physical fit.','Top rail is 0.9 mm; check print strength and insertion force.','CAD from uploaded FreeCAD solids; macro not executed locally; no native FCStd generated.','STEP export does not preserve all original colors.']}
(v/'rounded-opening-audit.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2),flush=True)
