# v0.73 — Incremental USB D+ routing optimization

Baseline: v0.72, validated on Windows; all five validation gates passed.

R3 moved from (119, 107) to (121.5, 107) mm without rotation. R4 and all other components remain unchanged. Replaced 9 top-layer segments with 10 top-layer segments, maintaining both D+ net endpoints. No vias added or removed. R3 courtyard remains 3.00 x 1.50 mm; nearest screened courtyard gap 0.50 mm (C4).

| Metric | v0.72 | v0.73 candidate |
|---|---:|---:|
| D1.6 to R3.1 | 15.859 mm | 17.955 mm |
| R3.2 to U1.29 | 13.220 mm | 10.857 mm |
| R4.2 to U1.30 | 7.363 mm | 7.363 mm |
| MCU-side mismatch | 5.857 mm | 3.494 mm |
| D+ planar path | 36.359 mm | 36.091 mm |
| D- planar path | 27.221 mm | 27.221 mm |
| Total planar mismatch | 9.138 mm | 8.871 mm |
| USB signal vias | 4 | 4 |

Lengths are planar centerline measurements, excluding USB-C duplicate contact branches, via barrels and internal component paths. Preliminary conservative pad/track/via obstacle screening: minimum new copper clearance USB_DP 0.2400 mm, MCU_DP 0.2155 mm. This is not KiCad DRC or a filled-plane return-path verification. Same-layer D- routing attempts at original positions failed; no claim of completed differential pairing or impedance optimization. R4 placement and D- via reduction remain open; do not introduce meanders solely to match paths until return path and geometry are reviewed. PCBWay stackup pending; no fabrication approval.

Firmware, schematic, rules, enclosure, and libraries unchanged. GitHub deferred. Run validate.ps1 on Windows and return ERC, DRC, summary and firmware build log.
