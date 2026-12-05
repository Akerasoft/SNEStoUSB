# Hardware review v0.6

## USB protection
Candidate ST USBLC6-2SC6, pins 1/6 D+, 3/4 D-, 2 GND, 5 VBUS. Verify against https://www.st.com/resource/en/datasheet/usblc6-2.pdf before layout. Place adjacent to receptacle with short ground return; 22 ohm series resistors near MCU. Both receptacle orientations must work. Shield directly grounded in draft; review EMC.

## Clock
Select 16 MHz crystal rated for MCU oscillator, candidate CL=12 pF. For equal capacitors C=2(CL-Cstray); assuming 3 pF stray gives 18 pF each. This is an estimate, not a finalized part or measured value. Verify ESR, drive level, startup and frequency.

## Power and ISP
Review VCC, UVCC, AVCC, UCAP and ground against manufacturer datasheet. Confirm total VBUS capacitance/inrush and controller current, including suspend. ISP pin order 1 MISO, 2 VCC, 3 SCK, 4 MOSI, 5 RESET, 6 GND. Avoid simultaneous programmer and USB power unless isolated. Verify HWB/reset behavior and fuses; DFU bootloader not supplied.

## Release gate
Exact USB-C and SNES connector parts, crystal, independent MCU pin verification, KiCad import/ERC, and PCB DRC remain pending. Generic legacy symbols use passive pins and cannot provide meaningful full electrical ERC until corrected. No fabrication.
