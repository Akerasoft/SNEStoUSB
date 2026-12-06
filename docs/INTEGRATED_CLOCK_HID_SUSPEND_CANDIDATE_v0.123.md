# v0.123 — Clock + HID + USB suspend integration

## Scope
Separate source candidate; do not replace active firmware. Compose the v0.121 clock/HID source (v0.122 build evidence) with the v0.112 suspend source (v0.113 build evidence). The 12 common suspend baseline hashes agree with the 1,465-entry integrated manifest. Exact previous clock Makefile, hardened HID driver, and suspend helper are retained. Only main.c combines the parent changes; the new workspace overlays Makefile, src/main.c, src/suspend_idle.h and LUFA HIDClassDevice.c. No changes to descriptors, active firmware, hardware, enclosure, USB identity, fuse settings or bootloader.

## Behavior and limitations
16 MHz crystal, /2 CPU prescale (8 MHz), existing 48 MHz USB PLL configuration. The main loop selects Idle and skips HID/USB polling only when LUFA reports Unattached with frozen USB clock and wake interrupt enabled, checked with interrupts masked. The existing suspend helper enables sleep, enables interrupts immediately before sleep, then disables sleep on return. No remote wake, new PLL changes, controller power switching or GPIO changes. Verify that the AVR compiler preserves the SEI/SLEEP adjacency. Controller remains powered; total suspend current may still exceed the applicable limit. CPU clock, reset/BOD, USB regulator and bootloader caveats in v0.116 remain. Existing 16 MHz bench-plan voltage criterion must be adjusted for the 8 MHz application only after supply/USB/reset/boot path qualification; do not perform a low-voltage sweep yet.

## Reproducible offline tests
From project root with Python 3, GCC, make and GNU readelf on PATH as applicable:

```
python tools/test_integrated_candidate_v123.py -v
python tools/test_integrated_hid_v123.py
python -m unittest discover -s tools -p test_clock_candidate_v114.py -v
python tools/verify_integrated_v122.py
```

Six integration tests passed: exact parent identity/manifest overlap, reversible main composition, complete clean staging and hash verification, 14 AVR compile commands dry-run at 8 MHz F_CPU and 16 MHz F_USB, actual suspend helper host mock (256 SMCR inputs, 24 state/freeze/wake combinations and simulated wake/re-entry), and staged controller mapping (65,536 input patterns). HID driver host mock passed 262,929 scenarios with strict GCC and VLA warnings. Prior clock-only tests and parent binary review results are archived separately. Host mock tests do not model AVR sleep timing, asynchronous bus events, USB electrical operation, current, target binary or maximum stack usage. AVR compiler is not available here.

## Windows build (fresh extracted project root)

```powershell
python .\tools\prepare_integrated_candidate_v123.py
powershell.exe -ExecutionPolicy Bypass -File .\integrated-candidate-v0.123\build.ps1 -BuildLog "$PWD\integrated-candidate-v0.123-build.log"
```

Preparation rejects an existing output directory and verifies baseline hashes. Upload the build log and snestousb.elf, snestousb.hex, snestousb.lss, snestousb.map from the new workspace. No target binary is supplied for v0.123. Do not substitute the earlier artifacts. Next audit: verify build flags, ELF/HEX/LSS/map identity, flash boundaries, 8 MHz prescale/SNES delay and USB PLL paths, fixed HID frames and rejection logic, SMCR mask and atomic guard, adjacent SEI/SLEEP, wake/PLL restoration, ISR graph and new stack estimate. Review relocated instructions rather than reusing old addresses. Previous 146 B conditional stack screen does not certify the new candidate. Runtime watermark and bus/current/resume checks remain outstanding. See v0.113 bench protocol and v0.116 reset/BOD review. No fabrication, flashing, fuse changes, promotion or GitHub publication approved.
