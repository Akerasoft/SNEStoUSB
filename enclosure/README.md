# v0.110 — Rounded SNES enclosure opening (2026-12-05)

User screenshot confirmed the previous rectangular opening left exposed corners around the asymmetric SNES flange. The uploaded v0.109 FreeCAD document was opened at the BREP level: Base and Lid each one valid solid, PCB reference 109 valid solids, envelope one valid solid. The new opening is D-shaped, flat on the pin 1–4 side, semicircular on the pin 5–7 (+X) side. The outer flange is 44 x 14 mm, nominal offset 0.5 mm on each side gives a 45 x 15 mm cutout with 7.5 mm curved radius, x=11.5..56.5, z=7.1..22.1. Front face y=60 mm remains flush. Case 65 x 60 x 25 mm, wall 2 mm, USB-C opening, PCB, lid, mounting positions unchanged. The new base restores 272.6854 mm³ of wall material with no removed existing material; 0.9 mm top rail needs physical print-strength/assembly check. Nominal full PCB, envelope, lid, base and D-gauge intersection volumes are zero; an oversized D-shaped control collides (115.3473 mm³). USB gauge still clears. STEP exports reimport as valid 111 assembly solids, both STL meshes watertight. Existing rectangular gauge from v0.109 is superseded by the D-shaped gauge; real plugs and dimensions still unverified. The base and lid STL and assembly STEP are derived from the user's uploaded FreeCAD geometry; lid STL exactly matches v0.109. Actual FreeCAD unavailable locally; both macros syntax checked but not executed. Use updated main macro to regenerate with verified v0.109 positioned reference, or open the user's original v0.109 FCStd and execute Patch_Rounded_Opening_v0.110.FCMacro to save a revised native FCStd. Output ~/SNEStoUSB_enclosure_v0.110_output. Pre-generated files are in enclosure/generated-v0.110. Source document and screenshot archived under validation/v0.110. All active hardware and firmware bytes remain unchanged. Validated electrical baseline v0.108 remains current; no fabrication approval; GitHub deferred. Physical measurements, plug insertion and tolerance, rail strength, USB power/suspend/impedance and other manufacturing gates remain open.

Historical notes follow.

# v0.109 — Verified populated PCB reference

Current active PCB is validated v0.108; use `enclosure/generated-v0.109` (from project root) and see `docs/VERIFIED_ENCLOSURE_v0.109.md`. Historical notes follow. Nominal CAD passes; physical fit, FreeCAD execution and manufacturing gates remain open.

# v0.108 — Flush SNES connector candidate

J2 moved outward 4.5 mm; use enclosure/generated-v0.108. See docs/FLUSH_SNES_CONNECTOR_v0.108.md. Fresh KiCad validation and physical fit pending.

# v0.107 — H4 mounting clearance candidate

See `docs/MECHANICAL_INTEGRATION_v0.107.md`. H4 moved 6 mm toward board center; use generated-v0.107 enclosure. Fresh Windows validation pending.

# v0.106 — Wider curved SNES groove

See `docs/CONNECTOR_CURVED_GROOVE_v0.106.md`. Provisional 48 mm enclosure opening; generated-v0.106; H4 courtyard conflict open.

# v0.103 — Wider SNES connector

See `docs/CONNECTOR_WIDTH_v0.103.md` at project root. Current enclosure macro exports to `~/SNEStoUSB_enclosure_v0.103_output`; generated files in `enclosure/generated-v0.103`.

# v0.100 — Corrected SNES connector reference

Single rounded end; see `docs/ENCLOSURE_PROFILE_v0.100.md` in project root. Updated macro exports to `~/SNEStoUSB_enclosure_v0.100_output`. New reference STEP files in `enclosure/generated-v0.100/`; base and lid unchanged. Historical notes below.

# FreeCAD enclosure v0.99 — provisional

Open `SNEStoUSB_Enclosure.FCMacro` via Macro > Macros > Execute. Generated files go to `~/SNEStoUSB_enclosure_v0.99_output` (separate from earlier output). The macro includes a simplified SNES reference envelope. The original macro is retained as `SNEStoUSB_Enclosure_v0.98.FCMacro`. FreeCAD execution of the revised macro has not been verified locally.

`generated-v0.99/` contains pre-generated STEP and STL files derived from the user's actual FreeCAD BREP. Print-test `Base.stl` and `Lid.stl` only; the lid is flat at z=0. Inspect `SNEStoUSB_Enclosure_reference.step` as a reference assembly, not a print model. All dimensions in mm. See `../docs/ENCLOSURE_MECHANICAL_v0.99.md` and `../validation/v0.99/mechanical-audit.json` for assumptions, checks, and unresolved fit requirements. Not fabrication-approved.

---

## Historical enclosure notes

# FreeCAD enclosure v0.15

Open SNEStoUSB_Enclosure.FCMacro in FreeCAD via Macro > Macros > Execute (or open and run the macro). It is designed to generate FCStd, STEP and two STL files in your home directory under SNEStoUSB_enclosure_output. Edit the parameter block before running to change dimensions. FreeCAD is not installed in the authoring environment; macro syntax checked only, no geometry generated or validated.

PCB outline (100,100) to (160,155); mounting holes (104,104), (156,104), (104,151), (156,151), from v0.14 board. Local enclosure PCB origin (2.5,2.5); hole centers (6.5,6.5), (58.5,6.5), (6.5,53.5), (58.5,53.5). KiCad +Y maps to enclosure front +Y. J2 origin (116.75,139); silk body extends to y153.25, leaving 1.75 mm to PCB edge. Front opening 41 x 15 mm provisional; plug reach and body height unknown. USB-C opening 12 x 7 mm provisional; exact placement unknown. PCB top at z7.6 mm. Lid underside z23 mm. Lid uses four M2 screws into wall bosses; PCB uses four M3 thread-forming screws into pilot holes. Bosses must be checked against actual PCB edge/component keepouts; no interference analysis performed.

Print base upright and lid flat, PETG, 0.2 mm layers, 3 perimeters as starting settings. Test pilot holes and connector cutouts on coupons. Verify board insertion, solder-tail clearance, connector access, screw lengths, lid fit, component heights and cable strain before printing final enclosure. Do not fabricate PCB based on this release.

### v0.18 — Enclosure branding
- MECH-004 (confirmed): include Akerasoft branding on the enclosure. Implemented centered recessed lid lettering, nominal 5 mm font size and 0.6 mm engraving depth; these are provisional design choices.
- FreeCAD macro uses an installed TrueType font (override with AKERASOFT_FONT). Python syntax checked; FreeCAD execution, solid validation, export and print legibility remain pending. Electronics and outer enclosure dimensions unchanged.
