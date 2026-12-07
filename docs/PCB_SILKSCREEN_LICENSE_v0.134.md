# SNEStoUSB PCB silkscreen license attribution — v0.134

Date: 2026-12-07
Branch: `feature/prerelease1`
Status: Source edit committed; KiCad 10 validation and updated Gerber review pending.

## Back-side silkscreen text

The existing copyright notice is retained. Two additional `B.SilkS` text objects are added immediately below it:

| Text | Position (mm) | Text size | Stroke |
|---|---:|---:|---:|
| `Licensed under CC BY 4.0` | (130, 131.4) | 0.8 × 0.8 mm | 0.12 mm |
| `creativecommons.org/licenses/by/4.0` | (130, 132.8) | 0.8 × 0.8 mm | 0.12 mm |

Both are centered and mirrored for the back side, matching the existing back-side copyright text convention. The PCB outline is 60 × 55 mm (x=100..160, y=100..155). The text is placed in the existing central back-side attribution area.

## Scope

Only two `gr_text` objects on `B.SilkS` are added to `hardware/SNEStoUSB.kicad_pcb`. Existing copyright, board outline, footprints, pads, nets, copper tracks, vias, zones and component placement are unchanged. No schematic, BOM, firmware or enclosure files are changed.

The PCB's project-owned hardware design remains under CC BY 4.0 as declared in `hardware/LICENSE.txt` and `COPYRIGHT.txt`. The repository is mixed-license; this marking does not relicense third-party material or firmware.

## Toolchain and verification

The owner-confirmed project toolchain is KiCad 10 and FreeCAD 26.3. FreeCAD is not involved in this PCB silkscreen edit.

This environment did not have KiCad installed, so the modified board has not been opened, DRC-checked or plotted here. The edit is a source-level addition using the board's existing KiCad text syntax and back-side mirroring convention.

## Required next actions

1. Open `hardware/SNEStoUSB.kicad_pro` and `hardware/SNEStoUSB.kicad_pcb` in KiCad 10.
2. Inspect the back-side silkscreen at actual manufacturing scale; confirm text is legible and clear of pads, holes and board edge.
3. Run DRC and resolve any new silkscreen clearance warnings.
4. Replot the Gerber package, including the updated `B.SilkS` layer. Drill files should remain unchanged unless KiCad identifies an unrelated source change.
5. Replace the previously submitted Gerber package with this revision and ask PCBWay to review the updated bottom-silkscreen preview before production.

The earlier PCBWay previews do not include this new license text. No production authorization is implied.
