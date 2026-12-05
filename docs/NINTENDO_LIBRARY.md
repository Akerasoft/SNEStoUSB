# Nintendo connector library integration

Download the original [symbol library](https://raw.githubusercontent.com/pdaehne/SNES-Userport-Adapter/main/Nintendo.kicad_sym). Check upstream license and record commit SHA before bundling. Save under hardware/symbols/Nintendo.kicad_sym. In KiCad, migrate the legacy schematic to modern format, add the library to the project symbol library table, and replace J2 with the appropriate SNES socket symbol. Verify every pin against the physical socket and existing signal nets (+5V, GND, CLOCK, LATCH, DATA). Check unused pins and footprint association. Regenerate PCB net mapping and run ERC/DRC. A symbol is not a verified footprint.

### v0.10.2 — User-selected Nintendo footprint
- HW-005: use Nintendo:SNES_Controller_Socket for J2, upstream source https://raw.githubusercontent.com/pdaehne/SNES-Userport-Adapter/main/Nintendo.pretty/SNES_Controller_Socket.kicad_mod.
- Source inspected: seven plated through-hole pads, 1.5 mm drills, 2.5 x 3.5 mm pads; x positions 0, 4, 8, 12, 18.5, 22.5, 26.5 mm, all y=0. Courtyard 45 x 17.25 mm.
- Direct file download in build environment failed; upstream file not bundled. Physical fit, symbol mapping, license, commit pinning and KiCad validation pending. Existing schematic and PCB unchanged. Do not fabricate.

### v0.11 — Reproducible retrieval
From project root run `powershell -ExecutionPolicy Bypass -File .\hardware\fetch-nintendo.ps1`. Optionally pass `-Revision <commit SHA>`. The script resolves a commit, checks basic file format and pad numbers, checks that the library contains those pin numbers (not necessarily in the selected symbol), registers the symbol library and records hashes. Review upstream license before redistribution. Script execution is untested here.

Existing J2 mapping to compare in KiCad (not independently verified): 1=5V, 2=CLOCK, 3=LATCH, 4=DATA, 5/6=NC, 7=GND. Open legacy schematic, save in modern format, replace J2 with the actual socket symbol, compare each pin by signal name, assign Nintendo:SNES_Controller_Socket, update PCB from schematic. Confirm physical orientation and continuity with the purchased socket before routing. Do not assume the current mapping is correct. Check the 45 mm courtyard against the board and mounting holes; resize if needed. Run ERC/DRC after integration.
