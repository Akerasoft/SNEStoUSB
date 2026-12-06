#!/usr/bin/env python3
"""Offline ATmega16U2 fuse and application HEX review. Never accesses hardware."""
import argparse
import hashlib
import json
from pathlib import Path

SIGNATURE = bytes.fromhex('1e9489')
PROFILES = {'isp': (0xff, 0xd9, 0xf8), 'dfu': (0xff, 0xd9, 0xf0)}


def decode(low, high, extended, lock, signature, profile):
    if any(not 0 <= x <= 255 for x in (low, high, extended, lock)):
        raise ValueError('Fuse and lock bytes must be 0..255')
    expected = PROFILES[profile]
    boot_size = {0: 4096, 1: 2048, 2: 1024, 3: 512}[(high >> 1) & 3]
    checks = {
        'signature_matches': signature == SIGNATURE,
        'clock_and_startup_match': low == expected[0],
        'high_fuse_matches': high == expected[1],
        'extended_defined_bits_match': (extended & 15) == (expected[2] & 15),
        'general_lock_bits_unlocked': (lock & 3) == 3,
    }
    return {'profile': profile, 'status': 'PROFILE_MATCH_ONLY' if all(checks.values()) else 'REVIEW_REQUIRED',
            'signature': signature.hex(), 'fuses': {'low': f'0x{low:02X}', 'high': f'0x{high:02X}', 'extended': f'0x{extended:02X}', 'lock': f'0x{lock:02X}'},
            'decoded': {'cksel': low & 15, 'sut': (low >> 4) & 3, 'ckdiv8_enabled': not bool(low & 128), 'ckout_enabled': not bool(low & 64),
                        'debugwire_enabled': not bool(high & 128), 'reset_disabled': not bool(high & 64), 'isp_enabled': not bool(high & 32), 'watchdog_always_on': not bool(high & 16),
                        'eeprom_preserved_on_erase': not bool(high & 8), 'boot_reset_enabled': not bool(high & 1), 'boot_size_bytes': boot_size, 'boot_start_byte': 16384 - boot_size,
                        'hwb_enabled': not bool(extended & 8), 'bod_code': extended & 7, 'boot_lock_bits': (lock >> 2) & 15},
            'checks': checks, 'limitations': ['Candidate profile only; no authorization to program.', 'Bootloader presence, contents, boot lock compatibility, supply margin and oscillator operation require separate verification.', 'Reserved extended and lock bits are not compared.']}


def hex_audit(path, limit=0x3000):
    raw = path.read_bytes(); mem = {}; base = 0; eof = False
    for line in raw.decode('ascii').splitlines():
        if not line.strip(): continue
        if eof or not line.startswith(':'): raise ValueError('Invalid record or data after EOF')
        r = bytes.fromhex(line[1:]); n = r[0] if r else -1
        if len(r) != n + 5 or sum(r) & 255: raise ValueError('Invalid Intel HEX length/checksum')
        addr = int.from_bytes(r[1:3], 'big'); typ = r[3]; data = r[4:-1]
        if typ == 0:
            for i, b in enumerate(data):
                a = base + addr + i
                if a in mem: raise ValueError('Overlapping HEX records')
                mem[a] = b
        elif typ == 1 and n == 0 and addr == 0: eof = True
        elif typ in (2,4) and n == 2 and addr == 0: base = int.from_bytes(data,'big') << (4 if typ == 2 else 16)
        else: raise ValueError('Unsupported or malformed HEX record')
    if not eof or not mem or min(mem) != 0: raise ValueError('Missing EOF or reset-address data')
    return {'sha256': hashlib.sha256(raw).hexdigest(), 'data_bytes': len(mem), 'first_byte': min(mem), 'last_byte': max(mem), 'application_limit_exclusive': limit, 'fits_reserved_boot_region': max(mem) < limit}


def read_exact(folder, name, size):
    b = (folder/name).read_bytes()
    if len(b) != size: raise ValueError(f'{name}: expected {size} raw bytes')
    return b


def main():
    p = argparse.ArgumentParser(description=__doc__); p.add_argument('--profile', choices=PROFILES, default='isp'); p.add_argument('--readback-dir',type=Path); p.add_argument('--hex',type=Path); p.add_argument('--output',type=Path); a=p.parse_args()
    if not a.readback_dir and not a.hex: p.error('Specify --readback-dir and/or --hex')
    try:
        result = {}; ok = True
        if a.readback_dir:
            d=a.readback_dir; result['readback']=decode(*(read_exact(d,n,1)[0] for n in ('lfuse.bin','hfuse.bin','efuse.bin','lock.bin')),read_exact(d,'signature.bin',3),a.profile); ok &= result['readback']['status']=='PROFILE_MATCH_ONLY'
        if a.hex: result['application_hex']=hex_audit(a.hex); ok &= result['application_hex']['fits_reserved_boot_region']
        data=json.dumps(result,indent=2)+'\n'
        if a.output: a.output.write_text(data,encoding='utf-8')
        print(data,end=''); return 0 if ok else 1
    except (ValueError,OSError,IndexError) as e: p.exit(2,f'Audit failed: {e}\n')

if __name__=='__main__': raise SystemExit(main())
