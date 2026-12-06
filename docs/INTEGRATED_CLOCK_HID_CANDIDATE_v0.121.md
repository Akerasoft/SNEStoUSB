# v0.121 — Integrated clock and HID source candidate

## Scope
Compose the previously independently AVR-build-verified clock-only v0.114 and HID-only v0.119 sources, with their identical baseline manifests. This is a new isolated source candidate, not a verified integrated executable. No suspend functionality, active firmware promotion, hardware, enclosure, descriptor, USB ID, fuse, or bootloader changes. Keep all previous evidence and files. `Makefile` is identical to the clock candidate; `HIDClassDevice.c` is identical to the HID candidate. `main.c` combines the clock guards and /2 prescaler with the two-byte report assertion. No other source changes.

## Results
Four integration tests pass: exact composition against both parents, clock/report guards and initialization order, clean workspace with hash verification and refusal of existing/active destinations, and GNU make dry-run. Five earlier clock source regression tests pass. All 14 scheduled compile commands target ATmega16U2 with F_CPU=8000000UL, F_USB=16000000UL and -Werror. GNU make dry-run does not compile or link. The actual integrated HID driver compiles on the host against endpoint mocks with -Werror -Wvla and passes 262929 scenarios. The staged unchanged gamepad source passes all 65536 input patterns. These are source and host results, not integrated AVR or physical proof. AVR-GCC is not available in this environment. No flash size, binary stack bound, USB timing or power claim for the integrated candidate is made.

## Windows AVR build (extract ZIP into a fresh directory, then enter SNEStoUSB)
Use the same AVR-GCC 15.1.0 and make tools used for the previous Windows builds. In PowerShell:

```powershell
python .\tools\prepare_integrated_candidate_v121.py
powershell.exe -ExecutionPolicy Bypass -File .\integrated-candidate-v0.121\build.ps1 -BuildLog "$PWD\integrated-candidate-v0.121-build.log"
```

Preparation refuses an existing workspace; for a repeat build use a fresh extracted root or `--output` with a new path and adjust the build command. The candidate contains no stale executable outputs. Upload the root build log `integrated-candidate-v0.121-build.log` and `snestousb.elf`, `snestousb.hex`, `snestousb.lss`, `snestousb.map` from the integrated candidate directory. If the build fails, upload the complete log. Do not flash. The VID/PID remain experimental and are not approved for distribution.

## v0.122 verification gates
- Verify 14 translation units, compiler flags, no diagnostics, ELF/HEX/LSS/map equality and flash section limits; avoid fixed addresses or size expectations inherited from the independent candidates.
- Inspect actual linked prescaler initialization, PLL startup/wake, and SNES delay loop counts at 8 MHz; inspect HID request dispatch, fixed stack frames, and control core STALL path.
- Recalculate linked call graph/interrupt stack estimate and remaining SRAM; physical high-water, USB transactions, timing and voltage verification still pending.
- Review suspend integration separately only after integrated build evidence passes. CKDIV8/BOD/bootloader choices, programming, fabrication, publication and physical validation remain deferred.
