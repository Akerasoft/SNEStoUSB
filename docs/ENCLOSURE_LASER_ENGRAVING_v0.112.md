# SNEStoUSB v0.129 — Enclosure lid laser engraving update

Date: 2026-12-06
Branch target: `feature/prerelease1`

## Owner-approved change

The owner approved changing the small centered Akerasoft lid lettering from the previous 0.6 mm recessed cut to a nominal 0.1 mm laser engraving. The manufacturer is not expected to modify the CAD; the project supplies revised manufacturing geometry.

## Preserved design intent

- Text/artwork: `Akerasoft`, using the existing generated glyph outlines
- Nominal font size: 5.0 mm
- Placement: centered on the 65 x 60 mm lid; center at X=32.5 mm, Y=30.0 mm
- Measured glyph bounds from existing CAD: X=16.4463..48.5537 mm, Y=27.4128..32.5872 mm
- New nominal engraving depth: 0.1 mm
- Lid thickness: 2.0 mm; nominal material remaining below engraving: 1.9 mm

## Geometry scope

Only the logo recess depth changes. The 65 x 60 x 25 mm enclosure, 2 mm walls/lid, four lid screw holes, base, D-shaped SNES opening, USB-C opening, PCB reference, connector envelope, and all electronics/firmware remain unchanged. The existing 0.5 mm nominal SNES flange clearance and 0.9 mm top rail remain subject to their prior physical checks.

## Deliverables

`enclosure/generated-v0.112/Lid.step` and `Lid.stl` are the updated lid files. `SNEStoUSB_Enclosure.step` is the base+lid assembly. `SNEStoUSB_Enclosure_reference.step` adds the 109-solid PCB reference and contains 111 solids. `Akerasoft_logo_laser_reference.dxf` is a separate 2D logo outline in millimetres and the lid's global XY coordinates. `Base.step`, `Base.stl` and `PCB_reference.step` are copied unchanged from v0.110. `SNES_connector_envelope.step` is retained from the earlier macro-generated v0.107 reference; its parameters are unchanged by this logo-only edit.

## Verification and limitations

- Original lid imported from the v0.110 generated export, which is byte-for-byte geometry-equivalent to the v0.111 verified FCStd lid.
- Existing logo pocket reconstructed as the difference between the source lid and the exact blank lid with the four original screw holes.
- The original logo contours were retained; only the lower 0.5 mm of the original 0.6 mm pocket was filled, leaving a 0.1 mm recess.
- Updated STEP re-imports as one valid solid; enclosure reference assembly re-imports as 111 solids.
- Lid dimensions remain 65 x 60 x 2 mm; screw holes are unchanged.
- FreeCAD is not installed in this execution environment. The updated FreeCAD macro passed Python syntax compilation but has not been executed in FreeCAD; native v0.111 FCStd is preserved unchanged. Run the new macro in FreeCAD to regenerate and inspect the native v0.112 document.
- Laser legibility, supplier toolpath, material response, surface finish and final sample remain unverified.

## Release status

This is a design-file update for supplier review, not fabrication authorization. Existing electrical, connector fit, stackup/impedance, sourcing and other manufacturing gates remain open.
