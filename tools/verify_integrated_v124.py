"""Offline review of the exact v0.123 owner build; Python 3 and GNU readelf."""
import hashlib, json, re
from pathlib import Path
from stack_v124 import review
from verify_binary_v124 import require, elf_image, negative_controls
from verify_binary_v120 import elf_image as parent_image

def audit(root):
    p=root/'validation/v0.124'; old=root/'validation/v0.122'
    e,h,l,m=[p/('snestousb.'+n) for n in ('elf','hex','lss','map')]
    r=review(e,l,h,m)
    log=(p/'integrated-candidate-v0.123-build.log').read_bytes()
    t=log.decode('utf-16' if log.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig')
    commands=[x for x in t.splitlines() if x.startswith('avr-gcc -c ')]
    require(len(commands)==14 and all(all(k in x.split() for k in ('-mmcu=atmega16u2','-DF_CPU=8000000UL','-DF_USB=16000000UL','-Werror')) for x in commands),'build flags/count mismatch')
    require('Finished building project' in t and '-Wl,--fatal-warnings' in t and not re.search(r'\b(?:error|warning|fatal error):',t,re.I),'build diagnostics or incomplete build')
    require(re.search(r'^\s*3922\s+34\s+16\s+3972\s+f84\s+snestousb\.elf',t,re.M),'build sizes mismatch')
    a,at,_=parent_image((old/'snestousb.elf').read_bytes()); b,bt,_=elf_image(e.read_bytes())
    require(bt[0x186:]==at[0x154:],'relocated post-main code differs')
    require(bytes(a[i] for i in range(3872,3906))==bytes(b[i] for i in range(3922,3956)),'initialized data differs')
    prefix_diff=[(i,at[i],bt[i]) for i in range(0x114) if at[i]!=bt[i]]
    require([i for i,_,_ in prefix_diff]==[0x2c,0x2d,0xee,0xef,0x110],'unexpected startup changes')
    ins={int(x[1],16):re.sub(r'\s+',' ',x[2].split(';')[0].strip()) for x in re.finditer(r'^\s*([0-9a-f]+):\s+(?:[0-9a-f]{2}\s+)+([^\n]+)',l.read_text(errors='replace'),re.M)}
    groups={
    'prescaler':[(0x130,'ldi r24, 0x80'),(0x132,'ldi r25, 0x01'),(0x134,'in r0, 0x3f'),(0x136,'cli'),(0x138,'sts 0x0061, r24'),(0x13c,'sts 0x0061, r25'),(0x140,'out 0x3f, r0')],
    'before_init':[(0x142,'rcall .+168'),(0x146,'rcall .+2268'),(0x148,'sei')],
    'idle_mode':[(0x14a,'in r24, 0x33'),(0x14c,'andi r24, 0xF1'),(0x14e,'out 0x33, r24')],
    'atomic_guard':[(0x150,'cli'),(0x152,'lds r24, 0x0128'),(0x156,'cpse r24, r1'),(0x158,'rjmp .+32'),(0x15a,'lds r24, 0x00D8'),(0x15e,'sbrs r24, 5'),(0x160,'rjmp .+24'),(0x162,'lds r24, 0x00E2'),(0x166,'sbrs r24, 4'),(0x168,'rjmp .+16')],
    'sleep_entry':[(0x16a,'in r24, 0x33'),(0x16c,'ori r24, 0x01'),(0x16e,'out 0x33, r24'),(0x170,'sei'),(0x172,'sleep')],
    'sleep_exit_and_recheck':[(0x174,'in r24, 0x33'),(0x176,'andi r24, 0xFE'),(0x178,'rjmp .-44')],
    'active_polling':[(0x17a,'sei'),(0x180,'rcall .+3112'),(0x182,'rcall .+2606'),(0x184,'rjmp .-54')],
    'latch':[(0x1fc,'sbi 0x0b, 1'),(0x1fe,'ldi r22, 0x20'),(0x200,'dec r22'),(0x202,'brne .-4'),(0x204,'cbi 0x0b, 1')],
    'clock_low':[(0x22a,'cbi 0x0b, 0'),(0x22c,'ldi r22, 0x10'),(0x22e,'dec r22'),(0x230,'brne .-4'),(0x232,'sbi 0x0b, 0')],
    'clock_high':[(0x234,'ldi r22, 0x10'),(0x236,'dec r22'),(0x238,'brne .-4')],
    'sixteen_iterations':[(0x23e,'cpi r18, 0x10'),(0x240,'cpc r19, r1'),(0x242,'brne .-52')],
    'suspend_freeze_pll_off':[(0xabc,'lds r24, 0x00D8'),(0xac2,'sts 0x00D8, r24'),(0xacc,'out 0x29, r1'),(0xace,'sts 0x0128, r1')],
    'wake_unfreeze':[(0xafa,'lds r24, 0x00D8'),(0xafe,'andi r24, 0xDF'),(0xb00,'sts 0x00D8, r24'),(0xb2c,'sts 0x0128, r24')]
    }
    for n,start in [('pll_init',0x9d4),('pll_wake',0xaec)]:
        groups[n]=[(start+2*i,op) for i,op in enumerate(['ldi r24, 0x04','out 0x29, r24','ldi r24, 0x06','out 0x29, r24','in r0, 0x29','sbrs r0, 0','rjmp .-6'])]
    checks={n:all(ins.get(i)==op for i,op in seq) for n,seq in groups.items()};require(all(checks.values()),str(checks))
    require(r['explicit_sei']==['0x148','0x170','0x17a'],'SEI sites changed')
    require(r['stack_pointer_writes']==['0xe4','0xe6','0x260','0x264','0x2f8','0x2fc','0x708','0x70c','0x770','0x774','0xdc6','0xdca','0xee2','0xee6'],'SP write sites changed')
    f={x['name']:x for x in r['functions']}; require(f['HID_Device_ProcessControlRequest']['frame']==15 and f['HID_Device_USBTask']['frame']==19,'HID frame changed')
    require('Endpoint_Read_Control_Stream_LE' not in f and 'CALLBACK_HID_Device_ProcessHIDReport' not in f,'unsupported output path linked')
    require(r['combined_screen']==146,'stack estimate changed')
    r.update(build={'units':len(commands),'diagnostics':0,'F_CPU':8000000,'F_USB':16000000,'sha256':hashlib.sha256(log).hexdigest()}, instruction_checks=checks, parent_comparison={'main_growth_bytes':50,'relocated_identical_text_bytes':len(at)-0x154,'initialized_data_identical':True,'startup_byte_differences':[(hex(i),x,y) for i,x,y in prefix_diff]}, static_remaining_after_screen=512-50-r['combined_screen'], negative_controls=negative_controls(e.read_bytes(),h.read_bytes(),l.read_bytes(),m.read_bytes()), scope='Exact submitted binary only; no independent rebuild, hardware, actual current, voltage, fuse, bootloader, USB or runtime stack verification.')
    return r
if __name__=='__main__':print(json.dumps(audit(Path(__file__).resolve().parents[1]),indent=2))
