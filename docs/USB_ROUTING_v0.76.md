# v0.76 — USB routing feasibility and reproducible audit (2026-12-05)

## Decision
Retain the v0.75 PCB byte-for-byte. All five Windows validation checks passed; DRC/ERC, unconnected pads, footprint errors and compiler/linker diagnostics are zero. Archive the four original reports. v0.76 is a tooling/documentation revision, not a routing change.

## Searches performed
- Fixed placement, existing D+ and MCU-side routes: a 0.25 mm top-layer raster search with nominal 0.215 mm clearance found a 39.412 mm D1.4-to-R4.1 detour around J1. Rejected: the route is much longer than the existing 12.796 mm and may overlap retained same-net branches. It was never applied.
- Remove both upstream signal routes from the search model, preserve all other copper; search either polarity first at 0.25 and 0.20 mm widths with nominal 0.211 mm clearance and a guarded same-net connector branch. No pair was found within x=103–132 mm, y=102–126 mm at 0.0125 mm raster resolution. This is a bounded search, not proof that all layouts are infeasible.
- Independent D+ top-layer trial (0.25 mm) yielded 17.751 mm instead of 17.955 mm; rejected as a marginal length-only benefit with no via reduction, and no verified signal integrity benefit.
- No copper, component, zone, rules, schematic, firmware or enclosure changes. No via-free candidate adopted. Retain two upstream D− vias until a coordinated placement/return-path review can justify a better layout.

## Reproducible audit
Run `python tools/usb_routing_audit.py` from the extracted SNEStoUSB directory (Python 3, standard library only). It reports both connector orientations, the separate trace legs, per-layer net lengths and via counts. The endpoint graph is not a geometric connectivity or DRC engine. It assumes track endpoints/pad centers coincide, does not infer copper overlaps or zone connections, and excludes barrel/component lengths. It does not calculate impedance, pair coupling or return-path continuity.

Verified against v0.74 and v0.75 PCB files; a deliberately removed mandatory MCU_DM segment caused the audit to fail. See `validation/v0.75/usb-routing-audit.json` for full-precision measurements from the validated v0.75 board.

## Next gate
Obtain PCBWay stackup and review impedance/return paths together with coordinated D1/R3/R4 placement. Review enclosure and licensing separately. No fabrication approval; GitHub publication deferred.
