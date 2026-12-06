# v0.59 — USB local routing and placement evaluation (2026-12-05)

Baseline: v0.58, electrically identical to validated v0.57; 10 missing connections.

## Placement evaluation
Screened horizontal 0603 resistor positions on a 0.25 mm grid, with adjacent pairs at 2 mm vertical separation and approximate copper/body envelopes. 1,318 individual candidate centers passed the initial model filter. The best ranked pair under the heuristic (direct lengths plus 5 mm penalty per foreign-net obstruction) was R3 (116.5,108.75), R4 (116.5,106.75), but still had obstructions on all four direct paths and increased combined direct length from 41.452 to 45.790 mm. No placement change adopted. This limited search does not establish impossibility of alternative orientation or local decoupling reorganization.

## Power corridor evaluation
Two existing parallel VBUS tracks cross the direct J1 duplicate-data escape corridor (UUIDs 16ee7559-ef6d-40db-90bd-03a97d98b1d9 and 25882d65-96b5-49d8-a3a1-c63f9c2b64d3). D1.3-to-D1.4 direct route crosses existing 5V segment c316c9fe-9597-466f-9095-aa66af1d4295. No power tracks removed or rerouted; moving these requires coordinated supply connectivity and return-path checks.

## Provisional local USB connections
- USB_DP D1.1 to D1.6: 2.275 mm, approximate minimum copper clearance 0.525 mm.
- USB_DM J1.A7 to D1.3: 4.786 mm, approximate minimum copper clearance 0.396 mm.

These isolated short routes use the existing 0.25 mm default width, not impedance-qualified dimensions. They are provisional and may be rerouted as part of the final paired routing. Approximate copper screening is not KiCad DRC; exact drilled-hole clearance, ESD pinout/flow-through suitability, differential geometry, return path and electrical performance remain unverified. No changes to footprint placement, power, schematic, firmware or design rules. Zone refill retained. Not fabrication ready.
