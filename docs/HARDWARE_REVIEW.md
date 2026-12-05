# Hardware draft 0.2
Open hardware/SNEStoUSB.sch in KiCad and save as modern .kicad_sch. Keep the cache library beside it. Draft uses generic pin-block symbols with passive electrical types, so ERC cannot establish electrical correctness. Replace with standard symbols and assign verified footprints. KiCad is unavailable in the generation environment; opening, ERC and DRC have not been tested.

- HWB is PD7 pin 13; PB0 pin 14 is unused. HWB and RESET have pull-ups and switches to ground. DFU requires appropriate bootloader and fuses.
- USB-C receptacle pinout is generic; confirm actual part and shield pad mapping. Add low-capacitance USB ESD protection before layout. Check VBUS inrush and total controller current, including USB suspend behavior.
- Place 22 ohm series resistors near MCU, 1 uF UCAP near pin 27, and three 100 nF capacitors near supply pins. Keep crystal short; 18 pF is provisional, calculate from selected crystal load and parasitics.
- SNES socket numbering is provisional; verify mating-face orientation and continuity before assigning footprint.
- ISP header uses standard AVR pin order. Avoid simultaneous programmer and USB power unless programmer supports target sensing without driving power.
- Use continuous ground plane and short USB differential routing; confirm stackup for 90 ohm differential impedance.
- Source: https://ww1.microchip.com/downloads/en/DeviceDoc/doc7799.pdf (pinout and USB application circuits).

Do not fabricate this draft. Next: select exact connectors, migrate schematic, replace generic symbols, add protection, and run ERC.
