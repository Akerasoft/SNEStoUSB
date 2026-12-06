# v0.112 — Suspend candidate compiler compatibility fix (2026-12-05)

The owner's AVR-GCC 15.1.0 build of isolated v0.111 stopped at main.c:17, `set_sleep_mode(SLEEP_MODE_IDLE)`, with `-Werror=sign-conversion` (-15 to uint8_t). The original log is archived in validation/v0.112/v0.111-failed-build.log. The AVR-LibC macro complements the three mode-bit mask without explicit narrowing (reference: https://avrdudes.github.io/avr-libc/avr-libc-user-manual/sleep_8h_source.html). This is a compiler compatibility fix, not a hardware failure. No compiler flag or toolchain header is changed.

New isolated design-candidates/suspend-v0.112 selects Idle (SM2:SM0=000) using an explicit uint8_t mask in SMCR. Other bits are preserved, including SE. The sleep decision and interrupt sequence are unchanged. The v0.111 candidate and preparation script remain available for history. Active firmware, hardware, and enclosure are byte-for-byte unchanged. Host GCC 14.2.0 strict build and run passed all 256 starting SMCR values, 24 state/clock/wake combinations plus simulated wake/re-entry; 69 project unit tests passed. Host tests are not AVR compilation or timing verification. Candidate AVR-GCC 15.1.0 build/link/disassembly and physical suspend current/resume remain pending. Supply voltage margin, physical fit, USB impedance and manufacturing gates remain open. No fabrication or flashing approval. GitHub deferred.

## Windows build (fresh extracted project root)
```powershell
python .\tools\prepare_suspend_candidate_v112.py
powershell.exe -ExecutionPolicy Bypass -File .\suspend-candidate-v0.112\build.ps1 -BuildLog "$PWD\suspend-candidate-v0.112-build.log"
```
Upload the build log, `suspend-candidate-v0.112/snestousb.lss` and `.map` if generated. If preparation reports existing directory, use `--output` with a new directory and adjust the build path. Do not flash yet. Inspect AVR disassembly for adjacent SEI/SLEEP and correct SMCR handling before further promotion.
