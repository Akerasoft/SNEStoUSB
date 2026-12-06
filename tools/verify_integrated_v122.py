"""Repeat v0.122 offline binary, clock and fixed-stack review. Python 3 + GNU readelf."""
from pathlib import Path
import subprocess, sys, json, re
from verify_binary_v120 import elf_image, require

def audit(root):
    p=root/'validation/v0.122'; old=root/'validation/v0.120'
    r=json.loads(subprocess.check_output([sys.executable,str(root/'tools/stack_v122.py'),str(p)],text=True))
    a=elf_image((p/'snestousb.elf').read_bytes())[0]; b=elf_image((old/'snestousb.elf').read_bytes())[0]
    require(a.keys()==b.keys(),'flash geometry changed')
    changes=[(i,b[i],a[i]) for i in sorted(a) if a[i]!=b[i]]
    require(changes==[(0x132,0x90,0x91),(0x1cd,0xe4,0xe2),(0x1fb,0xe2,0xe1),(0x203,0xe2,0xe1)],'unexpected parent byte differences')
    lss=(p/'snestousb.lss').read_text(errors='replace')
    ins={int(m[1],16):re.sub(r'\s+',' ',m[2].split(';')[0].strip()) for m in re.finditer(r'^\s*([0-9a-f]+):\s+(?:[0-9a-f]{2}\s+)+([^\n]+)',lss,re.M)}
    groups={
    'prescaler':[(0x130,'ldi r24, 0x80'),(0x132,'ldi r25, 0x01'),(0x134,'in r0, 0x3f'),(0x136,'cli'),(0x138,'sts 0x0061, r24'),(0x13c,'sts 0x0061, r25'),(0x140,'out 0x3f, r0')],
    'before_init':[(0x142,'rcall .+118'),(0x146,'rcall .+2218'),(0x148,'sei')],
    'latch':[(0x1ca,'sbi 0x0b, 1'),(0x1cc,'ldi r22, 0x20'),(0x1ce,'dec r22'),(0x1d0,'brne .-4'),(0x1d2,'cbi 0x0b, 1')],
    'clock_low':[(0x1f8,'cbi 0x0b, 0'),(0x1fa,'ldi r22, 0x10'),(0x1fc,'dec r22'),(0x1fe,'brne .-4'),(0x200,'sbi 0x0b, 0')],
    'clock_high':[(0x202,'ldi r22, 0x10'),(0x204,'dec r22'),(0x206,'brne .-4')],
    'sixteen_iterations':[(0x20c,'cpi r18, 0x10'),(0x20e,'cpc r19, r1'),(0x210,'brne .-52')]}
    for n,start in [('pll_init',0x9a2),('pll_wake',0xaba)]:
        groups[n]=[(start+2*i,op) for i,op in enumerate(['ldi r24, 0x04','out 0x29, r24','ldi r24, 0x06','out 0x29, r24','in r0, 0x29','sbrs r0, 0','rjmp .-6'])]
    checks={n:all(ins.get(i)==op for i,op in seq) for n,seq in groups.items()}
    require(all(checks.values()),str(checks))
    r.update(clock_checks=checks,parent_flash_differences=[{'address':hex(i),'previous':hex(x),'integrated':hex(y)} for i,x,y in changes],unchanged_flash_bytes=len(a)-len(changes),hid_binary_identity='Entire HID driver and all other bytes except four clock-related changes match audited v0.120 flash image.',scope='Exact uploaded build and previous verified HID binary; no independent rebuild or hardware testing.')
    return r
if __name__=='__main__':print(json.dumps(audit(Path(__file__).resolve().parents[1]),indent=2))
