# v0.119 — Isolated input-only HID hardening candidate

## Scope and design
Derived from the original active 16 MHz firmware, NOT v0.114 clock or v0.112 suspend candidate. Only `src/main.c` (compile-time report size assertion) and the candidate copy of LUFA's `HIDClassDevice.c` differ. No active files, clocks, fuses, descriptor bytes, SNES mapping, USB identifiers, hardware or enclosure changed. Do not flash. No firmware promotion, fabrication or publication approval.

The existing descriptor declares a two-byte input report without IDs, a non-boot HID interface and no output or feature reports. All SetReport and Get/SetProtocol requests are unsupported; the candidate leaves SETUP pending for the existing USB core to clear and stall (`DeviceStandardReq.c`, final SETUP check). No host-length VLA or payload read remains in the HID driver. GetReport accepts class/interface IN, interface 0, input type/ID 0 and nonzero wLength; the fixed two-byte response is truncated by the existing control-stream writer if wLength is 1. Requests with larger wLength return the two-byte short packet; wLength never determines storage. Both input paths reject unexpected callback size or ID before copying/sending (the callback itself must honor its fixed-size contract). GetIdle and SetIdle validate direction, type, recipient, value and length; existing idle behavior otherwise retained. Interrupt-IN buffer fixed at two bytes. This driver is intentionally project-specific, not a generic LUFA replacement.

## Host verification
Run `python tools/test_hid_candidate_v119.py` with GCC (or set CC to a C11 host compiler). Actual candidate driver compiled against a minimal endpoint mock with -Wall -Wextra -Werror -Wvla. 262,929 scenarios passed, including all 65,536 lengths each for representative output and feature SetReport, every GetReport wValue and wLength, all bmRequestType values for GetReport, all idle duration values, wrong interface, invalid idle fields, callback size/ID checks, stream error and interrupt IN guards. Mock only models driver-level calls and truncation; it does not emulate actual USB hardware, transfer timing, interrupt races or host recovery. Original gamepad truth table passed all 65,536 raw patterns. The USB core STALL and stream truncation paths were inspected in the bundled source; on-device behavior remains pending. A fresh AVR build, binary and stack audit are mandatory. Prior v0.118 conditional stack estimate is not a bound for this changed image.

## Windows build (fresh extracted project root)
```powershell
python .\tools\prepare_hid_candidate_v119.py
powershell.exe -ExecutionPolicy Bypass -File .\hid-candidate-v0.119\build.ps1 -BuildLog "$PWD\hid-candidate-v0.119-build.log"
```
The preparation script checks 1,465 source hashes and copies sources to a new directory, refusing an existing destination. It does not copy stale target binaries. If existing directory, use `--output` with a new directory and adjust build command. Use the same prior build configuration and USB ID parameters; default IDs are not authorization. Upload build log plus `hid-candidate-v0.119/snestousb.elf`, `.hex`, `.lss`, `.map`. Do not program. If compilation fails, send log only.

## Remaining gates
Audit new AVR executable for fixed stack allocations and call chains including actual interrupt prologues; verify ELF/HEX identity, flash boundary, static SRAM and conservative stack estimate. Hardware enumeration, malformed-request STALL/recovery, input mapping, idle behavior, high-water stack measurement and controlled reset/power tests remain open. No candidate combination until each is independently qualified and owner approves. Programming/fabrication remain blocked; all prior readiness gates preserved.
