# v0.10 routing preparation — NOT FOR FABRICATION

- Added an unfilled bottom copper GND zone outline to a copy of the electrical draft. No traces or vias added; no connectivity implied. Fill and inspect in KiCad after footprints are finalized.
- Routing plan lists every named net and its schematic endpoints. USB_DP/DM and MCU_DP/DM are separate pair sections on either side of R3/R4. Route together over continuous ground; keep ESD near J1 and series resistors near U1. Width/gap require fabricator stackup. Zone clearance 0.3 mm and edge inset 0.5 mm are provisional.
- Audit: CC1/CC2 have separate pull-downs; USB data nets each pass through a separate resistor; UCAP has its own capacitor; ISP mapping is internally consistent. This is a topology check only, not datasheet verification.
- Critical gate: independently verify every MCU package pin, especially USB and power pins, against Microchip drawing before routing. Verify J1 shield pad naming and D1 pinout against actual library and manufacturer drawings. J2 pin numbering and mechanical dimensions remain unknown. Y1 and switches still lack final footprints.
- KiCad CLI and AVR-GCC unavailable; no ERC, DRC, zone fill or target build performed. No Gerbers or HEX generated.
