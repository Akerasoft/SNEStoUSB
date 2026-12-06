"""Akerasoft 2026 CC BY 4.0; optional CadQuery audit of v0.105 provisional rims."""
from pathlib import Path
import json, hashlib
import cadquery as cq
from generate_3d_models import cyl, V
ROOT=Path(__file__).resolve().parents[1]
def run(root=ROOT):
    m=root/'hardware/3dmodels'; p=m/'SNES_CONN.step'
    model=cq.importers.importStep(str(p)).val(); old=cq.importers.importStep(str(m/'SNES_CONN_v0.104.step')).val()
    solids=model.Solids(); assert model.isValid() and len(solids)==15 and all(a.isValid() for a in solids)
    plastic=max(solids,key=lambda a:a.Volume()); oldplastic=max(old.Solids(),key=lambda a:a.Volume()); checks=[]
    for i,x in enumerate([0,4,8,12,18.5,22.5,26.5],1):
        bore=cyl(x,-12.2,6.3,.9,1.5,(0,1,0)); rim=cyl(x,-12.2,6.3,1.4,1.5,(0,1,0)).cut(bore)
        exposed=cyl(x,-13.2,6.3,.5,2.5,(0,1,0)); core=cyl(x,-13.15,6.3,.2,2.4,(0,1,0)); tail=cyl(x,0,-2.9,.35,2.8,(0,0,1))
        assert abs(plastic.intersect(rim).Volume()-rim.Volume())<1e-6,(i,'rim')
        assert oldplastic.intersect(rim).Volume()<1e-6,(i,'previous rim')
        assert plastic.intersect(bore).Volume()<1e-6,(i,'bore')
        assert plastic.intersect(exposed).Volume()<1e-6,(i,'pin clearance')
        assert abs(model.intersect(core).Volume()-core.Volume())<1e-6,(i,'solid pin')
        assert abs(model.intersect(tail).Volume()-tail.Volume())<1e-6,(i,'terminal')
        checks.append({'pin':i,'x_mm':x,'rim_volume_mm3':rim.Volume(),'rim_complete':True,'bore_clear_of_plastic':True,'solid_pin_preserved':True,'terminal_aligned':True})
    for a in old.Solids():
        if a.isSame(oldplastic):continue
        matches=[b for b in solids if not b.isSame(plastic) and abs(a.Volume()-b.Volume())<1e-6 and abs(a.intersect(b).Volume()-a.Volume())<1e-6]
        assert len(matches)==1,'metal geometry mismatch'
    bounds=lambda s:[getattr(s.BoundingBox(),k) for k in ('xmin','xmax','ymin','ymax','zmin','zmax')]
    assert all(abs(a-b)<1e-6 for a,b in zip(bounds(model),bounds(old)))
    g=root/'enclosure/generated-v0.103'; base=cq.importers.importStep(str(g/'Base.step')).val(); lid=cq.importers.importStep(str(g/'Lid.step')).val().translate(V(0,0,23)); detail=model.mirror('XZ').translate(V(19.25,41.5,7.6)); inter={'base':base.intersect(detail).Volume(),'lid':lid.intersect(detail).Volume()};assert all(abs(x)<1e-6 for x in inter.values())
    return {'status':'PROVISIONAL_CAD_CHECKS_PASS','rim_material':'molded plastic','rim_od_mm':2.8,'rim_id_mm':1.8,'rim_projection_mm':1.5,'rim_wall_mm':.5,'pin_diameter_mm':1.0,'pin_projection_beyond_rim_mm':1.0,'pin_tip_recess_mm':.8,'contacts':checks,'unchanged_metal_solids':14,'valid_step_solids':len(solids),'bounds_mm':bounds(model),'connector_enclosure_intersections_mm3':inter,'step_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'limitations':['Rim dimensions provisional, no physical measurement.','No physical plug engagement or fresh KiCad rendering verified.','Enclosure check limited to connector, base and lid.']}
if __name__=='__main__':print(json.dumps(run(),indent=2))
