#!/usr/bin/env python3
"""Review-only KiCad CAM export. Never modifies the active hardware directory."""
import argparse, hashlib, json, pathlib, shutil, subprocess, sys
P=pathlib.Path
ROOT=P(__file__).resolve().parents[1]
LAYERS='F.Cu,B.Cu,F.Mask,B.Mask,F.SilkS,B.SilkS,Edge.Cuts,F.Paste,B.Paste'

def hashes(p):
    return {f.relative_to(p).as_posix():hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(p.rglob('*')) if f.is_file()}

def commands(cli, board, out):
    sch=board.with_suffix('.kicad_sch')
    return [[cli,'version'],[cli,'sch','erc','--severity-all','--exit-code-violations','-o',str(out/'erc.rpt'),str(sch)],
      [cli,'pcb','drc','--schematic-parity','--severity-all','--exit-code-violations','-o',str(out/'drc.rpt'),str(board)],
      [cli,'pcb','export','gerbers','--layers',LAYERS,'--no-x2','--subtract-soldermask','-o',str(out/'gerbers'),str(board)],
      [cli,'pcb','export','drill','--format','excellon','--drill-origin','absolute','--excellon-units','mm','--excellon-zeros-format','decimal','--excellon-oval-format','route','--excellon-separate-th','--generate-map','--map-format','svg','-o',str(out/'drill'),str(board)],
      [cli,'pcb','export','pos','--format','csv','--units','mm','--side','both','--smd-only','--exclude-fp-th','--exclude-dnp','-o',str(out/'placement-review.csv'),str(board)],
      [cli,'pcb','export','ipcd356','-o',str(out/'netlist-review.d356'),str(board)]]

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('action',choices=['stage','plan','export']); p.add_argument('--cli',default='kicad-cli'); p.add_argument('--filled',action='store_true',help='Confirm manual refill and save of staged board only'); a=p.parse_args()
    work=ROOT/'cam-work-v0.127'; source=ROOT/'hardware'; staged=work/'hardware'; board=staged/'SNEStoUSB.kicad_pcb'; out=work/'REVIEW_ONLY'; manifest=work/'baseline.json'
    if a.action=='stage':
        if work.exists(): raise SystemExit('Workspace exists; preserve or rename it before staging again.')
        work.mkdir(); shutil.copytree(source,staged); baseline=hashes(source)
        if hashes(staged)!=baseline: raise SystemExit('Copy integrity failure')
        manifest.write_text(json.dumps(baseline,indent=2)+'\n'); print('Open',staged/'SNEStoUSB.kicad_pro','; refill zones (B), save staged board only, close KiCad.'); return
    cmds=commands(a.cli,board,out)
    if a.action=='plan': print(json.dumps(cmds,indent=2)); return
    if not a.filled or not manifest.is_file(): raise SystemExit('Stage first; refill/save staged PCB in KiCad, then use export --filled.')
    baseline=json.loads(manifest.read_text()); before=hashes(source); staged_before=hashes(staged)
    if before!=baseline: raise SystemExit('Active hardware changed since staging; restage and review.')
    for key,digest in baseline.items():
        if key!='SNEStoUSB.kicad_pcb' and staged_before.get(key)!=digest: raise SystemExit('Staged input changed: '+key)
    if out.exists(): raise SystemExit('Output already exists; preserve or rename REVIEW_ONLY before retry.')
    out.mkdir(); (out/'gerbers').mkdir(); (out/'drill').mkdir()
    (out/'STATUS.txt').write_text('INCOMPLETE / REVIEW ONLY / NOT FOR FABRICATION\n')
    with (out/'commands.log').open('w',encoding='utf-8') as log:
        for cmd in cmds:
            log.write(json.dumps(cmd)+'\n'); log.flush()
            r=subprocess.run(cmd,cwd=staged,capture_output=True,text=True,errors='replace')
            log.write(r.stdout+'\n'+r.stderr+f'\nExit: {r.returncode}\n'); log.flush()
            if r.returncode: raise SystemExit(f'Command failed ({r.returncode}); no release. See {out}/commands.log')
            if hashes(source)!=before or hashes(staged)!=staged_before: raise SystemExit('Input files changed during run; stop and review.')
    required=[out/'erc.rpt',out/'drc.rpt',out/'placement-review.csv',out/'netlist-review.d356']
    if any(not f.is_file() or f.stat().st_size==0 for f in required): raise SystemExit('Missing/empty required outputs')
    gerbers=list((out/'gerbers').glob('*.g*')); drills=list((out/'drill').glob('*.drl'))
    # Preliminary inventory only: inspect actual layer assignment and drill plating in Gerber Viewer.
    if len([f for f in gerbers if f.suffix.lower()!='.gbrjob' and f.stat().st_size])<9 or len([f for f in drills if f.stat().st_size])<2: raise SystemExit('Incomplete Gerber/drill inventory; review output')
    shutil.copy2(board,out/'exported-board.kicad_pcb'); (out/'input-hashes.json').write_text(json.dumps({'active':before,'staged':staged_before},indent=2)+'\n')
    (out/'STATUS.txt').write_text('EXPORT COMMANDS COMPLETED / REVIEW ONLY / NOT FOR FABRICATION\nVisual CAM inspection, source-change review, vendor and BOM approval pending.\n')
    (out/'output-hashes.json').write_text(json.dumps(hashes(out),indent=2)+'\n'); print(out)

if __name__=='__main__': main()
