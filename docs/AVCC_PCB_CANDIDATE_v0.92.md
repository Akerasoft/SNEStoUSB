# v0.92 AVCC PCB routing candidate

The v0.91 proposal passed ERC with no ignored checks; all five manifest hashes matched. FB1 is placed at (119,119.5) mm, 270 degrees, on F.Cu. C2 and C4 stay fixed. Separate AVCC_FILTERED connects FB1.2, U1.32 and C4.1. Remove two 5V segments and redirect the original feed to UVCC. C4 supply path remains 1.546417 mm. FB1.2 to U1.32 is 10.194011 mm planar. Add two 0.6/0.3 mm vias; 0.25 mm traces. Minimum static copper clearance 0.223144 mm, hole-to-hole clearance 1.608961 mm, nearest courtyard bounding-box gap 1.100000 mm, opposite-layer USB centerline to new copper 2.684273 mm. Nearest same-layer oscillator clearance 0.223144 mm. Actual KiCad DRC, filled geometry, ERC, parity and physical filter behavior pending.

Only a candidate, not active design. Active board and schematic are unchanged. Run validate-avcc-pcb.ps1 and compare coverage with v0.89. No fabrication approval.

Fiverr source files named by user: New_Library.kicad_sym and SNES_CONN.kicad_mod. Original bytes not available in current uploads or archives; do not claim license or compatibility or integrate until supplied.
