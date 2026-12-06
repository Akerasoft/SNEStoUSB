"""Strict offline audit of the v0.114 clock-candidate binary pair (Python 3)."""
import hashlib,json,re,struct,sys
from pathlib import Path

def require(test, message):
    if not test: raise ValueError(message)

def hex_image(raw):
    out={};base=0;eof=False;records=0
    for line in raw.decode('ascii').splitlines():
        require(not eof and re.fullmatch(r':[0-9a-fA-F]+',line) is not None,'invalid HEX record or record after EOF')
        b=bytes.fromhex(line[1:]);require(len(b)>=5 and len(b)==b[0]+5 and sum(b)%256==0,'HEX length/checksum')
        count,hi,lo,kind=b[:4];addr=hi*256+lo;data=b[4:-1];records+=1
        if kind==0:
            require(addr+count<=65536,'record crosses 64 KiB boundary')
            for i,v in enumerate(data):
                a=base+addr+i;require(a not in out,'overlapping HEX records');out[a]=v
        elif kind==1:
            require(count==0 and addr==0,'invalid EOF');eof=True
        elif kind in (2,4):
            require(count==2 and addr==0,'invalid address extension');base=int.from_bytes(data,'big')<<(4 if kind==2 else 16)
        else: raise ValueError('unexpected HEX record type')
    require(eof and out,'missing EOF or data');return out,records

def elf_image(raw):
    require(raw[:7]==b'\x7fELF\x01\x01\x01','not ELF32 little endian')
    h=struct.unpack_from('<16sHHIIIIIHHHHHH',raw)
    _,typ,machine,version,entry,phoff,shoff,flags,ehsize,phsize,phnum,shsize,shnum,shstr=h
    require((typ,machine,version,entry,flags&0x7f)==(2,83,1,0,35),'unexpected ELF target/entry/architecture')
    require(phsize==32 and shsize==40 and phoff+phnum*phsize<=len(raw) and shoff+shnum*shsize<=len(raw),'invalid ELF table')
    sh=[struct.unpack_from('<10I',raw,shoff+i*shsize) for i in range(shnum)]
    def content(s):
        require(s[4]+s[5]<=len(raw),'section outside ELF');return raw[s[4]:s[4]+s[5]]
    strings=content(sh[shstr]);sections={strings[s[0]:].split(b'\0',1)[0].decode():s for s in sh}
    note=content(sections['.note.gnu.avr.deviceinfo']);require(b'atmega16u2\0' in note,'missing ATmega16U2 device note')
    t,d,b=(sections[n] for n in ('.text','.data','.bss'))
    require((t[1],t[3],t[5],d[1],d[3],d[5],b[1],b[3],b[5])==(1,0,4270,1,0x800100,34,8,0x800122,16),'unexpected section geometry')
    image={};loads=[]
    for i in range(phnum):
        kind,off,vaddr,paddr,fs,ms,pflags,align=struct.unpack_from('<8I',raw,phoff+i*phsize)
        if kind!=1:continue
        loads.append([off,vaddr,paddr,fs,ms,pflags]);require(fs<=ms and off+fs<=len(raw),'invalid load segment')
        if fs:
            require(paddr+fs<=0x3000,'loadable bytes outside proposed application area')
            for j,v in enumerate(raw[off:off+fs]):
                require(paddr+j not in image,'overlapping ELF load segments');image[paddr+j]=v
    require(loads==[[t[4],0,0,4270,4270,5],[d[4],0x800100,4270,34,34,6],[0,0x800122,0x800122,0,16,6]],'unexpected load segments')
    return image,content(t),loads

def audit(elf,hexraw,lss,mapraw):
    expected,t,loads=elf_image(elf);actual,records=hex_image(hexraw)
    require(expected==actual,'ELF/HEX flash byte mismatch')
    require(set(actual)==set(range(4304)),'unexpected flash span or gaps')
    dis={}
    for line in lss.decode().splitlines():
        m=re.match(r'^\s*([0-9a-f]+):\s*((?:[0-9a-f]{2} )*[0-9a-f]{2})(?:\s|$)',line)
        if m:
            a=int(m[1],16)
            for i,v in enumerate(bytes.fromhex(m[2])):
                require(a+i not in dis,'duplicate LSS address');dis[a+i]=v
    require(dis==dict(enumerate(t)),'ELF/LSS .text byte mismatch')
    mp=mapraw.decode(errors='replace')
    for n,addr,size in [('text',0,4270),('data',0x800100,34),('bss',0x800122,16)]:
        m=re.search(r'^\.'+n+r'\s+(0x[0-9a-f]+)\s+(0x[0-9a-f]+)\b',mp,re.M)
        require(m and (int(m[1],16),int(m[2],16))==(addr,size),'ELF/map layout mismatch: '+n)
    return {'pass':True,'target':'ATmega16U2','entry':0,'hex_records':records,'flash_bytes':len(actual),'flash_range':['0x0000','0x10CF'],'text_bytes_matched_to_LSS':len(t),'initialized_data_bytes':34,'bss_bytes':16,'static_sram_bytes':50,'sram_remaining_before_stack':462,'proposed_boot_start':'0x3000','application_space_remaining':0x3000-len(actual),'load_segments':loads,'sha256':{n:hashlib.sha256(v).hexdigest() for n,v in [('snestousb.elf',elf),('snestousb.hex',hexraw),('snestousb.lss',lss),('snestousb.map',mapraw),('canonical_flash_0000_10cf.bin',bytes(actual[i] for i in range(4304)))]},'limitations':'LSS proves .text identity; map proves layout, not prior .data identity. No independent rebuild, stack bound, physical readback, actual fuse/bootloader verification or runtime tests.'}

def negative_controls(elf,h,lss,mp):
    cases=[]
    def reject(name,e,x,l,m):
        try:audit(e,x,l,m)
        except ValueError as exc:cases.append({'name':name,'rejected':True,'reason':str(exc)})
        else:raise AssertionError('false acceptance: '+name)
    lines=h.splitlines();first=bytearray(bytes.fromhex(lines[0][1:].decode()));first[4]^=1
    reject('bad HEX checksum',elf,b'\n'.join([b':'+first.hex().encode()]+lines[1:]),lss,mp)
    first[-1]=(-sum(first[:-1]))%256
    reject('valid checksum, modified HEX payload',elf,b'\n'.join([b':'+first.hex().encode()]+lines[1:]),lss,mp)
    reject('missing HEX EOF',elf,b'\n'.join(lines[:-1]),lss,mp)
    reject('duplicate HEX record',elf,b'\n'.join([lines[0]]+lines),lss,mp)
    boot=bytes([1,0x30,0,0,0]);boot+=bytes([(-sum(boot))%256]);reject('extra byte in proposed boot area',elf,b'\n'.join(lines[:-1]+[b':'+boot.hex().encode(),lines[-1]]),lss,mp)
    reject('modified LSS byte',elf,h,lss.replace(b'6d c0',b'6c c0',1),mp)
    bad=bytearray(elf);bad[0x1142]^=1;reject('modified ELF initialized data',bytes(bad),h,lss,mp)
    reject('map size disagreement',elf,h,lss,re.sub(rb'(^\.text\s+0x[0-9a-f]+\s+)0x10ae',rb'\g<1>0x10ac',mp,count=1,flags=re.M))
    return cases

if __name__=='__main__':
    p=Path(sys.argv[1]); prior=Path(sys.argv[2]);args=[(p/'snestousb.elf').read_bytes(),(p/'snestousb.hex').read_bytes(),(prior/'snestousb.lss').read_bytes(),(prior/'snestousb.map').read_bytes()];r=audit(*args);r['negative_controls']=negative_controls(*args);print(json.dumps(r,indent=2))
