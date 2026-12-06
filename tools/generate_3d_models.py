"""Akerasoft 2026 CC BY 4.0; provisional CAD, requires CadQuery."""
from pathlib import Path
import cadquery as cq
M=Path(__file__).resolve().parents[1]/'hardware/3dmodels'
V=cq.Vector
GRAY=cq.Color(.46,.48,.50); DARK=cq.Color(.18,.19,.20); METAL=cq.Color(.74,.75,.77)
def box(x,y,z,dx,dy,dz): return cq.Solid.makeBox(dx,dy,dz,V(x,y,z))
def cyl(x,y,z,r,h,axis): return cq.Solid.makeCylinder(r,h,V(x,y,z),V(*axis))
def dshape(x0,x1,z0,z1,y,depth):
    c=x1-(z1-z0)/2
    return cq.Workplane('XZ',origin=(0,y,0)).moveTo(x0,z0).lineTo(c,z0).threePointArc((x1,(z0+z1)/2),(c,z1)).lineTo(x0,z1).close().extrude(-depth).val()
def save(name,parts):
    a=cq.Assembly(name=name)
    for i,(s,color,label) in enumerate(parts):
        assert s.isValid() and s.Volume()>0,(name,label)
        a.add(s,name=label,color=color)
    p=M/(name+'.step');a.export(str(p),exportType='STEP',mode='default')
    s=cq.importers.importStep(str(p)).val();assert s.isValid();return s

# v0.106: widen curved end 2 mm, support 1 mm, retain pin datum.
def snes_envelope():
    return dshape(-5.75,35.25,0,12,-12.5,10.5).fuse(dshape(-7.25,36.75,0,14,-14,1.5)).clean()
def generate_snes():
    env=snes_envelope()
    pins=[0,4,8,12,18.5,22.5,26.5]; z=6.3
    housing=env.cut(dshape(-4.8,34.2,1.7,10.9,-14.1,7.6))
    # Recess the 4+3 insulating supports to make room for projecting male pins.
    # Front flange y=-14; contact tips y=-13.2; support face y=-10.7.
    housing=housing.fuse(box(-2.0,-10.7,3.3,16.0,4.2,6),dshape(16.8,31.8,3.3,9.3,-10.7,4.2))
    # v0.105: individual molded plastic rims around each solid contact.
    # OD 2.8, ID 1.8, projection 1.5 mm; overlap support by 0.05 mm.
    for x in pins:
        rim=cyl(x,-12.2,z,1.4,1.55,(0,1,0)).cut(cyl(x,-12.21,z,.9,1.51,(0,1,0)))
        housing=housing.fuse(rim)
        housing=housing.cut(cyl(x,-10.7,z,.5,2.95,(0,1,0)))
    housing=housing.clean()
    for x in [-4.5,15,32.5]:housing=housing.fuse(box(x,-2.4,.6,.6,.8,5.8))
    parts=[(housing,GRAY,'plastic_housing')]
    for i,x in enumerate(pins,1):
        pin=cyl(x,-13.2,z,.5,5.45,(0,1,0))
        hor=cyl(x,-2.6,3.2,.4,2.6,(0,1,0));vert=cyl(x,0,-3,.4,6.2,(0,0,1));bend=cq.Solid.makeSphere(.4,V(x,0,3.2))
        term=hor.fuse(vert,bend)
        parts.extend([(pin,METAL,f'mating_pin_{i}'),(term,METAL,f'solder_terminal_{i}')])
    return save('SNES_CONN',parts)

def generate():
    results={'SNES_CONN':generate_snes()}
    for name,height,color in [('R_0603',.55,DARK),('C_0603',1.0,cq.Color(.68,.54,.36))]:
        results[name]=save(name,[(box(-.5,-.4,.02,1,.8,height-.02),color,'body'),(box(-.8,-.4,0,.3,.8,height),METAL,'terminal_1'),(box(.5,-.4,0,.3,.8,height),METAL,'terminal_2')])
    parts=[(box(-2.5,-1.6,.10,5,3.2,.25),cq.Color(.75,.70,.60),'ceramic_base'),(box(-2.45,-1.55,.35,4.9,3.1,.75),METAL,'metal_lid')]
    for i,(x,y) in enumerate([(-2,-1.2),(2,-1.2),(2,1.2),(-2,1.2)],1):parts.append((box(x-.45,y-.3,0,.9,.6,.10),METAL,f'pad_{i}'))
    results['Crystal_Abracon_ABM3B_5032']=save('Crystal_Abracon_ABM3B_5032',parts)
    parts=[(box(-2.54,-3.81,0,5.08,7.62,2.54),DARK,'insulator')]
    for i,(x,y) in enumerate([(x,y) for y in [2.54,0,-2.54] for x in [-1.27,1.27]],1):parts.append((box(x-.32,y-.32,-3,.64,.64,11.5),METAL,f'pin_{i}'))
    results['ISP_2x3_2.54mm']=save('ISP_2x3_2.54mm',parts)
    return results
if __name__=='__main__':
    for name,s in generate().items():print(name,len(s.Solids()),s.isValid(),s.BoundingBox().xlen,s.BoundingBox().ylen,s.BoundingBox().zlen)
