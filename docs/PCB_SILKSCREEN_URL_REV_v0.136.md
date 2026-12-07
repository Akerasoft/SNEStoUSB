# PCB silkscreen project URL and revision — v0.136

Date: 2026-12-07
Branch: `feature/prerelease1`
Toolchain: KiCad 10

## Added back-side silkscreen markings

The following markings are added to the PCB back silkscreen (`B.SilkS`), immediately below the existing copyright and CC BY 4.0 attribution:

| Marking | Position (mm) | Text size | Stroke |
|---|---:|---:|---:|
| `github.com/Akerasoft/SNEStoUSB` | (130, 134.2) | 0.8 × 0.8 mm | 0.12 mm |
| `PCB REV A` | (130, 135.6) | 0.8 × 0.8 mm | 0.12 mm |

Both markings are centered and mirrored for back-side readability, following the existing B.SilkS attribution convention.

## Revision meaning

`PCB REV A` identifies the physical PCB design revision. It is intentionally separate from the repository's cumulative project milestone numbering (for example, v0.136) and from firmware versions.

## Change scope

Only two `gr_text` objects on `B.SilkS` are added to `hardware/SNEStoUSB.kicad_pcb`. Existing copyright and CC BY 4.0 text are retained. Board outline, footprints, pads, nets, copper tracks, vias, zones, component placement, schematic, BOM, firmware and enclosure are unchanged.

## Source-level checks

- Confirmed the board outline is 60 × 55 mm, from (100,100) to (160,155) mm.
- Confirmed there are no footprint origins or pads in the immediate text placement area around x=130 mm, y=134.2–135.6 mm.
- Confirmed both new text objects use unique UUIDs and the existing mirrored B.SilkS convention.
- Confirmed PCB S-expression parentheses and quoted strings remain balanced.

KiCad 10 GUI inspection, DRC, silkscreen clearance review and Gerber plotting have not been run in this environment. Open the PCB in KiCad 10, inspect the back-side text at actual fabrication scale, run DRC, regenerate the Gerber package including B.SilkS, and obtain manufacturer review before production. No fabrication authorization is implied.
