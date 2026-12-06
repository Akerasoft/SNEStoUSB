# v0.68 USB routing assessment (2026-12-05)

## Validated baseline
v0.67 Windows reports: zero DRC violations, unconnected pads, footprint errors, ERC errors/warnings; no ignored checks; firmware build PASS. Reports archived in validation/v0.67. No hardware, firmware or rule changes in this assessment release.

## Actual board measurements
Sum of straight segment centerline lengths in the active v0.67 KiCad PCB, in mm. Via barrel lengths, pads, package and connector internals are excluded. Connector duplicate-pin branches are included in USB_DP/DM totals but excluded in the A-row path estimates below.

| Net | F.Cu | B.Cu | Total | Signal vias | Segments |
|---|---:|---:|---:|---:|---:|
| USB_DP | 23.139 | 1.595 | 24.734 | 0 | 7 |
| USB_DM | 10.856 | 10.596 | 21.453 | 2 | 10 |
| MCU_DP | 13.220 | 0 | 13.220 | 0 | 6 |
| MCU_DM | 2.200 | 5.163 | 7.363 | 2 | 3 |

MCU-side planar mismatch 5.857 mm. A-row connector through ESD and series resistors to MCU planar sums: D+ 36.359 mm, D- 27.221 mm, mismatch 9.138 mm (excluding 1.595 mm duplicate-pin branch on each net; excluding via barrels and resistor internal lengths). Four D- signal vias vs zero D+ signal vias. All measured signal tracks nominal 0.250 mm width. Single B.Cu GND zone; bottom signal tracks interrupt its copper, actual return current paths not verified.

## Optimization proposal, not implemented
1. Move R3/R4 into adjacent positions near U1 pins 29/30, with orientations supporting parallel escape and short resistor-to-MCU tracks. Evaluate impact on C1/C2/C4, their power/ground vias, and ESD placement before moving anything.
2. Prefer both data paths on F.Cu over continuous B.Cu ground; keep ESD near connector, short branches at the USB-C duplicated contacts, minimize transitions and stubs. If a layer transition is unavoidable, assess symmetric pair transitions and nearby ground stitching.
3. Reduce mismatch by shortening the longer path and aligning routes; do not add arbitrary meanders to compensate for asymmetric via delay. Compare complete paths and return reference, not merely total net copper.
4. Preserve 0.200 mm copper clearance, 0.250 mm hole clearance, 0.125 mm annular minimum and existing validated project rules. Obtain PCBWay dielectric thickness, Dk, finished copper, recommended 90-ohm geometry and cost before setting impedance dimensions. 90 ohms is a design target, not verified here.
5. Refill zones and run Windows validation after each geometry change. Check ground continuity, decoupling, ESD return and USB full-speed signal integrity on prototype. A clean DRC is not proof of impedance or electrical performance.

## Open gates
No candidate reroute has been implemented or verified. PCBWay stackup pending. GitHub publication deferred by user; unresolved connector library provenance remains a separate release gate. No fabrication approval.
