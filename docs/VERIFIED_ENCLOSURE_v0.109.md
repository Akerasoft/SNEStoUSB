# v0.109 — Verified populated PCB enclosure integration (2026-12-05)

## Status and change
v0.108 is the validated active electrical baseline: Windows summary 5/5 PASS; both standard and filled KiCad DRC zero violations, zero unconnected pads, zero footprint errors, no ignored checks; ERC zero, schematic parity enabled in validate.ps1; AVR-GCC 15.1.0 strict build zero diagnostics, flash 4304 bytes/static SRAM 50 bytes. Archived all ten electrical uploads and canonical raw KiCad STEP under validation/v0.108/windows-20261205-213327. The two uploaded STEP copies are byte-identical. All four capture file hashes and all three independent engineering audit JSON comparisons match. USB projected ground coverage MCU DP/DM 100%, upstream DP 90.1463%, DM 63.6388%; all 256 via samples; C4 AVCC path 1.546417 mm. These are geometric screens only. No hardware, firmware, base or lid changes. GitHub deferred.

## Mechanical integration
Use the actual v0.108 STEP export, not the translated v0.107 approximation. Align the export by the established mirror-XZ/translation (-97.5,-97.5,6.005) mm coordinate mapping; no component or bore edits. Original STEP preserved; positioned reference groups colors rather than retaining exact imported material assignments. 109 PCB solids, 111 including enclosure, all valid on reimport. J2 face Y=60 mm equals case outer wall, USB shell 0.010 mm proud, J2 overhang 2.5 mm, lid gap 1.4 mm, solder terminal floor gap 2.6 mm. All seven drill probe cylinders (1.2 mm diameter) clear the board. Zero detected base/lid, J2-to-substrate/other-component, and nominal four 6.4 mm screw-head/driver intersections above 1e-6 mm³. Export substrate 1.51 mm vs nominal 1.6 mm; prior mounting-plane alignment retained. The rectangular 44 x 14 mm SNES gauge and centered 10 x 5 mm USB gauge clear the enclosure alone across each opening and 5 mm outward. Oversized 49 x 17 and 13 x 8 gauges collide as positive controls. These gauges are chosen screening dimensions, NOT plug CAD, and do not test actual contacts, insertion depth, retention or cable overmold. No fabrication approval.

## FreeCAD
Open enclosure/generated-v0.109/SNEStoUSB_Enclosure_reference.step directly for the pre-generated assembly, or run enclosure/SNEStoUSB_Enclosure.FCMacro to generate editable FCStd, STEP and STL. The macro reads the packaged positioned PCB_reference.step, checks its hash and solid count, and performs interference checks. If the macro is run from another directory, in FreeCAD's Python console set `import os; os.environ['SNESTOUSB_PCB_STEP'] = r'C:\path\to\SNEStoUSB\enclosure\generated-v0.109\PCB_reference.step'` using the actual extracted path. Do not substitute the raw KiCad export. Output ~/SNEStoUSB_enclosure_v0.109_output. Macro syntax checked; actual FreeCAD runtime execution remains pending. Pre-generated Base.stl and Lid.stl remain unchanged. Do not print the reference assembly.

## Manufacturing readiness gates (not approval)
| Gate | Status | Evidence/action |
|---|---|---|
| Electrical DRC/ERC/parity/build | PASS for v0.108 source | Archived reports and hashes; rerun on changed hardware or firmware |
| Flush connector nominal CAD | PASS | Fresh export and nominal intersection/gauge screens |
| Physical socket fit and pinout | OPEN | Measure actual AliExpress connector width/height/depth, pin pitch/diameter, pin row to mating face, mating profile and continuity (especially pin 1 and 7); confirm 1.3 mm plated drill finished size and tolerance |
| Mechanical enclosure | OPEN | Run FreeCAD macro, print fit test; verify both plugs and cables, mounting screws, lid bosses, insertion forces, solder protrusions and clearances with actual parts |
| VBUS margin | OPEN | Verify 16 MHz supply range, voltage drop/cable worst case, BOD, effective decoupling and inrush |
| USB suspend | OPEN | Design/measure compliant suspend behavior including connected SNES controller |
| USB signal integrity | OPEN | Obtain actual PCBWay stackup and differential geometry/impedance decision; electrical compliance not demonstrated by ground projection |
| Component sourcing | OPEN | Verify exact BOM availability, crystal/load/startup, UCAP and ESD, ferrite and connector dimensions |
| Programming & USB identity | OPEN | Verify ISP/fuses and DFU if required, authorization for VID/PID, Windows HID and full controller operation |
| Fabrication outputs | NOT RELEASED | After design gates, generate and inspect Gerbers (F/B Cu, mask, silk, Edge.Cuts, paste if assembled), plated/nonplated drills and slots, BOM and placement; confirm stackup, board dimensions, drill tolerances and orientation with PCBWay. No manufacturing order yet. |
| Prototype test | OPEN | Bring-up, power/USB both orientations, enumeration, controller controls, suspend/resume, thermal/mechanical checks |
| Publication | DEFERRED | Legacy Nintendo-derived historical materials retain original restrictions; do not publish cumulative archive unreviewed; GitHub deferred |

Next milestone: physical fit measurements and FreeCAD execution; resolve supply/suspend and fabrication gates before releasing manufacturing files. Preserve the validated active board until a justified design change is made.
