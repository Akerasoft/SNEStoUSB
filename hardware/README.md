# v0.102 — PCB 3D model refinement

See `docs/PCB_3D_MODELS_v0.102.md` at the project root. Earlier notes below.

# v0.101 — J2 3D STEP attached

Active PCB and connector library now reference the project-local approximate SNES STEP. See `docs/CONNECTOR_STEP_v0.101.md` (project root). Earlier notes below.

# Active hardware — v0.98

Promoted byte-for-byte from the v0.97 combined candidate that passed KiCad ERC, DRC and schematic parity. Open `SNEStoUSB.kicad_pro`; use `BOM_v0.98.csv` (identical to validated v0.96 BOM). Do not use the legacy draft files from `design-candidates/rollback-v0.89`. All local library paths are relative to this project. No Nintendo registration in this active project. The archived historical material is not cleared for public redistribution. Physical fit, voltage envelope, suspend current, USB impedance, VID/PID and fabrication remain open.
