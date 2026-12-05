
## v0.32 — Component qualification gate

- Windows v0.31 evidence archived: ERC 0 errors/0 warnings; DRC 4 hole-clearance errors, 56 unconnected pads, firmware PASS.
- GCT USB4105 drawing revision B: recommended locating holes 0.65 mm, layout tolerance ±0.05 mm. Source: https://www.mouser.com/catalog/specsheets/Global_Connector_Technology_usb4105.pdf . Existing nominal clearance 0.1944 mm remains below 0.25 mm; no exception or geometry change approved. Rigid-board fabricator approval required.
- Abracon ABM3B family drawing rev U: pins 1/3 crystal, 2/4 ground. Source: https://abracon.com/Resonators/abm3b.pdf . Exact ordering code and oscillator suitability remain pending; four-terminal schematic symbol required.
- Omron B3U-1000P remains provisional; manufacturer land pattern and terminal numbering not verified.
- Added Windows candidate footprint collection script; candidate files are evidence only, not approved footprints. No schematic, PCB, BOM, firmware or enclosure changes. MCU pinout independent verification remains open. Not fabrication ready.
