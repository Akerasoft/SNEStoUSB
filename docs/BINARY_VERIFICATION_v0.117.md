# v0.117 — 8 MHz candidate binary verification (2026-12-05)

## Scope and outcome
The owner supplied snestousb.elf and snestousb.hex after the v0.116 request. The files are retained byte-for-byte under validation/v0.117, not substituted for the active firmware or the separate suspend candidate. Static binary verification PASS. No source, PCB, enclosure, fuses, lock bits or bootloader changed. No permission to flash, fabricate, merge candidates or publish.

## Evidence
- ELF32 little-endian executable, AVR machine 83, AVR35 architecture, entry 0x0000, device note identifies atmega16u2.
- Every one of 271 Intel HEX records (270 data and one EOF) has valid count and checksum. No overlap, unexpected record type, missing EOF or gaps. Exact flash address/value equality with all file-backed ELF PT_LOAD bytes (including initialized SRAM data). The zero-fill .bss segment contributes no flash bytes.
- All 4,270 .text bytes equal the complete v0.115 LSS opcode byte listing; prior audited CPU prescaler, PLL and SNES delay instructions therefore match the actual candidate image. This establishes executable identity, not an independent source rebuild. The previous LSS has no .data byte dump, so historical .data identity is not independently established. ELF/map section start addresses and sizes match.
- 8 negative controls rejected (see binary-audit.json). SHA-256 hashes of original inputs and canonical flash image recorded there.

## Memory (byte addresses, inclusive ranges)
| Region | Range | Size |
|---|---|---:|
| .text flash | 0x0000–0x10AD | 4270 B |
| .data initializer flash | 0x10AE–0x10CF | 34 B |
| Free within proposed application reservation | 0x10D0–0x2FFF | 7984 B |
| Proposed boot reservation (v0.116 HF D9 study) | 0x3000–0x3FFF | 4096 B |
| .data SRAM | 0x0100–0x0121 | 34 B |
| .bss SRAM | 0x0122–0x0131 | 16 B |
| Remaining SRAM including stack | 0x0132–0x02FF | 462 B |

Flash 4304/16384 = 26.27% overall, 4304/12288 = 35.03% of proposed application area. Static SRAM 50/512 = 9.77%. ELF uses AVR linker SRAM offset 0x800000. No bytes in the candidate HEX address the proposed boot section, EEPROM or fuse space. This does NOT guarantee bootloader preservation by a programmer: chip erase can erase other regions. Actual fuses, installed bootloader, locks and readback remain unknown. Stack usage is not bounded by these static results.

## Reproduce
From project root: `python tools/verify_binary_v117.py validation/v0.117 validation/v0.115`. Python standard library only; exact-build verifier intentionally rejects other layouts. The readelf report is independent structural evidence. Historical validation records remain immutable.

## Next gate — v0.118
Complete static stack/call-chain review (including interrupt nesting, indirect calls, runtime/USB stack usage) and obtain original active baseline ELF/HEX plus corresponding build evidence if not already present and verifiable. Prepare readback-first ISP prototype readiness review using v0.116 checklist; no physical activity until separately authorized. Nominal 5 V only for initial qualification. Physical timing, enumeration, suspend current, voltage, controller compatibility, recovery, bootloader and physical fit remain open. No fuse selection or candidate promotion.
