"""Static screening for the preserved ATmega16U2 baseline and clock ELF.
Requires Python 3 and GNU readelf. Not a proof of runtime stack safety.
"""
import re, json, subprocess, sys
from pathlib import Path
from verify_binary_v120 import audit, elf_image, require

def run(*a):return subprocess.check_output(a,text=True)
def review(elf,lss,hx,mp):
    identity=audit(elf.read_bytes(),hx.read_bytes(),lss.read_bytes(),mp.read_bytes())
    symbols=run('readelf','-sW',str(elf)); frames=run('readelf','--debug-dump=frames-interp',str(elf))
    funcs={}
    for line in symbols.splitlines():
        m=re.match(r'\s*\d+:\s+([0-9a-f]+)\s+(\d+)\s+(FUNC|NOTYPE)\s+\S+\s+\S+\s+(\d+)\s+(\S+)',line)
        if m and int(m[2]) and (m[3]=='FUNC' or m[5]=='__mulhi3'):
            a=int(m[1],16); funcs[a]={'name':m[5],'size':int(m[2]),'frame':2,'edges':set()}
    # Alias the event stub by its canonical label.
    stub=next(a for a,f in funcs.items() if f['name'].startswith('EVENT_USB_Device_') and f['size']==2);funcs[stub]['name']='USB_Event_Stub'
    current=None
    for line in frames.splitlines():
        m=re.search(r'FDE .*pc=([0-9a-f]+)\.\.([0-9a-f]+)',line)
        if m:current=int(m[1],16) if m[1]!=m[2] else None
        m=re.match(r'\s*[0-9a-f]+\s+r(?:28|32)\+(\d+)',line)
        if m and current in funcs:funcs[current]['frame']=max(funcs[current]['frame'],int(m[1]))
    ins={}
    for l in lss.read_text(errors='replace').splitlines():
        m=re.match(r'^\s*([0-9a-f]+):\s+(?:[0-9a-f]{2}\s+)+([a-z][a-z0-9]*)\s*(.*)',l)
        if m:ins[int(m[1],16)]=(m[2],m[3])
    unmatched=[]; indirect=[]; sei=[]; stack_writes=[]
    for a,(op,arg) in ins.items():
        if op=='sei':sei.append(hex(a))
        if op in ('icall','eicall','ijmp','eijmp'):indirect.append(hex(a))
        if op=='out' and re.match(r'0x3[de],',arg):stack_writes.append(hex(a))
        owners=[b for b,f in funcs.items() if b<=a<b+f['size']]
        if not owners:continue
        b=max(owners)
        if op in ('call','rcall','jmp','rjmp'):
            m=re.search(r';\s*0x([0-9a-f]+)\s*<',arg)
            if not m:unmatched.append(hex(a));continue
            dest=int(m[1],16)
            if op=='rcall' and dest==a+2:continue # local allocation
            if dest in funcs and dest!=b:funcs[b]['edges'].add(dest)
            elif not b<=dest<b+funcs[b]['size']:unmatched.append(hex(a))
            elif op in ('call','rcall'):unmatched.append(hex(a))
    # Cross-check the ISR: its CFI omits one saved byte (SREG push).
    for a,f in funcs.items():
        if f['name']=='__vector_11':
            count=sum(op=='push' for b,(op,arg) in ins.items() if a<=b<a+f['size'])
            require(count==15,'ISR push count changed');f['frame']=max(f['frame'],count+2)
    # Check leaf library assembly and cross-check fixed CFA by prologue review.
    require(not unmatched and not indirect,'unexpected transfer: '+str((unmatched,indirect)))
    def walk(a,trail=()):
        require(a not in trail,'recursive call graph')
        f=funcs[a]; children=[walk(c,trail+(a,)) for c in sorted(f['edges'])]; child=max(children,default=(0,[]),key=lambda x:x[0]);
        # Fixed report arrays are included in CFA frames.
        # No dynamic report allocation is added.
        dynamic=0
        return f['frame']+dynamic+child[0],[f['name']]+child[1]
    names={f['name']:a for a,f in funcs.items()}; main=walk(names['main']); irq=walk(names['__vector_11']);
    return {'identity':identity,'functions':[{**f,'address':hex(a),'edges':[funcs[c]['name'] for c in sorted(f['edges'])]} for a,f in sorted(funcs.items())],'explicit_sei':sei,'indirect_calls_or_jumps':indirect,'stack_pointer_writes':stack_writes,'foreground_screen':{'bytes':main[0],'path':main[1]},'interrupt_screen':{'bytes':irq[0],'path':irq[1]},'combined_screen':main[0]+irq[0],'limitation':'Conservative sum of maximum fixed CFA frames (including 2-byte return addresses), fixed report buffers included in CFA and one ISR. Tail calls charged as full calls. Infeasible paths may inflate result. No runtime stack watermark; conditional static estimate, not certified maximum. No hardware watermark or independent rebuild.'}


if __name__=='__main__':
    import hashlib
    from verify_binary_v120 import negative_controls
    p=Path(sys.argv[1]); e,h,l,m=[p/('snestousb.'+n) for n in ('elf','hex','lss','map')]
    r=review(e,l,h,m)
    log=(p/'integrated-candidate-v0.121-build.log').read_bytes(); t=log.decode('utf-16' if log.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig')
    commands=[x for x in t.splitlines() if x.startswith('avr-gcc -c ')]
    require(len(commands)==14 and all(all(k in x for k in ('-mmcu=atmega16u2','-DF_CPU=8000000UL','-DF_USB=16000000UL','-Werror')) for x in commands),'build flags/count mismatch')
    require('Finished building project' in t and not re.search(r'\b(?:error|warning|fatal error):',t,re.I),'build diagnostics or incomplete build')
    require(re.search(r'^\s*3872\s+34\s+16\s+3922\s+f52\s+snestousb\.elf',t,re.M),'build sizes mismatch')
    require(r['stack_pointer_writes']==['0xe4','0xe6','0x22e','0x232','0x2c6','0x2ca','0x6d6','0x6da','0x73e','0x742','0xd94','0xd98','0xeb0','0xeb4'],'SP write sites changed')
    require(r['explicit_sei']==['0x148'],'interrupt enable sites changed')
    f={x['name']:x for x in r['functions']}; require(f['HID_Device_ProcessControlRequest']['frame']==15 and f['HID_Device_USBTask']['frame']==19,'HID frame changed')
    require('Endpoint_Read_Control_Stream_LE' not in f and 'CALLBACK_HID_Device_ProcessHIDReport' not in f,'unsupported output path linked')
    require(r['combined_screen']==146,'stack screen changed')
    r['build']={'units':len(commands),'diagnostics':0,'F_CPU':8000000,'F_USB':16000000,'sha256':hashlib.sha256(log).hexdigest()}
    r['static_remaining_after_screen']=512-50-r['combined_screen']
    r['negative_controls']=negative_controls(e.read_bytes(),h.read_bytes(),l.read_bytes(),m.read_bytes())
    print(json.dumps(r,indent=2))
