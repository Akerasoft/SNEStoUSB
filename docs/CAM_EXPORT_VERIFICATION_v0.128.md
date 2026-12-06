# v0.128 — Review-only CAM export evidence audit

Date: 2026-12-05 (PST). Status: REVIEW ONLY — NOT FOR FABRICATION.

## Provenance
Owner-uploaded REVIEW_ONLY.zip retained byte-for-byte under validation/v0.128. SHA-256: c099b8e9b40dfaac52f90ffef879fe1f0085b783bb46297c5a611a541bdc6d8c. Baseline remote master d70d200eeeb7a72bcd359057996ceb135b7c2bdb; local bundle tree adc42ef13ee6d1941b4f63dc422ef9d287b30fcf. The 2,393-file snapshot is the cumulative baseline. No remote writes or active design changes.

## Checks and findings
- Outer ZIP CRC and nested Gerber ZIP CRC pass. All 22 output SHA-256 entries and all 33 active hardware SHA-256 entries match. Exported PCB matches staged hash ef3faa3a3cdb329cd8218531e8faf61c7b6859234608078f87a6aee0d3ddbc1b. All 14 files in nested Gerber ZIP match their outer copies; BOM workbook is byte-identical to v0.127 workbook. Manifest excludes itself, nested ZIP and later workbook. Added staged history/session metadata is listed but not supplied independently; no evidence that those files affect the export.
- Owner log reports KiCad 10.0.8, seven commands all exit 0. ERC 0 errors/warnings; DRC 0 violations, unconnected pads and footprint errors; schematic parity 0 per log; ignored checks none. These are owner-supplied results, not an independent KiCad run.
- Active board format 20240108 upgraded to 20260206 in staged board. Parsed comparison: 26 footprints, 111 pads (type, shape, local position/angle modulo 360, size, drill, layers, net and roundrect ratio), 161 segments and 32 vias (geometry, layers, net) agree. Footprint names, layer and position/rotation agree. Two ground zone outlines and core clearance/fill settings agree; front 7 and back 1 filled polygons now present. Outline unchanged. Format metadata/defaults changed, including explicit island removal mode and tenting settings; full semantic equivalence not established. Keep upgraded board isolated.
- Nine expected Gerber layer identities present with M02 terminators; profile is a single closed rectangle (100,100)–(160,155) in PCB coordinates: 60 x 55 mm. Job size 60.05 x 55.05 includes 0.05 mm plot stroke, not a changed board outline. Job lists 2 layers, 1.6 mm nominal thickness, 0.035 mm copper and 1.51 mm dielectric; this is nominal exporter data, not manufacturer stackup/impedance approval.
- Round drills: 32 x 0.30 mm vias, 16 x 0.40 mm J1 pins, 6 x 1.00 mm J3 pins, 7 x 1.30 mm J2 pins, and 4 x 3.20 mm NPTH. All centres agree to 0.001 mm precision; two rounded via coordinates differ by 0.001 mm under Python rounding. Four plated 0.60 mm routed slots: two 1.40 mm and two 2.10 mm overall length including cutter diameter; centres agree with J1. Finished-hole/slot tolerances and plating process still need vendor confirmation.
- 19 top SMD placement entries match reference, value, package, X, inverted Y, angle modulo 360 and side. J1/J2/J3 through-hole and H1–H4 mechanical omitted as intended. 74 top paste flash centres exactly match source paste pad centres to 0.001 mm; bottom paste empty. IPC-D-356 contains 74 type 327, 65 type 317 and 4 type 367 records, plus 999 terminator. No independent CAM-derived electrical netlist comparison.

## Gate disposition
F01–F03 previous statuses retained. F04–F08 OPEN. F09 PASS_OWNER_REPORTS / FORMAT_REVIEW_PARTIAL: fresh parity/ERC/DRC pass reported on export copy; parsed geometry check passed, full format review pending. F10 PARTIAL_OFFLINE: layer identities, outline and drill geometry checked; visual copper/return paths, clearances, mask/paste aperture shapes, silkscreen and netlist-to-CAM validation pending. F11 PARTIAL_OFFLINE: SMD placement and top paste centres checked; assembly drawings, orientation against actual parts, stencil and approved BOM pending. F12 and P16 BLOCKED.

## Next milestone
Complete visual Gerber Viewer review, particularly front/back copper, USB return path, mask openings, silk/pin 1 and plated slots. Collect actual SNES connector/plug/printed-case measurements, PCBWay stackup/90-ohm impedance and slot response, and complete exact MPN sourcing including C6/C7. No firmware rebuild requested. No fabrication, programming, fuse/lock changes or firmware promotion authorized. Publication of new evidence requires separate decision; raw owner logs include local filesystem paths.

## Public prerelease candidate
For the public candidate, the original owner ZIP is retained separately, not in the Git tree. See validation/v0.128/PUBLIC_EVIDENCE.md for the redaction and manifest provenance. The original audit above describes the unredacted cumulative archive.
