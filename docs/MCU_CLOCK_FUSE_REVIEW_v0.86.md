# SNEStoUSB v0.86 — ATmega16U2 clock and programming review

Status: engineering candidates only. No device has been programmed or read. PCB, schematic, firmware, build scripts and rules unchanged from validated v0.85. Do not fabricate or program production devices on this basis.

## Clock and firmware

The active Makefile targets atmega16u2 with F_CPU=16000000 and F_USB=$(F_CPU). main.c clears WDRF, disables the watchdog, sets clock_div_1, then calls USB_Init with USB_OPT_REG_ENABLED | USB_OPT_AUTO_PLL. These operations do not select the external oscillator or program fuses. The bundled LUFA USBController_AVR8.h selects USB_PLL_PSC=(1 << PLLP0) for the U2 family at 16 MHz; avr-libc iom16u2.h maps PLLP0 to bit 2, the datasheet's PINDIV. The library writes the prescaler before PLLE and waits for PLOCK in the series-2 device initialization path. Expected PLL input is 8 MHz from the 16 MHz source /2 and USB clock is 48 MHz. An incorrect fuse or non-starting oscillator can prevent USB operation; compile success is not clock verification. The wait has no timeout in this path; investigate if hardware hangs. No code change is justified yet.

Datasheet errata for ATmega16U2 rev A/B restrict full-swing mode above 8 MHz; choose low-power crystal oscillator 8–16 MHz. C6/C7 provisional 18 pF C0G with 12 pF crystal load and assumed 3 pF stray; startup and drive margin still need tests.

## Candidate profiles (not write commands)

Zero means programmed. Candidate low byte FF: CKSEL=1111, SUT=11 (16K oscillator cycles plus reset delay 14 cycles and 65 ms for slow supply rise at 5 V), CKDIV8=1 (not programmed; divide by 1), CKOUT=1 (disabled). High D9: DWEN=1, RSTDSBL=1, SPIEN=0, WDTON=1, EESAVE=1, BOOTSZ=00, BOOTRST=1. Retains RESET and serial ISP, app reset vector and 4096-byte reserved boot region. EEPROM not preserved by chip erase. No lock writes proposed.

| Mode | Low | High | Extended | Intent |
|---|---|---|---|---|
| ISP-only prototype | FF | D9 | F8 | HWBE disabled, BOD code 000 |
| Conditional DFU candidate | FF | D9 | F0 | HWBE enabled, BOD code 000 |

BOD code 000 is nominal 4.3 V (4.1–4.5 V specified threshold range). It is a candidate for 5 V supply only, not a guarantee of 16 MHz voltage compliance; verify actual VCC/UVCC and droop over USB cable/port, startup, temperature and controller load. If brownout/reset problems occur, investigate supply and operating envelope, not simply lower BOD. Verify actual device revision and latest applicable datasheet before any writes. Reserved extended bits set to 1 in candidate; compare only implemented low nibble on readback. The decoder only tests general lock bits for unlocked access; boot lock bits need separate review, especially DFU. Do not blindly overwrite factory fuses or lock bits.

## Board connection review

Actual v0.85 PCB pad nets: J3 1=MISO (U1.17), 2=5V, 3=SCK (U1.15), 4=MOSI (U1.16), 5=RESET (U1.24), 6=GND. R5 and R6 each 10k pull RESET and HWB to 5V. SW1 RESET to GND, SW2 BOOT/HWB (U1.13) to GND. These support manual HWB-low reset entry if an appropriate bootloader exists and HWBE is programmed. Hold BOOT, press/release RESET, then release BOOT; normal reset with HWB high should start app if BOOTRST unprogrammed. No physical switch, header orientation, bootloader or DFU enumeration tested. Verify pin-1 orientation and target-voltage compatibility before connecting. Use only one power source; avoid backfeeding USB or programmer power.

## Readback-first prototype procedure (no writes)

1. Inspect assembled board, continuity/shorts and supply rails with current limiting; confirm actual oscillator installation and RESET/HWB pullups. Use a programmer compatible with 5 V target. Select an ISP SCK well below one-quarter of actual target clock (e.g. 125 kHz if target >=1 MHz; slower if needed). Verify programmer-specific speed setting. Do not override a wrong signature or force access.
2. In programmer software select ATmega16U2 and read signature (expected 1E 94 89), low/high/extended fuses and lock byte. Save raw binary files named signature.bin (3 bytes), lfuse.bin, hfuse.bin, efuse.bin, lock.bin (1 byte each) in a new readback directory. Record programmer, voltage, SCK and device markings. Read and preserve flash/EEPROM if readable; do not erase to bypass protection. Readback may be restricted by locks.
3. Run `python tools/clock_fuse_audit.py --profile isp --readback-dir readback --hex firmware/snestousb.hex` (or profile dfu only when intentionally reviewing a verified bootloader). Review all decoded fields. PROFILE_MATCH_ONLY does not approve programming. If values differ, stop and investigate rather than automatically correct.
4. Before any future fuse write, obtain explicit approval of exact part/profile, stable rails, clock source, readback and recovery plan. Keep SPIEN/RESET enabled, debugWIRE off. Verify a working external clock and programmer access before changing other fuses. No chip erase, lock writes or forced signature commands included here. Verify each changed byte after leaving programming mode/reset. A bad clock fuse can require external clock recovery; disabling RESET or ISP can require high-voltage parallel programming, not available on J3. Do not apply 12 V to this assembled circuit.
5. Rebuild fresh application with validate.ps1; audit the resulting HEX (not the historical bundled image). If factory DFU is present, preserve it; ISP programming may trigger chip erase and remove it. Do not use a write path until bootloader backup/recovery, lock configuration and exact image provenance are verified. The archive has LUFA bootloader sources but no qualified SNEStoUSB DFU image. Test DFU entry, app update, normal reset and ISP recovery separately. Use approved identifiers only before distribution.
6. On prototype measure supply and oscillator frequency using suitable low-capacitance technique (avoid loading crystal), startup under slow/fast ramp and repeated power cycles, drive level, USB enumeration, suspend/resume and controller timings. Actual fuses, PLL lock, USB and DFU operation remain pending.

## Application flash boundary

BOOTSZ=00 reserves 2048 words (4096 bytes) at byte 0x3000–0x3FFF; application 0x0000–0x2FFF (12288 bytes). The archived historical HEX has 4304 data bytes from 0 through 4303 (0x10CF), leaving 7984 bytes below the boot region. The current Windows log reports 4270 text + 34 data and 16 bss, but its freshly built HEX was not uploaded, so no identity claim is made. Utility validates Intel HEX checksums and address boundary; it does not authenticate firmware or a bootloader. Full application flash usage with reservation is 35.03%; SRAM static 50/512 (9.77%).

## References
- Microchip ATmega8U2/16U2/32U2 complete datasheet doc7799, sections 8.4, 8.11, 23.6, 23.8.15, 25.2/25.3, 26.5, 32.2.1: https://ww1.microchip.com/downloads/en/DeviceDoc/doc7799.pdf
- avr-libc header (historical reference for PLLP0 alias): https://sources.debian.org/src/avr-libc/1%3A2.0.0%2BAtmel3.6.2-1.1/libc/avr-libc/include/avr/iom16u2.h
- Local Makefile, main.c, USBController_AVR8.h/.c, PCB, and archived v0.85 reports are project evidence. No programmer or hardware accessible here.
