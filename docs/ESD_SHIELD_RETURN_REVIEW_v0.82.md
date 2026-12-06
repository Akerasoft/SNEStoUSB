# v0.82 — ESD and USB shield return-path review

Date: 2026-12-05. Documentation and tooling revision; retain the validated v0.81 board and rules. Not fabrication approved.

## Baseline evidence
All eight v0.81 uploads preserved under validation/v0.81. Standard and filled DRC zero violations, unconnected pads and footprint errors; ERC zero errors/warnings; firmware zero diagnostics and successful build. Source PCB/project/rules SHA-256 and filled board hash verified against capture manifest; independently reran ground_fill_audit.py and matched JSON. MCU-side projected ground coverage 100%; upstream D− 13.553/21.453 mm (63.17%); two added stitching vias 128/128 samples.

## D1 USBLC6-2SC6
Pad 2 GND at (110.8625,119.0) connects directly by 1.10 mm, 0.25 mm F.Cu track to existing GND via at (109.7625,119.0), 0.60 mm diameter/0.30 mm drill. Mid-annulus zone polygon samples: F.Cu 30/32, B.Cu 32/32. D1 ground pad and via center are not equivalent to an ESD transient model. Existing short direct path retained. Exploratory 0.1 mm grid within 2.5 mm of D1.2, conservative all-copper rectangles/tracks/vias, clearance >=0.25 mm, hole gap >=0.30 mm, estimated silk gap >=0.25 mm, prior fill circle samples at 0.225 and 0.35 mm radii: 119 candidate locations, nearest 1.844 mm from pad center. No demonstrated advantage over existing direct path; no new via adopted. Search is not exhaustive or DRC.

## J1 USB-C shield and ground
Four signal-ground PTH pads and four plated shield slots all on GND. Existing front-pour exclusions for A1 and the two SH pads at x=105.12 mm intentionally retained to preserve prior thermal solution. New audit uses 64 samples per contour on mid-annulus (between copper and drill boundary) and 0.05 mm outside pad perimeter, including oval slots and board rotation. Counts below are saved fill polygon inclusion, not thermal spoke counts or proof of connectivity.

| Pad | center (mm) | mid-annulus F/B | outer contour F/B |
|---|---|---|---|
| A1 | 106.100, 117.025 | 0/36 | 0/24 |
| A12 | 106.100, 122.975 | 48/48 | 32/32 |
| B1 | 104.750, 122.975 | 36/48 | 24/32 |
| B12 | 104.750, 117.025 | 24/48 | 16/32 |
| SH | 105.120, 115.675 | 0/12 | 0/9 |
| SH | 101.740, 115.675 | 15/15 | 12/12 |
| SH | 105.120, 124.325 | 0/12 | 0/9 |
| SH | 101.740, 124.325 | 15/15 | 12/12 |

All eight have nonzero bottom-layer mid-annulus and outer-contour sampled fill; three front exclusions have zero top samples as intended. Filled DRC supports rule compliance/connectivity but no ESD immunity or low-inductance proof. Retain rules; do not increase soldering heat load without assembly review. Shield is tied to board GND, not a separate chassis net; physical enclosure/shield design and ESD testing remain required.

## Repeatable audit
From project root, run `python .\tools\esd_return_audit.py .\validation\v0.81\filled\SNEStoUSB.kicad_pcb`. Standard library only. Four geometry unit tests pass; unfilled board rejected; actual uploaded board processed. Run `python -m unittest discover -s tools -p test_esd_return_audit.py` to repeat tests. Saved polygon sampling excludes other copper features and cannot infer transient current paths or thermal quality; inspect both layers, crystal/load-cap geometry and actual hardware later. No design, schematic, firmware, enclosure, manufacturing constraints or GitHub changes. No need to repeat unchanged-design validation. Next: crystal layout and load-capacitor review; stackup/impedance, manufacturing, mechanical, VID/PID, licensing, prototype and physical tests remain open.
