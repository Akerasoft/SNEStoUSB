# v0.77 — USB impedance and ground-reference review

Date: 2026-12-05. Documentation/tooling revision only. Validated electrical baseline: v0.75, preserved in v0.76 and v0.77. No fabrication approval.

## Evidence and findings

- Archived v0.75 Windows validation reports in validation/v0.75: all five gates pass; zero DRC violations, unconnected pads, footprint errors and compiler/linker diagnostics. No checks ignored. No new AVR or KiCad execution for v0.77.
- Active PCB: two copper layers, nominal 1.6 mm thickness; no explicit stackup in board setup. One B.Cu GND zone, 0.30 mm clearance, no saved filled polygons. No top ground zone. Actual filled reference plane cannot be verified from this source.
- All four USB nets use 0.25 mm tracks. The default netclass's differential width/gap are 0.20/0.25 mm; this is not evidence of actual pair geometry or impedance. No dedicated USB netclass assigned.
- v0.76 endpoint-connected audit: 0.561 mm MCU-side planar mismatch, 4.816 mm total planar mismatch for either connector orientation; two remaining USB_DM vias. Excludes via barrels and internal component paths.

| Net | F.Cu mm | B.Cu mm | F.Cu centerline near B.Cu non-GND copper/clearance (mm) | Same-layer opposite centerline within 1 mm (mm) |
|---|---:|---:|---:|---:|
| MCU_DM | 11.418 | 0.000 | 0.000 | 1.301 |
| MCU_DP | 10.857 | 0.000 | 0.000 | 1.789 |
| USB_DM | 10.856 | 10.596 | 5.457 | 1.994 |
| USB_DP | 25.234 | 1.595 | 1.173 | 0.674 |

Geometric sample step <= 0.025 mm. Projected centerline hits use bottom non-ground track/via radius plus nominal zone clearance. Pads, holes, actual filled geometry, thermals, islands, edges, mask and local rule interactions are omitted. Zero hits does not prove continuity. Same-layer 1 mm proximity is an arbitrary screening threshold, not a USB requirement, measurement of actual edge gap, or proof of parallel coupling. Bottom signals have no opposing top ground plane. Nearest GND via center distances are 4.575 mm and 3.997 mm for the two USB_DM vias; these are not return-path lengths or proof of grounding adequacy.

## Illustrative impedance sensitivity

Uniform edge-coupled microstrip approximation: Z0 = 87/sqrt(Er+1.41)*ln(5.98*h/(0.8*w+t)); Zdiff = 2*Z0*(1-0.48*exp(-0.96*s/h)). Units consistent in mm. For w=0.25 mm, t=0.035 mm, hypothetical s=0.20–0.25 mm, h=1.45–1.53 mm and Er=4.0–4.6, result 148.4–161.5 ohm. These assumptions are not vendor-approved; the actual route is nonuniform and partly on B.Cu. This first-order model omits solder mask, copper shape and local pours, discontinuities and return path geometry; it cannot establish actual impedance, compliance or a manufacturable 90-ohm geometry. USB is full-speed 12 Mbps, not high-speed 480 Mbps. Short traces are helpful but do not prove signal quality.

## Decision and verification gates

Retain standard two-layer 1.6 mm/1 oz design intent and all approved fabrication clearances pending manufacturer response. No change to copper, component placement, zone rules, board thickness or netclasses. Do not add arbitrary ground stitching vias where no top plane exists; assess top ground fill and return paths together with refilled geometry, ESD ground and signal routing. If 90-ohm uniform geometry cannot be made with this stackup, compare a local coplanar ground solution, a thinner board (requires mechanical approval), and a four-layer option (requires cost and mechanical review). Do not silently change board construction. No automatic release based on DRC alone.

1. Ask PCBWay for actual dielectric height/Dk at relevant frequency, finished copper, solder-mask assumptions, 90-ohm width/gap and tolerance/coupon verification, pricing for 2-layer and optional alternatives. Prior standard-line geometry approval is not impedance approval. See draft below.
2. Open a working copy of hardware/SNEStoUSB.kicad_pcb in KiCad PCB Editor, refill zones (B), inspect B.Cu under each top USB path, both D− transitions, copper island removal, D1 GND connection and J1 shield/ground. Save only the working copy; keep validated release unchanged. Run validate.ps1 on candidate after any changes; inspect actual Gerbers as well.
3. Compare achievable impedance geometry and return paths using manufacturer/field solver. Confirm mechanical impact and obtain approval before layer/thickness changes. Verify both USB-C orientations, enumeration, report behavior, cable/host variation and electrical performance on prototype. Licensing/VID/PID and fabrication gates remain open. GitHub publication deferred.

## Reproduce

From project root: `python .\tools\usb_routing_audit.py` and `python .\tools\usb_reference_screen.py`. Both use only the standard library. Local screen executed successfully; basic distance and numeric checks passed. Python 3.14-specific Windows execution not verified. Output archived in validation/v0.77/usb-reference-screen.json. Geometry screen is not DRC or an impedance solver.

## External engineering references

- PCBWay impedance control: https://www.pcbway.com/pcb_prototype/Impedance_Control.html
- TI LVDS Owner's Manual SNLA187 (first-order coupled microstrip formula): https://www.ti.com/lit/ug/snla187/snla187.pdf
- Silicon Labs AN0046 (full-speed design guidance): https://www.silabs.com/documents/public/application-notes/an0046-efm32-usb-hardware-design-guidelines.pdf
- Altium two-layer USB routing discussion: https://resources.altium.com/p/routing-requirements-usb-20-2-layer-pcb
