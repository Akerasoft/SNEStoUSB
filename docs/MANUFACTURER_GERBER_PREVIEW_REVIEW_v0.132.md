# SNEStoUSB v0.132 — Manufacturer Gerber preview review

Date: 2026-12-06 (PST)
Status: REVIEW ONLY — NOT FOR FABRICATION

## Evidence

The owner supplied two 453 x 415 pixel images, identifying them as manufacturer confirmation of the Gerber files. No independent supplier transmission or original Gerber identity was verified. The image filenames and SHA-256 hashes are recorded in `validation/v0.132/preview-sha256.json`. The original binary images are prepared in a separate two-file Git patch and are pending upload at this documentation checkpoint.

## Visual review against the v0.128 CAM record

| Top view | Bottom view |
|---|---|
| Rectangular outline and four mounting holes; relocated H4 on the right, above H3 | Corresponding mirrored mounting hole locations |
| Seven J2 pads; visible pin 1 mark and asymmetric connector outline | Corresponding row of seven J2 pads |
| J1 USB-C footprint on left | Corresponding J1 area on right; shell slots visible |
| Six J3 ISP pads, U1 footprint, SW1/SW2 and passive/component markings visible | Corresponding mirrored J3 pads and visible routing |
| General component layout appears consistent | Centered Akerasoft 2026 copyright visible |

No obvious discrepancy is visible at the supplied resolution. This is a coarse composite-preview review, not an independent Gerber render or full layer-by-layer validation. Images do not prove the exact Gerber revision, connectivity, impedance, clearances, solder-mask/paste tolerances, finished plated holes or slots. No written approval of these technical parameters was supplied.

## Gate disposition

F10 advances from PARTIAL_OFFLINE to PARTIAL_MANUFACTURER_PREVIEW_REVIEWED. F11 remains partial. F04–F08 remain open; F12 and P16 remain blocked. Historical v0.128 evidence and gate file are preserved; the current gate snapshot is `validation/v0.132/fabrication-gates.csv`.

No PCB, firmware, BOM or enclosure geometry changes. The separate ABS tapping and laser engraving confirmation gates remain open; these PCB images do not satisfy them.

## Next action

Confirm the manufacturer reviewed the exact submitted Gerber package and obtain fabrication stackup, 90-ohm USB differential impedance assessment, finished hole and plated slot tolerances. Complete independent full-layer and electrical CAM verification, assembly orientation/BOM and physical fit requirements before fabrication approval.
