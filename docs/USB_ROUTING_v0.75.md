# v0.75 — MCU-side D− via reduction (2026-12-05)

Baseline v0.74 validated on Windows, all five summary checks PASS; archive reports.

Replaced MCU_DM R4.2 to U1.30 three segments and two vias with 11 0.25 mm F.Cu segments; no component placement changes. R4 and R3 remain separated. No other net geometry changed. The top-layer path uses the clearance corridor between C4/C2 pads and adjacent copper. Preliminary exact segment buffer versus conservative pad/track/via envelope screening, minimum 0.2149 mm (required 0.200 mm). Solder mask, exact pad geometry, zone refill, drill and complete design rules require KiCad confirmation. Removed 5.163 mm B.Cu signal path, potentially improving bottom-plane continuity; actual filled reference plane not evaluated.

| Metric | v0.74 | v0.75 candidate |
|---|---:|---:|
| MCU D+ | 10.857 mm | 10.857 mm |
| MCU D− | 7.363 mm | 11.418 mm |
| MCU mismatch | 3.494 mm | 0.561 mm |
| A-row D+ planar path | 36.091 mm | 36.091 mm |
| A-row D− planar path | 27.221 mm | 31.275 mm |
| Total planar mismatch | 8.871 mm | 4.816 mm |
| USB signal vias | 4 | 2 |

Planar centerline length excludes via barrels, duplicate connector branches and component internal paths. Not an impedance-matched or tightly coupled pair. No deliberate meanders; route follows available geometry, including the C4/C2 corridor. R4 relocation, upstream D− via reduction, common reference plane, impedance stackup and physical test remain open. No fabrication approval. Firmware, enclosure, schematic, libraries and rules unchanged. GitHub deferred.

Run validate.ps1 and retain v0.74 as validated rollback.
