import json, re, sys, hashlib
from pathlib import Path

def audit(path):
    p=Path(path)
    log=(p/'clock-candidate-v0.114-build.log').read_text(encoding='utf-16')
    lss=(p/'snestousb.lss').read_text(errors='replace')
    mp=(p/'snestousb.map').read_text(errors='replace')
    ins={int(a,16):re.sub(r'\s+',' ',s.split(';')[0].strip()) for a,s in re.findall(r'^\s*([0-9a-f]+):\s+(?:[0-9a-f]{2}\s+)+([^\n]+)',lss,re.M)}
    def seq(items): return all(ins.get(a)==s for a,s in items)
    cc=[l for l in log.splitlines() if l.startswith('avr-gcc -c ')]
    checks={
      'compiler_15_1_0':'15.1.0' in log,
      '14_compile_units':len(cc)==14,
      'all_clock_and_target_flags':all(all(f in l.split() for f in ['-DF_CPU=8000000UL','-DF_USB=16000000UL','-mmcu=atmega16u2','-Werror']) for l in cc),
      'strict_application_flags':all(all(f in l.split() for f in ['-Wextra','-Wformat=2','-Wshadow','-Wundef','-Wmissing-prototypes','-Wconversion','-Wsign-conversion']) for l in cc[:4]),
      'no_diagnostics':not re.search(r'(?im)\b(?:warning|error):',log),
      'link_and_completion':'-Wl,--fatal-warnings' in log and 'Finished building project' in log,
      'size_log':bool(re.search(r'4270\s+34\s+16\s+4320\s+10e0',log)),
      'size_map':all(re.search(r'^\.'+n+r'\s+0x[0-9a-f]+\s+0x'+s+r'\b',mp,re.M) for n,s in [('text','10ae'),('data','22'),('bss','10')]),
      'clock_unlock_and_divide':seq([(0x130,'ldi r24, 0x80'),(0x132,'ldi r25, 0x01'),(0x134,'in r0, 0x3f'),(0x136,'cli'),(0x138,'sts 0x0061, r24'),(0x13c,'sts 0x0061, r25'),(0x140,'out 0x3f, r0')]),
      'prescale_before_init':seq([(0x142,'rcall .+120'),(0x146,'rcall .+2336'),(0x148,'sei')]) and '0x1bc <snes_init>' in lss and '0xa68 <USB_Init>' in lss,
      'pll_init':seq([(0xa18,'ldi r24, 0x04'),(0xa1a,'out 0x29, r24'),(0xa1c,'ldi r24, 0x06'),(0xa1e,'out 0x29, r24'),(0xa20,'in r0, 0x29'),(0xa22,'sbrs r0, 0'),(0xa24,'rjmp .-6')]),
      'pll_wake':seq([(0xb30,'ldi r24, 0x04'),(0xb32,'out 0x29, r24'),(0xb34,'ldi r24, 0x06'),(0xb36,'out 0x29, r24'),(0xb38,'in r0, 0x29'),(0xb3a,'sbrs r0, 0'),(0xb3c,'rjmp .-6')]),
      'latch_delay':seq([(0x1cc,'sbi 0x0b, 1'),(0x1ce,'ldi r22, 0x20'),(0x1d0,'dec r22'),(0x1d2,'brne .-4'),(0x1d4,'cbi 0x0b, 1')]),
      'clock_low_delay':seq([(0x1fa,'cbi 0x0b, 0'),(0x1fc,'ldi r22, 0x10'),(0x1fe,'dec r22'),(0x200,'brne .-4'),(0x202,'sbi 0x0b, 0')]),
      'clock_high_delay':seq([(0x204,'ldi r22, 0x10'),(0x206,'dec r22'),(0x208,'brne .-4')]),
      'sixteen_iterations':seq([(0x20e,'cpi r18, 0x10'),(0x210,'cpc r19, r1'),(0x212,'brne .-52')]),
    }
    return {'checks':checks,'pass':all(checks.values()),'flash_bytes':4304,'static_sram_bytes':50,'sha256':{f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in [p/'snestousb.lss',p/'snestousb.map',p/'clock-candidate-v0.114-build.log']},'scope':'exact uploaded compiler layout; not runtime or ELF/HEX verification'}
if __name__=='__main__':
    result=audit(sys.argv[1]); print(json.dumps(result,indent=2)); sys.exit(0 if result['pass'] else 1)
