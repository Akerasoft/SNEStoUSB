# Footprint integration gate — v0.24

| Reference | Candidate / requirement | Open verification |
|---|---|---|
| H1–H4 | MountingHole:MountingHole_3.2mm_M3 | Replace from installed library, retain coordinates (104,104), (156,104), (104,151), (156,151) mm; check enclosure clearance |
| J1 | GCT USB4105-GF-A | Manufacturer drawing, exact KiCad variant, pad mapping, shell and board edge |
| D1 | USBLC6-2SC6 / SOT-23-6 | ST pinout, land pattern, schematic net mapping |
| Y1 | 16 MHz, nominal 12 pF load | Select exact part, package, ESR and load capacitors |
| SW1/SW2 | Momentary reset/boot switches | Select exact part, actuator access, pad mapping |
| U1 | ATmega16U2-AU | Original datasheet package and pinout drawing; replace provisional footprint only after audit |

Run inventory-footprints.ps1 from Windows. Inventory hashes identify local library copies, not manufacturer verification. No footprint placement or routing is authorized by this checklist alone.
