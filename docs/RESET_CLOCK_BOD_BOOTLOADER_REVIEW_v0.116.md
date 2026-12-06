# v0.116 — Reset clock, BOD, bootloader and prototype readiness

Date: 2026-12-05. Engineering review only. v0.115 clock-only candidate remains separate from v0.112 suspend-only and original active firmware. No source, board, enclosure, descriptor, fuse, lock or bootloader changes. No authorization to fabricate, erase, flash, change fuses, combine candidates or publish to GitHub.

## Reset path and decision

The v0.115 LSS shows the reset vector entering AVR runtime startup at byte 0xDC, before main sets CLKPR at 0x138/0x13C. With a 16 MHz external crystal and CKDIV8 unprogrammed, even an 8 MHz application starts with 16 MHz CPU execution. With CKDIV8 programmed it starts with 2 MHz and the reviewed main sets divide-by-two (8 MHz) before SNES and USB initialization. The external crystal remains 16 MHz and F_USB remains 16 MHz; the PLL divides its input by two then multiplies by six, for 48 MHz USB. This is a static design inference, not a measurement. The fuse cannot select divide-by-two directly. A prior bootloader or other executable that changes CLKPR can invalidate the assumption. Audit all reset paths (POR, external, brownout, watchdog, USB reset if enabled, and bootloader exit). The original active application selects divide-by-one and is not safe for low-voltage tests even with CKDIV8 programmed.

### Offline candidate comparison (not selected fuse values or write commands)

| Review scenario | LF | HF | EF | Reset CPU | Application CPU | Interpretation |
|---|---|---|---|---|---|---|
| v0.86 ISP-only reference | FF | D9 | F8 | 16 MHz | 16 MHz original / 8 MHz candidate | Nominal 5 V only; startup risk |
| Clock-only ISP study | 7F | D9 | F8 | 2 MHz | 8 MHz candidate | Preferred reset-clock study, not selected or programmed; BOD restriction remains |
| Conditional DFU reference | FF | D9 | F0 | 16 MHz | Depends on image | HWBE enabled; no qualified DFU image |
| Divided startup with HWBE enabled | 7F | D9 | F0 | 2 MHz | Depends on boot code | Not recommended without bootloader qualification |

All rows presume CKSEL=1111 low-power 8–16 MHz crystal and SUT=11; active-low fuse encoding. D9 keeps RESET and SPI programming available, debugWIRE disabled, BOOTRST unprogrammed, 4 KiB boot reservation. F8 disables HWB boot entry, F0 enables it; both have BOD code 000. Verify actual readback and device revision rather than assume a factory configuration. Boot lock bits separately reviewed; no lock writes. Do not use the v0.86 profile matcher as a write prescription or interpret the new 7F study as a mismatch to repair.

## BOD and rail limits

Microchip doc7799, Fig. 20-2, 8.11, 10.2.3, Table 26-4: 8 MHz core rating requires VCC >=2.7 V; 16 MHz needs >=4.5 V; existing regulator-enabled USB scheme needs UVCC >=4.0 V. MCU absolute operating upper bound 5.5 V, not a target for the entire adapter. The v0.108 hypothetical trace-only 100 mA screen at 4.4 V input gives VCC 4.396161 V and UVCC approximately 4.395 V. This omits cable, contact, dynamic and tolerance contributions; no actual margin is measured. Controller supply and logic thresholds remain independent unknowns.

| BODLEVEL | Datasheet VBOT (V) | Review |
|---|---|---|
| 000 | min 4.1 / typ 4.3 / max 4.5 | Existing candidate; high threshold may prevent startup at 4.4 V input; not a guarantee of 16 MHz rating |
| 001 | 4.0 nominal, limits not specified in table | Too close to USB regulator floor to guarantee protection or availability; no selection |
| 011 | 3.5 nominal, limits not specified | Can permit operation below USB regulator rating |
| 100 | 3.0 nominal, limits not specified | Same USB issue |
| 110 | min 2.5 / typ 2.7 / max 2.9 | Can permit CPU below 8 MHz rating and USB below rating |
| 111 | disabled | Not selected |
| 010, 101 | reserved | Do not use |

BOD measures VCC, not UVCC, has hysteresis (50 mV typical), finite detection time, and does not guarantee rail validity during all transients. A lower BOD alone is not a solution. Retain the existing proposed BOD for nominal 5 V review only, until supply behavior and controller operating requirements are known. A separate supervisor or regulated power architecture is a potential future design alternative if a guaranteed wider envelope is needed. Do not run an unverified reset or boot path below 4.5 V; do not intentionally sweep into out-of-spec operation. Low-voltage characterization and failure recovery are separate tests requiring a reviewed method.

## Bootloader review

Bundled firmware/LUFA/Bootloaders/DFU/BootloaderDFU.c SetupHardware explicitly selects clock_div_1 before USB_Init; with 16 MHz crystal this is 16 MHz core, regardless of CKDIV8. Its unmodified example makefile targets at90usb1287, USBKEY, F_CPU=8 MHz, F_USB=F_CPU, 128 KiB flash and 8 KiB boot reservation. It is neither an ATmega16U2 build nor a qualified binary. Factory bootloader code and locks are unknown. Do not infer factory DFU behavior from the LUFA example. A separate candidate would need target-specific build, prescaler and F_CPU/F_USB configuration, board driver and USB ID review, all reset/exit paths, vectors, USB functionality, and actual boot-section fit. D9 reserves 0x3000–0x3FFF (byte addresses); 4304 reported application flash bytes leave 7984 of 12288 application bytes by size only. Actual candidate HEX/ELF boundary and identity are not established. An ISP chip erase may destroy the bootloader and EEPROM; keep readback and recovery artifacts before any write approval.

## Prototype preparation — staged, no writes

1. Before bench work: obtain the candidate's actual ELF and HEX from the same clean Windows build as v0.115 evidence (or regenerate all five build artifacts together), plus original baseline ELF/HEX. Hash the files, regenerate LSS/map as needed and compare; check Intel HEX checksums, address range and application/boot boundaries, ELF load image identity, and stack budget. Historical bundled active HEX is not candidate evidence.
2. After prototype fabrication/assembly is separately approved: inspect component identity and polarity, shorts, continuity, connector and J3 orientation, 16 MHz crystal and load capacitors, RESET/HWB pullups, AVCC filter and UCAP. Start with one current-limited nominal 5 V supply, measured at target. No simultaneous programmer/USB supply or backfeed. Verify programmer voltage compatibility. Use slow ISP clock: e.g. 125 kHz only if target >=1 MHz is established; select slower setting if unknown. Datasheet requires each SCK phase >2 CPU cycles below 12 MHz, >3 cycles at >=12 MHz. Stop on signature mismatch; never force.
3. Read signature (expected 1E 94 89), fuses and locks before writes; read full flash and EEPROM if permitted, preserve hashes and programmer details. If protected or unreadable, stop and establish recovery; no erase to bypass locks. Compare actual fields with design study and review boot section. Do not change any fuse automatically.
4. Separate owner approval is required for exact firmware image, programming method, fuse values, flash/EEPROM/bootloader backup, recovery procedure and verified single supply. Confirm actual target clock and ISP access after any separately approved change. Never apply high-voltage programming to assembled board. No programming commands included.
5. At nominal 5 V, qualify original baseline and clock-only candidate under identical conditions with v0.113 bench protocol: enumeration, controls, timing, HID throughput, active/suspend current, repeated resume, resets and reconnects. Capture scope traces of startup, VCC/UVCC/AVCC/UCAP and J2 supply; verify oscillator without excessive probe loading. Review both USB-C orientations. Characterize reset and boot paths before approving any wider voltage sweep. Record uncertainty, fixture, controller, temperature and firmware hashes. No pass from simulation or enumeration alone. Keep suspend-only independent and only consider a combined candidate after separate validation.

## Evidence and sources

- Original v0.115 audit repeated; see validation/v0.116/clock-audit-recheck.json.
- Datasheet: https://ww1.microchip.com/downloads/en/DeviceDoc/doc7799.pdf (8.4, 8.11, 10.2.3, 20.3 Fig. 20-2, 25.2/25.3, 25.9, 26.3, Table 26-4); reviewed 2026-12-05. The source includes mixed page revision footers; confirm exact part revision and errata before programming.
- Local sources: v0.115 LSS; design-candidates/clock-v0.114/main.c and Makefile; firmware/LUFA/Bootloaders/DFU/BootloaderDFU.c and makefile; docs/MCU_CLOCK_FUSE_REVIEW_v0.86.md, docs/CPU_CLOCK_REVIEW_v0.114.md and docs/SUSPEND_BENCH_VALIDATION_v0.113.md.
- validation/v0.116/bench-readiness-template.csv contains only NOT_RUN gates. No hardware or programmer was accessed. No physical voltage, timing, enumeration, current or DFU result claimed.
