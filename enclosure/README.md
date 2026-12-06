# v0.113 — ABS base fastener thread specification (2026-12-06)

The owner confirmed that the CNC-machined enclosure bottom/base material is ABS and approved the proposed conventional machine-screw thread specification. This is a manufacturing specification update only; no enclosure geometry, hole location, bore diameter, or generated STEP/STL file is changed.

- PCB mounting standoffs: 4 × M3 × 0.5 ISO metric coarse internal threads, target tolerance class 6H, using the existing 2.50 mm diameter tap-drill bores.
- Lid fastening bosses: 4 × M2 × 0.4 ISO metric coarse internal threads, target tolerance class 6H, using the existing 1.60 mm diameter tap-drill bores.
- Both sets are blind tapped holes in the ABS base. Do not tap the clearance holes in the PCB or lid. Do not break through the enclosure floor.
- The current macro geometry provides 4.00 mm effective cylindrical bore depth for M3 and 4.50 mm for M2. The boolean drill cutters extend 0.10 mm beyond the top faces for cleanup; this overrun is not additional thread engagement.
- Tap lead/chamfer and runout can reduce fully formed thread length. The manufacturer must confirm usable full-thread engagement, 6H feasibility in the specified ABS, tapping depth/process, and safe torque before machining. If the required thread depth cannot be achieved without breakthrough or compromising the bosses, stop and request review rather than changing geometry.
- Recommended screw type: A2 stainless ISO metric machine screws (not self-tapping/thread-forming). Exact screw lengths, head style and drive remain to be selected after the supplier confirms the mating stack-up and available thread engagement.

The synchronized current macro is `SNEStoUSB_Enclosure.FCMacro`; versioned source is `SNEStoUSB_Enclosure_v0.113.FCMacro`. It writes to `~/SNEStoUSB_enclosure_v0.113_output`. The macro comment/output-path update is not a geometry regeneration. Existing v0.112 STEP/STL exports remain the unchanged geometry baseline. FreeCAD execution and a physical fastener test have not been performed. Supplier confirmation is pending; no fabrication approval is implied.

# v0.112 — Owner-approved laser engraving change (2026-12-06)

The owner approved changing the small centered Akerasoft lid lettering from the previous 0.6 mm recessed cut (provisional CNC-style detail) to a nominal 0.1 mm laser engraving. Preserve the existing text, TrueType font selection, 5 mm nominal font size, centered XY position, lid outline, screw holes and all other enclosure geometry. With a 2.0 mm lid, nominal material beneath the engraving is 1.9 mm.

The current source macro `SNEStoUSB_Enclosure_v0.112.FCMacro` integrates the v0.110 D-shaped SNES opening and the approved 0.1 mm logo depth. It outputs a native FCStd, separate Base/Lid STEP and STL, PCB and SNES reference STEP, and enclosure assembly STEP to `~/SNEStoUSB_enclosure_v0.112_output`. The generic `SNEStoUSB_Enclosure.FCMacro` is kept synchronized with this current source.

Manufacturing files are in `enclosure/generated-v0.112/`. The updated Lid.step and Lid.stl were derived from the exact v0.111 verified lid geometry by retaining the original Akerasoft glyph contours and reducing the recess to 0.1 mm. `Akerasoft_logo_laser_reference.dxf` is a 2D outline reference in millimetres, located in the lid's global XY coordinates. Base.step, Base.stl and PCB_reference.step are byte-identical to v0.110; the SNES connector envelope is retained unchanged from the earlier macro-generated v0.107 reference because v0.110 did not duplicate that file. The new reference assembly retains 111 solids.

The FreeCAD macro was syntax-checked but not executed in FreeCAD in this environment. The native v0.111 FCStd remains preserved as the source baseline; run the v0.112 macro in FreeCAD to regenerate the native v0.112 FCStd. The delivered STEP/STL exports were independently re-imported and checked for valid solid topology and dimensions. This does not replace a supplier-side CAM/laser process review or a physical legibility sample. No fabrication approval is implied.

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
