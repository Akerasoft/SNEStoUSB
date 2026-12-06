#!/usr/bin/env python3
"""Fail-closed static signature screen for the reviewed v0.112 AVR-GCC 15.1.0 build.
Not a general AVR decoder, binary authenticity proof, or runtime test.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

# Reviewed machine-code windows (byte addresses, little-endian instruction bytes).
# Relative branches are included: a matching opcode alone is insufficient.
WINDOWS = {
    'idle_mode_mask': (0x14a, '83 b7|81 7f|83 bf'),
    'interrupt_mask_and_three_guards': (0x150, 'f8 94|80 91 28 01|81 11|10 c0|80 91 d8 00|85 ff|0c c0|80 91 e2 00|84 ff|08 c0'),
    'arm_sleep_adjacent_sei_sleep_and_disarm': (0x16a, '83 b7|81 60|83 bf|78 94|88 95|83 b7|8e 7f|ea cf'),
    'normal_hid_path': (0x17a, '78 94|80 e0|91 e0|bf d6|52 d5|e5 cf'),
    'usb_interrupt_vector': (0x2c, '51 c5'),
    'suspend_guards_and_pll_off': (0xb0e, '80 91 e1 00|80 ff|1a c0|80 91 e2 00|80 ff|16 c0|80 91 e2 00|8e 7f|80 93 e2 00|80 91 e2 00|80 61|80 93 e2 00|80 91 d8 00|80 62|80 93 d8 00|80 91 27 01|82 ff|19 bc|10 92 28 01'),
    'wake_guards_pll_lock_clock_restore': (0xb4a, '80 91 e1 00|84 ff|2b c0|80 91 e2 00|84 ff|27 c0|80 91 27 01|82 fd|07 c0|84 e0|89 bd|86 e0|89 bd|09 b4|00 fe|fd cf|80 91 d8 00|8f 7d|80 93 d8 00'),
    'wake_interrupt_rearm_and_state_restore': (0xb7a, '80 91 e1 00|8f 7e|80 93 e1 00|80 91 e2 00|8f 7e|80 93 e2 00|80 91 e2 00|81 60|80 93 e2 00|80 91 26 01|81 15|d9 f1|84 e0|80 93 28 01'),
    'interrupt_return': (0xc14, '18 95'),
}

def audit(log, lss, linkmap):
    checks = {}
    def check(name, result):
        checks[name] = bool(result)
    check('toolchain_and_target', 'AVR_8_bit_GNU_Toolchain_4.0.0_52) 15.1.0' in log and '-mmcu=atmega16u2' in log)
    compile_lines = [line for line in log.splitlines() if line.startswith('avr-gcc -c ')]
    app = [line for line in compile_lines if re.search(r'\bsrc/(main|snes|gamepad|descriptors)\.c\b', line)]
    check('strict_flags', len(compile_lines)==14 and len(app)==4 and all('-Werror' in line.split() for line in compile_lines) and all('-Wconversion' in line.split() and '-Wsign-conversion' in line.split() for line in app) and '-Wl,--fatal-warnings' in log)
    check('successful_build_no_diagnostics', 'Finished building project' in log and not re.search(r'(?im)\b(?:fatal error|error|warning):|make: \*\*\*', log))
    check('build_sizes', re.search(r'(?m)^\s*4320\s+34\s+16\s+4370\s+1112\s+snestousb\.elf\s*$', log))
    check('avr_elf', 'file format elf32-avr' in lss)
    check('map_sizes', all(re.search(r'(?m)^'+re.escape(n)+r'\s+0x[0-9a-f]+\s+0x'+s+r'\b', linkmap) for n,s in [('.text','10e0'),('.data','22'),('.bss','10')]))
    check('lss_sizes', all(re.search(r'(?m)^\s*\d+\s+'+re.escape(n)+r'\s+0*'+s+r'\b', lss) for n,s in [('.text','10e0'),('.data','22'),('.bss','10')]))
    check('map_symbols', all(re.search(r'(?m)^\s*0x0*'+a+r'\s+'+re.escape(n)+r'\s*$', linkmap) for a,n in [('114','main'),('ad0','__vector_11'),('800128','USB_DeviceState'),('f00','HID_Device_USBTask'),('c28','USB_USBTask')]))
    check('lss_symbols', all(re.search(r'(?m)^0*'+a+r' <'+re.escape(n)+r'>:', lss) for a,n in [('114','main'),('ad0','__vector_11'),('f00','HID_Device_USBTask'),('c28','USB_USBTask')]))
    text = lss.partition('Disassembly of section .text:')[2].split('Disassembly of section ',1)[0]
    records = {}
    duplicates = False
    for match in re.finditer(r'(?m)^\s*([0-9a-f]+):\s+((?:[0-9a-f]{2}[ \t]+){2,4})[ \t]*([a-z.][a-z0-9.]*)\b', text):
        address=int(match[1],16)
        if address in records: duplicates=True
        records[address]=(bytes.fromhex(match[2]),match[3])
    check('instruction_listing_unique', bool(records) and not duplicates)
    for name,(address,pattern) in WINDOWS.items():
        ok=True
        for raw in pattern.split('|'):
            expected=bytes.fromhex(raw)
            ok &= records.get(address,(None,None))[0] == expected
            address += len(expected)
        check(name,ok)
    check('explicit_sleep_mnemonics', records.get(0x170)==(b'\x78\x94','sei') and records.get(0x172)==(b'\x88\x95','sleep') and records.get(0xc14)==(b'\x18\x95','reti'))
    return {'status':'PASS_STATIC_SCREEN' if all(checks.values()) else 'FAIL_REVIEW_REQUIRED','checks':checks,'memory_bytes':{'flash':4354,'static_sram':50} if all(checks.values()) else None,'limitations':['Exact reviewed v0.112 code windows and symbol layout only; changed compiler or layout requires manual review.','No ELF/HEX provided; text evidence cannot authenticate a flash image.','No runtime, wake latency, current, stack high-water or compliance evidence.']}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('build_log',type=Path); p.add_argument('lss',type=Path); p.add_argument('map',type=Path)
    p.add_argument('--output',type=Path)
    a=p.parse_args(); paths=[a.build_log,a.lss,a.map]; raw=[x.read_bytes() for x in paths]
    result=audit(*(x.decode('utf-16' if x.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig',errors='strict') for x in raw))
    result['input_sha256']={label:hashlib.sha256(data).hexdigest() for label,data in zip(('build_log','lss','map'),raw)}
    report=json.dumps(result,indent=2)+'\n'
    if a.output: a.output.write_text(report,encoding='utf-8')
    print(report,end='')
    return 0 if result['status']=='PASS_STATIC_SCREEN' else 1

if __name__=='__main__': raise SystemExit(main())
