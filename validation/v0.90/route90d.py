exec(open('/tmp/route88.py').read().split('removeids=')[0].replace('/tmp/v88/','/tmp/v89/'))
removeids={'aacab191-1cd9-4436-ada7-a219bf98aad5','e2c51d12-5147-428a-b127-4e97bf818e3d'}
obs=[('AVCC' if k in ('U1.32','C4.1') else n,g,k) for n,g,k in obs]
for t in children(r,'segment'):
 if get(t,'layer')==['F.Cu'] and get(t,'uuid',[''])[0] not in removeids:
  n=net(t);uid=get(t,'uuid')[0];obs.append(('AVCC' if uid=='08217df1-dffe-4956-b468-4d4685a1ada8' else n,LineString([pt(get(t,'start')),pt(get(t,'end'))]).buffer(float(get(t,'width')[0])/2),uid))
for t in children(r,'via'):obs.append((net(t),Point(*pt(get(t,'at'))).buffer(float(get(t,'size')[0])/2),str(get(t,'at'))))
exec('def findpath'+open('/tmp/route84.py').read().split('def findpath')[1].split('# route signals')[0].replace('box(108,108,124,121)','box(109,103,135,126)').replace('.125+.225','.125+.210'))
p1=(123.5871,118.1504);p2=pads['U1.31'][0];g=LineString([p1,p2]);print('feed',min((g.distance(o)-.125,k) for n,o,k in obs if n!='5V'),flush=True);obs.append(('5V',g.buffer(.125),'feed'))
print('C4',pads['C4.1'][0], 'C2',pads['C2.1'][0],flush=True)
cs=[]; c4=pads['C4.1'][0]; sources=[pads[k][0] for k in ("C2.1","C5.1","D1.5","U1.4","U1.31","C3.1")]+[p1]
for i in range(110*2,132*2):
 for j in range(104*2,123*2):
  x,y=i/2,j/2
  for a in (0,90,180,270):
   def tr(g):return translate(rotate(g,-a,origin=(0,0)),x,y)
   yard=tr(box(-1.5,-.75,1.5,.75)); ga=tr(box(-1.25,-.475,-.35,.475));gb=tr(box(.35,-.475,1.25,.475));pa=tr(Point(-.8,0)).coords[0];pb=tr(Point(.8,0)).coords[0]
   if any(yard.distance(z)<.15 for k,z in yards):continue
   if any((n!='5V' and ga.distance(z)<.22) or (n!='AVCC' and gb.distance(z)<.22) for n,z,k in obs):continue
   if any(ga.distance(z)<.18 or gb.distance(z)<.18 for k,z in silks):continue
   cs.append((min(math.dist(pa,src) for src in sources)+math.dist(pb,c4),x,y,a,pa,pb,ga,gb))
print('candidates',len(cs),flush=True)
for d,x,y,a,pa,pb,ga,gb in sorted(cs,key=lambda v:v[0])[:80]:
 o=obs+[('5V',ga,'FB1.1'),('AVCC',gb,'FB1.2')]
 pp=findpath('AVCC',c4,pb,o)
 if not pp:continue
 qq=None
 for src in sorted(sources,key=lambda src:math.dist(src,pa))[:3]:
  qq=findpath('5V',src,pa,o+[('AVCC',LineString(pp).buffer(.125),'newavcc')])
  if qq:break
 if qq:
  print('FOUND',x,y,a,qq,pp,flush=True);Path('/tmp/90route.json').write_text(json.dumps(dict(feed=[p1,p2],fb=[x,y,a],input=qq,output=pp)));break
