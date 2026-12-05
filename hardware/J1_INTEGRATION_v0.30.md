
## v0.30 — J1 provisional integration
- Archived Windows v0.29 reports: ERC PASS, firmware PASS, DRC FAIL (42 unconnected pads, zero layout violations and footprint errors).
- Installed supplied USB4105 footprint on F.Cu at (103.675,120) mm, -90 degrees; nominal mating face x=100, enclosure opening center y=22.5 relative to enclosure.
- Assigned 18 electrical pads (including four SH pads); A8/B8 and two locating holes have no net. Duplicate power/ground contacts share their intended nets.
- Retained D1 at (112,119) pending clearance and USB routing review. No routing or firmware changes.
- Static text transformation only; KiCad parsing, rotation, clearances, schematic parity and physical fit require Windows validation. Manufacturer MCU pinout remains a release gate: earlier audit is not independently reverified here. Do not fabricate.
