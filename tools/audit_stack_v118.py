"""Static screening for the preserved ATmega16U2 baseline and clock ELF.
Requires Python 3 and GNU readelf. Not a proof of runtime stack safety.
"""
import re, json, subprocess, sys
from pathlib import Path
from verify_binary_v117 import audit, elf_image, require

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
        # Both report VLAs sized from the 2-byte initialized previous-report buffer.
        # SetReport is explicitly EXCLUDED from any bounded result.
        dynamic=2 if f['name'] in ('HID_Device_ProcessControlRequest','HID_Device_USBTask') else 0
        return f['frame']+dynamic+child[0],[f['name']]+child[1]
    names={f['name']:a for a,f in funcs.items()}; main=walk(names['main']); irq=walk(names['__vector_11']);
    return {'identity':identity,'functions':[{**f,'address':hex(a),'edges':[funcs[c]['name'] for c in sorted(f['edges'])]} for a,f in sorted(funcs.items())],'explicit_sei':sei,'indirect_calls_or_jumps':indirect,'stack_pointer_writes':stack_writes,'foreground_screen':{'bytes':main[0],'path':main[1]},'interrupt_screen':{'bytes':irq[0],'path':irq[1]},'combined_screen_excluding_SetReport':main[0]+irq[0],'limitation':'Conservative sum of maximum fixed CFA frames (including 2-byte return addresses), both 2-byte report VLAs and one ISR. Tail calls charged as full calls. Infeasible paths may inflate result. Host-controlled SetReport VLA excluded; global bound FAIL. No hardware watermark or independent rebuild.'}

def main():
    root=Path(sys.argv[1] if len(sys.argv)>1 else '.'); f=root/'firmware'; c=root/'validation/v0.117'; p=root/'validation/v0.115'
    baseline=review(f/'snestousb.elf',f/'snestousb.lss',f/'snestousb.hex',f/'snestousb.map');clock=review(c/'snestousb.elf',p/'snestousb.lss',c/'snestousb.hex',p/'snestousb.map')
    src=(f/'LUFA/LUFA/Drivers/USB/Class/Device/HIDClassDevice.c').read_text(); section=src.split('case HID_REQ_SetReport:')[1].split('case HID_REQ_GetProtocol:')[0]
    require('uint16_t ReportSize = USB_ControlRequest.wLength;' in section and 'uint8_t  ReportData[ReportSize];' in section,'SetReport source changed; review anew')
    for path in (f/'snestousb.lss',p/'snestousb.lss'):
        t=path.read_text(); require(re.search(r'lds\s+r16, 0x012F',t) and re.search(r'lds\s+r17, 0x0130',t) and re.search(r'sub\s+r30, r16',t) and re.search(r'sbc\s+r31, r17',t),'allocation pattern changed')
    img1,_,_=elf_image((f/'snestousb.elf').read_bytes());img2,_,_=elf_image((c/'snestousb.elf').read_bytes());require((f/'snestousb.bin').read_bytes()==bytes(img1[i] for i in sorted(img1)),'baseline BIN mismatch')
    print(json.dumps({'baseline':baseline,'clock':clock,'baseline_BIN_match':True,'flash_byte_difference_count':sum(img1[a]!=img2[a] for a in img1),'SetReport_unbounded':True,'readiness':'BLOCKED'},indent=2))
if __name__=='__main__':main()
