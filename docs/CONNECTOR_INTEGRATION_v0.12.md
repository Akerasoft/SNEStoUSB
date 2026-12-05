# Connector integration gate (v0.12)
J2 now references Nintendo:SNES_Controller_Socket in the legacy schematic. This is a library link only, not an imported footprint or verified symbol. Do not route or fabricate.

1. Run hardware/fetch-nintendo.ps1 on Windows. Review upstream license before redistribution.
2. Open SNEStoUSB.sch in KiCad and save as modern .kicad_sch. Replace J2 with the exact socket symbol from Nintendo; preserve reference J2 and reconnect by signal, not graphical position.
3. Verify pin 1 +5V, 2 clock, 3 latch, 4 data, 5/6 NC, 7 ground against upstream symbol and physical socket continuity. This is the existing draft mapping, not independently verified.
4. Assign Nintendo:SNES_Controller_Socket and update PCB from schematic. Use the actual footprint, not a reconstructed land pattern. Resolve other missing footprints first.
5. Try the 45 mm courtyard along the 60 mm board edge; verify plug access, mounting hole clearance and component interference. Resize board if necessary.
6. Run ERC and DRC, review all errors and confirm schematic/PCB parity before routing.

Network DNS failed in the build environment; original files are not present. KiCad CLI and AVR-GCC are unavailable. No conversion, placement or routing was performed.
