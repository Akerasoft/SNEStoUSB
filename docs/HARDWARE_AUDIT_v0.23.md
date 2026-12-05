# v0.23 hardware audit

- Compared MCU pin assignments with Microchip datasheet 7799E Figure 1-1 (https://ww1.microchip.com/downloads/en/DeviceDoc/doc7799.pdf). SNES PD0/1/2 pins 6/7/8, HWB pin 13, ISP pins 15/16/17, reset pin 24, USB and supply pins 27–32 agree. Indexed mirrors contain inconsistent OCR; original drawing review remains required before fabrication.
- Static check: all 32 U1 PCB pad nets match PIN_NET_MAP_v0.9.csv. Firmware GPIO definitions agree. This does not verify schematic connectivity or land pattern dimensions.
- Added minimal KiCad project JSON and symbol library table version 7; validation now runs KiCad from hardware directory. Windows retest required.
- Moved R4 and J3 reference text away from reported overlaps. DRC retest required.
- Missing PCB footprints: D1, J1, SW1, SW2, Y1. J1, Y1, SW1, SW2 lack schematic footprint assignments; D1 has SOT-23-6 assignment but is absent from PCB. Exact part land patterns must be verified before placement.
- Mounting hole mismatches and provisional footprints remain open. No copper, firmware or enclosure changes. KiCad CLI unavailable here; ERC/DRC not rerun. Not fabrication-ready.
