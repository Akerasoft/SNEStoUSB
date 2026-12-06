#!/usr/bin/env python3
"""Static proposal library/project consistency audit; not KiCad ERC."""
import argparse, json, re, hashlib
from pathlib import Path

def parse(text):
    stack=[]; result=None
    for tok in re.findall(r'"(?:\\.|[^"\\])*"|[^\s()]+|[()]',text):
        if tok=='(': stack.append([])
        elif tok==')':
            node=stack.pop()
            if stack: stack[-1].append(node)
            else: result=node
        else: stack[-1].append(tok[1:-1] if tok.startswith('"') else tok)
    if stack or result is None: raise ValueError('Invalid S-expression')
    return result

def children(node,key): return [x for x in node if isinstance(x,list) and x and x[0]==key]
def get(node,key): return children(node,key)[0][1:]
def tables(path):
    return {get(x,'name')[0]: Path(get(x,'uri')[0].replace('${KIPRJMOD}',str(path.parent))).resolve() for x in children(parse(path.read_text(encoding='utf-8-sig')),'lib')}
def audit(candidate,active):
    candidate=Path(candidate).resolve(); active=Path(active).resolve()
    sch=candidate/'SNEStoUSB_AVCC_PROPOSAL.kicad_sch'; pro=sch.with_suffix('.kicad_pro')
    a=json.loads(active.read_text()); b=json.loads(pro.read_text()); assert b['meta']['filename']==pro.name
    assert a['erc']==b['erc']; assert not b['erc']['erc_exclusions']; assert 'ignore' not in b['erc']['rule_severities'].values()
    sym=tables(candidate/'sym-lib-table'); fp=tables(candidate/'fp-lib-table')
    assert all(p.exists() for p in list(sym.values())+list(fp.values()))
    schem=parse(sch.read_text(encoding='utf-8-sig')); libdefs={k:{v[1] for v in children(parse(p.read_text(encoding='utf-8-sig')),'symbol')} for k,p in sym.items()}
    refs=[]; local=0; global_footprints=[]
    for x in children(schem,'symbol'):
        props={p[1]:p[2] for p in children(x,'property')}; lib,name=get(x,'lib_id')[0].split(':',1)
        assert name in libdefs[lib], (lib,name)
        refs.append(props['Reference']); footprint=props.get('Footprint','')
        if footprint:
            fl,fn=footprint.split(':',1)
            if fl in fp:
                assert (fp[fl]/(fn+'.kicad_mod')).is_file(),footprint
                local+=1
            else:global_footprints.append(footprint)
    assert len(refs)==len(set(refs))==22 and 'FB1' in refs
    return {'status':'STATIC_PASS','schematic_sha256':hashlib.sha256(sch.read_bytes()).hexdigest(),'project_sha256':hashlib.sha256(pro.read_bytes()).hexdigest(),'strict_erc_policy_matches_active':True,'erc_rules':len(b['erc']['rule_severities']),'erc_exclusions':0,'symbol_library_registrations':sorted(sym),'footprint_library_registrations':sorted(fp),'symbol_instances_resolved':len(refs),'local_footprint_instances_resolved':local,'global_footprint_instances_require_KiCad_installation':global_footprints,'limitations':['No KiCad ERC execution, symbol-equivalence check, or PCB routing validation.','Assertions require normal Python execution (not -O).']}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('candidate',type=Path);p.add_argument('--active',type=Path,default=Path('hardware/SNEStoUSB.kicad_pro'));a=p.parse_args();print(json.dumps(audit(a.candidate,a.active),indent=2))
