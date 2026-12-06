#!/usr/bin/env python3
"""Offline pre-fabrication inventory; not DRC, impedance or assembly validation."""
import csv, hashlib, json, collections
from pathlib import Path
from usb_routing_audit import parse, get, audit
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def children(n,k):return [v for v in n if isinstance(v,list) and v[0]==k]
def prop(n,k):return next((v[2] for v in n if isinstance(v,list) and v[:2] in (['property',k],['fp_text',k.lower()])),None)
def run():
    b=ROOT/'hardware/SNEStoUSB.kicad_pcb'; board=parse(b.read_text(encoding='utf-8-sig'))
    f={prop(n,'Reference'):n for n in children(board,'footprint')}; rows=list(csv.DictReader((ROOT/'hardware/BOM_v0.98.csv').open(newline='')))
    refs={r['Reference'] for r in rows}; mechanical=set(f)-refs
    assert len(refs)==len(rows)==22 and mechanical=={'H1','H2','H3','H4'}
    assert all(f[r['Reference']][1]==r['Footprint candidate'] for r in rows)
    prior=json.loads((ROOT/'validation/v0.125/prototype-input-manifest.json').read_text())['files']
    assert all(sha(ROOT/k)==v['sha256'] and (ROOT/k).stat().st_size==v['bytes'] for k,v in prior.items())
    v109=json.loads((ROOT/'validation/v0.109/windows-evidence-verification.json').read_text()); ev=ROOT/'validation/v0.108/windows-20261205-213327'
    assert all(sha(ev/k)==v for k,v in v109['evidence_sha256'].items())
    assert sha(b)==v109['source_and_filled_hash_matches']['source_board_sha256']
    for n in ('drc(20261205-213328).rpt','filled-drc(7).rpt'):
        t=(ev/n).read_text(); assert all(s in t for s in ('Found 0 DRC violations','Found 0 unconnected pads','Found 0 Footprint errors','- None'))
    assert 'ERC messages: 0  Errors 0  Warnings 0' in (ev/'erc(20261205-213327).rpt').read_text()
    edge=[n for n in children(board,'gr_rect') if get(n,'layer')==['Edge.Cuts']]; assert len(edge)==1
    outline=[abs(float(x)-float(y)) for x,y in zip(get(edge[0],'start'),get(edge[0],'end'))]
    def pads(ref):return [{'pad':p[1],'type':p[2],'at':get(p,'at'),'size':get(p,'size'),'drill':get(p,'drill')} for p in children(f[ref],'pad')]
    j2=sorted(pads('J2'),key=lambda p:int(p['pad'])); assert all(p['drill']==['1.3'] and p['size']==['2.3','2.3'] for p in j2)
    assert all(prop(f[k],'Value')=='18pF_TBD' for k in ('C6','C7'))
    usb=audit(b)
    fab=[str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file() and p.suffix.lower() in ('.gbr','.ger','.drl','.pos','.gbrjob')]
    return {'scope':'Offline inventory only; no manufacturing release','board_sha256':sha(b),'prototype_manifest_files_verified':len(prior),'historical_evidence_files_verified':len(v109['evidence_sha256']),'archived_erc_drc_zero':True,'outline_mm':outline,'thickness_mm':float(get(get(board,'general'),'thickness')[0]),'copper_layers':[v[1] for v in get(board,'layers') if v[1].endswith('.Cu')],'explicit_stackup':get(get(board,'setup'),'stackup') is not None,'bom_footprint_matches':len(rows),'mechanical_only_refs':sorted(mechanical),'value_aliases':[{'ref':r['Reference'],'pcb_value':prop(f[r['Reference']],'Value'),'bom_value':r['Value']} for r in rows if prop(f[r['Reference']],'Value')!=r['Value']],'J1_pads':pads('J1'),'J2_pads':j2,'J2_pitch_mm':[float(j2[i+1]['at'][0])-float(j2[i]['at'][0]) for i in range(6)],'usb_route':usb,'manufacturing_files_found':fab,'fabrication_approved':False}
if __name__=='__main__':print(json.dumps(run(),indent=2))
