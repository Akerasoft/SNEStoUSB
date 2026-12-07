# v0.135 — Standard passive schematic symbols (2026-12-07)

The active schematic now uses standard KiCad `Device:R_US` US-style zig-zag resistor symbols for R1–R6 and `Device:C` unpolarized capacitor symbols for C1–C7. The old custom rectangular placeholder symbols are no longer referenced by the active schematic.

Component values, references, 0603 footprints, and pin 1/pin 2 net mappings are preserved. Symbols are horizontal with pin 1 on the left and pin 2 on the right. See `../docs/KICAD_PASSIVE_SYMBOLS_v0.135.md`.

Open in KiCad 10, inspect the schematic, and run ERC. This update has not yet been GUI-validated or ERC-verified. No PCB layout or manufacturing outputs were changed.

# v0.134 — PCB back-side license attribution (2026-12-07)

The main PCB back-side silkscreen (`B.SilkS`) retains `Copyright (c) Akerasoft 2026` and now adds `Licensed under CC BY 4.0` plus `creativecommons.org/licenses/by/4.0`. See `../docs/PCB_SILKSCREEN_LICENSE_v0.134.md`.

The source-only edit does not change board geometry, footprints, pads, nets or copper. Open and verify in KiCad 10, run DRC, regenerate Gerbers and obtain PCBWay review of the updated bottom-silkscreen preview before production. Owner-confirmed mechanical CAD toolchain: FreeCAD 26.3. No fabrication authorization.

# v0.102 — PCB 3D model refinement

See `docs/PCB_3D_MODELS_v0.102.md` at the project root. Earlier notes below.

# v0.101 — J2 3D STEP attached

Active PCB and connector library now reference the project-local approximate SNES STEP. See `docs/CONNECTOR_STEP_v0.101.md` (project root). Earlier notes below.

# Active hardware — v0.98

Promoted byte-for-byte from the v0.97 combined candidate that passed KiCad ERC, DRC and schematic parity. Open `SNEStoUSB.kicad_pro`; use `BOM_v0.98.csv` (identical to validated v0.96 BOM). Do not use the legacy draft files from `design-candidates/rollback-v0.89`. All local library paths are relative to this project. No Nintendo registration in this active project. The archived historical material is not cleared for public redistribution. Physical fit, voltage envelope, suspend current, USB impedance, VID/PID and fabrication remain open.


# v0.136 — PCB project URL and revision marking

The back silkscreen now includes `github.com/Akerasoft/SNEStoUSB` and `PCB REV A` below the existing copyright and CC BY 4.0 attribution. `PCB REV A` is the hardware revision identifier, not the firmware or project milestone version. See `../docs/PCB_SILKSCREEN_URL_REV_v0.136.md`.

Open in KiCad 10, inspect text size/clearance, run DRC and regenerate Gerbers including `B.SilkS` before sending the revised package to PCBWay. The previously submitted Gerbers do not contain these markings; no fabrication authorization is implied.
