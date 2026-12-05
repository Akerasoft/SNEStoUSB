# FreeCAD enclosure v0.15

Open SNEStoUSB_Enclosure.FCMacro in FreeCAD via Macro > Macros > Execute (or open and run the macro). It is designed to generate FCStd, STEP and two STL files in your home directory under SNEStoUSB_enclosure_output. Edit the parameter block before running to change dimensions. FreeCAD is not installed in the authoring environment; macro syntax checked only, no geometry generated or validated.

PCB outline (100,100) to (160,155); mounting holes (104,104), (156,104), (104,151), (156,151), from v0.14 board. Local enclosure PCB origin (2.5,2.5); hole centers (6.5,6.5), (58.5,6.5), (6.5,53.5), (58.5,53.5). KiCad +Y maps to enclosure front +Y. J2 origin (116.75,139); silk body extends to y153.25, leaving 1.75 mm to PCB edge. Front opening 41 x 15 mm provisional; plug reach and body height unknown. USB-C opening 12 x 7 mm provisional; exact placement unknown. PCB top at z7.6 mm. Lid underside z23 mm. Lid uses four M2 screws into wall bosses; PCB uses four M3 thread-forming screws into pilot holes. Bosses must be checked against actual PCB edge/component keepouts; no interference analysis performed.

Print base upright and lid flat, PETG, 0.2 mm layers, 3 perimeters as starting settings. Test pilot holes and connector cutouts on coupons. Verify board insertion, solder-tail clearance, connector access, screw lengths, lid fit, component heights and cable strain before printing final enclosure. Do not fabricate PCB based on this release.

### v0.18 — Enclosure branding
- MECH-004 (confirmed): include Akerasoft branding on the enclosure. Implemented centered recessed lid lettering, nominal 5 mm font size and 0.6 mm engraving depth; these are provisional design choices.
- FreeCAD macro uses an installed TrueType font (override with AKERASOFT_FONT). Python syntax checked; FreeCAD execution, solid validation, export and print legibility remain pending. Electronics and outer enclosure dimensions unchanged.
