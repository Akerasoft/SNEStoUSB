# Mechanical draft v0.7 — NOT FOR FABRICATION

Board outline 60 x 40 mm; origin (100,100) mm in KiCad. Four 3.2 mm NPTH holes at local (4,4), (56,4), (4,36), (56,36). Reserve 3.5 mm radius around holes for hardware; verify actual screw heads and enclosure. All dimensions provisional.

Placement plan: USB-C centered on left edge, ESD immediately inward, series resistors near MCU, MCU near center, crystal and capacitors adjacent to MCU, ISP accessible from top, SNES socket at right edge subject to measured geometry. No electrical footprints placed and no routing performed. Bottom ground plane planned; avoid splits beneath USB. Obtain fabricator stackup and calculate 90 ohm differential geometry before routing.

J1 candidate GCT USB4105-GF-A; verify drawing, pin mapping, shell tabs and library footprint before assignment. J2 user-selected AliExpress item 2251832647647315: measure body, pin centers, drill diameters, mounting tabs, mating face and board edge offset; continuity-check signal mapping. Do not infer dimensions from photographs alone. Resize board as needed.

Open mechanical draft in KiCad, verify outline and holes, then import verified schematic and run ERC/DRC. This file has not been opened in KiCad.
