# v0.84 — ABM3B land pattern candidate

2026-12-05. Selected engineering candidate ABM3B-16.000MHZ-12-B3Y-T; distributor lists active, 16 MHz fundamental, 12 pF CL, 50 ohm ESR, +/-25 ppm tolerance, +/-30 ppm stability, -20 to +70 C. Procurement and assembly approval pending. C6/C7 remain 18pF_TBD C0G/NP0 (assumed effective stray 3 pF).

Independent project-local rectangular pad pattern from Abracon Rev U p3: 1.8 x 1.2 mm, pitch 4.0 x 2.4 mm, 1/3 oscillator, 2/4 GND. Body 5 x 3.2 mm, courtyard 6.3 x 4.1 mm. Schematic footprint assignment and PCB updated consistently. No specific STEP model supplied; validate fit separately. Historical BOM unchanged; BOM_v0.84.csv updates Y1 only, other rows remain historical provisional data, not a released purchasing BOM.

Oscillator pad endpoints adjusted; C7 ground rerouted to existing stitching via (120.8209,112.6163). Three all-top routing orders unsuccessful with fixed neighbor tracks. Retained XTAL2 two vias and unrelated D- under-body trace. No component positions, other-net tracks, via records, ground zone definitions, project/rules, firmware or enclosure changed. Static conservative top copper screen minimum 0.214605 mm vs 0.200 required; screen excludes actual fill, silk, paste, courtyard, exact drill and KiCad checks. Ground coverage can change despite fixed USB tracks; require full Windows validation and capture.

Oscillator lengths: {"XTAL1": {"MCU_to_crystal_mm": 7.125314956530016, "crystal_to_cap_mm": 4.172531149068076, "total_by_layer_mm": {"F.Cu": 11.297846105598092, "B.Cu": 0.0}, "signal_vias": 0}, "XTAL2": {"MCU_to_crystal_mm": 7.695318381448165, "crystal_to_cap_mm": 3.623534186398684, "total_by_layer_mm": {"F.Cu": 6.216219653869993, "B.Cu": 5.102632913976856}, "signal_vias": 2}}. USB endpoint audit exactly unchanged. No fabrication approval. Verify startup, fuses, drive, frequency, actual fill and DRC/ERC; further layout optimization may require moving components.

Sources: https://abracon.com/Resonators/abm3b.pdf (Rev U p3 screenshot verified); https://www.digikey.com/en/products/detail/abracon-llc/ABM3B-16-000MHZ-12-B3Y-T/15909088 (listing, availability not guaranteed).
