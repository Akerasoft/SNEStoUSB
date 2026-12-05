# Firmware build v0.5

Install AVR-GCC with avr-libc and GNU Make (a Windows-compatible shell and core utilities are needed by LUFA), plus Git if fetching LUFA. Ensure tools are on PATH. From the project root in PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File .\firmware\build.ps1 -FetchLufa
```

The script attempts to clone LUFA release tag LUFA-170418. The remote tag and script execution could not be verified here. Alternatively obtain release 170418 from https://github.com/abcminiuser/lufa and extract so `firmware/LUFA/LUFA/Build/lufa_core.mk` exists. Run the script without `-FetchLufa` for an existing checkout. The script does not overwrite an existing dependency. It cleans and builds, checks for nonempty HEX and ELF, and prints memory usage. Default prototype VID/PID: 03EB:2043. Override with `-UsbVid 0xVVVV -UsbPid 0xPPPP` using authorized values.

Manual alternative: from firmware, run `make clean` then `make all`. Expected outputs: `firmware/snestousb.hex` and `firmware/snestousb.elf`. Neither output has been generated in this release. Do not flash until pinout, clock and fuse configuration are reviewed. No DFU bootloader included.

Host test: from firmware, `cc -Wall -Wextra -Werror -Isrc src/gamepad.c tests/test_gamepad.c -o test_gamepad` then run it. On hardware verify Windows joy.cpl, all buttons, eight hat directions, neutral, simultaneous inputs, reconnect and both USB-C orientations. Verify controller timing on a scope.

Windows: ensure Git usr/bin utilities (rm.exe, mkdir.exe, sh.exe) are on PATH. AVR-GCC 15.1.0 verified with plain avr-size invocation.
