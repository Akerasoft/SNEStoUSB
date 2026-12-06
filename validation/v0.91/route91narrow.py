exec(open('/tmp/route90.py').read().split('cs=[]')[0])
# Fill full rectangular courtyard bounding boxes for each reference, including MCU interior.
from collections import defaultdict
ys=defaultdict(list)
for ref,g in yards: ys[ref].append(g)
yards=[(k,box(*unary_union(v).bounds)) for k,v in ys.items()]
# bottom obstacles: all plated pads, all vias, B.Cu tracks, and USB top projections (guard against coverage regression)
bo=[]; allvias=[]
for f in children(r,'footprint'):
 ref=next(x[2] for x in f if isinstance(x,list) and x[:2] in (['property','Reference'],['fp_text','reference']))
 for pad in children(f,'pad'):
  if pad[2] in ('thru_hole','np_thru_hole'):
   k=ref+'.'+pad[1]
   if k in pads:bo.append((pads[k][1],pads[k][2],k))
for t in children(r,'via'):
 g=Point(*pt(get(t,'at'))).buffer(float(get(t,'size')[0])/2);bo.append((net(t),g,str(get(t,'at'))));allvias.append(Point(*pt(get(t,'at'))))
for t in children(r,'segment'):
 n=net(t);g=LineString([pt(get(t,'start')),pt(get(t,'end'))]);w=float(get(t,'width')[0]);l=get(t,'layer')[0]
 if l=='B.Cu':bo.append((n,g.buffer(w/2),get(t,'uuid')[0]))
 elif n in ('USB_DP','USB_DM','MCU_DP','MCU_DM'):bo.append(('PROJECTION',g.buffer(.31),n))
exec('def findpath'+open('/tmp/route84.py').read().split('def findpath')[1].split('# route signals')[0].replace('box(108,108,124,121)','box(119,110,139,127)').replace('.125+.225','.125+.215'))
# via positions in chip body, AVCC pad to via, exact short straight path preferred
av=pads['U1.32'][0]; viachoices=[]
for x in [120+i*.25 for i in range(24)]:
 for y in [113+i*.25 for i in range(28)]:
  p=(x,y);g=Point(*p).buffer(.3);a=min([av,pads["C4.1"][0]],key=lambda a:math.dist(a,p));l=LineString([a,p]).buffer(.125)
  if any(g.distance(o)<.22 or l.distance(o)<.22 for n,o,k in obs if n!='AVCC'):continue
  if any(g.distance(o)<.22 for n,o,k in bo if n!='AVCC'):continue
  if any(g.distance(pads[k][2])<.15 for k in ("U1.32","C4.1")):continue
  viachoices.append((math.dist(a,p),p,g,l,a))
print('AVCC via candidates',len(viachoices),flush=True)
# top bead near right side, direct output to nearby via, direct or routed input to R5
sources=[pads[k][0] for k in ('C2.1','C5.1','D1.5','U1.4','U1.31','C3.1','R5.2') if pads[k][1]=='5V']+[p1];print('5V sources',sources,flush=True)
cs=[]
for i in range(118*2,134*2):
 for j in range(104*2,116*2):
  x,y=i/2,j/2
  for a in (0,90,180,270):
   def tr(g):return translate(rotate(g,-a,origin=(0,0)),x,y)
   yard=tr(box(-1.5,-.75,1.5,.75)); ga=tr(box(-1.25,-.475,-.35,.475));gb=tr(box(.35,-.475,1.25,.475));pa=tr(Point(-.8,0)).coords[0];pb=tr(Point(.8,0)).coords[0]
   if any(yard.distance(z)<.15 for k,z in yards):continue
   if any(ga.distance(z)<.22 or gb.distance(z)<.22 for n,z,k in obs):continue
   if any(ga.distance(z)<.18 or gb.distance(z)<.18 for k,z in silks):continue
   # output via extends outward from pad by 1mm
   v=(round(pb[0]+(pb[0]-pa[0])/1.6*1.3,5),round(pb[1]+(pb[1]-pa[1])/1.6*1.3,5));vg=Point(*v).buffer(.3);vl=LineString([pb,v]).buffer(.125)
   if vg.distance(yard)<.1:continue
   if any(vg.distance(z)<.22 or vl.distance(z)<.22 for n,z,k in obs):continue
   if any(vg.distance(z)<.22 for n,z,k in bo):continue
   cs.append((min(math.dist(pa,p) for p in sources)+math.dist(v,av),x,y,a,pa,pb,ga,gb,v,vg,vl))
print('bead candidates',len(cs),flush=True)
cs=sorted(cs,key=lambda c:c[0])[:30]
print('direct screen limited to',len(cs),flush=True)
found=[]
for _,x,y,a,pa,pb,ga,gb,v,vg,vl in cs:
 for _,u,ug,ul,ap in viachoices:
  b=LineString([u,v]).buffer(.125)
  if any(b.distance(g)<.215 for n,g,k in bo):continue
  o=obs+[('5V',ga,'FB1.1'),('AVCC',gb,'FB1.2'),('AVCC',vg,'outvia'),('AVCC',vl,'outtrace'),('AVCC',ug,'invia'),('AVCC',ul,'intrace')]
  for src in sources:
   line=LineString([src,pa]).buffer(.125)
   if any(line.distance(g)<.215 for n,g,k in o if n!='5V'):continue
   d=math.dist(src,pa)+math.dist(pb,v)+math.dist(u,v)+math.dist(ap,u)
   found.append((d,dict(feed=[p1,p2],fb=[x,y,a],input=[src,pa],output=[pb,v],avcc=[ap,u],bottom=[u,v],vias=[u,v])))
print('direct candidates',len(found),flush=True)
Path('/tmp/91validroutes.json').write_text(json.dumps(sorted(found,key=lambda a:a[0])[:50]))
if found:
 d,data=min(found,key=lambda a:a[0]);print('FOUND',d,data,flush=True);Path('/tmp/91route.json').write_text(json.dumps(data))
