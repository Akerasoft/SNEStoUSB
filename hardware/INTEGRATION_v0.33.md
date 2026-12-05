
## v0.33 — provisional remaining component integration
- Archived all three supplied footprints and inventory; SHA-256 matched all three.
- Y1 symbol now has pins 1 XTAL1, 3 XTAL2, 2/4 GND in schematic and Draft library. Added ground labels and wires.
- Assigned and inserted Y1 (126,130), SW1 (145,116), SW2 (145,125), all zero rotation; switches use non-boss variant. Positions provisional.
- Added BOM_v0.33.csv with candidate ordering codes; manufacturer qualification not completed.
- Existing USB-C clearance errors remain open; no rule changes.
- KiCad ERC/DRC, schematic-to-PCB consistency, crystal package compatibility (5032 versus exact ABM3B ordering code), oscillator suitability, switch fit and MCU pinout independent verification pending. Do not fabricate.
- Firmware and enclosure unchanged.
