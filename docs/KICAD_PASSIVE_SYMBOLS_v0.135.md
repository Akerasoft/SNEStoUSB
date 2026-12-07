# SNEStoUSB KiCad passive symbols update — v0.135

Date: 2026-12-07
Toolchain: KiCad 10
Branch: `feature/prerelease1`

## Change

Replaced all 6 custom resistor placeholder symbols (R1–R6) with the standard KiCad `Device:R_US` US-style zig-zag resistor symbol, and all 7 custom capacitor placeholder symbols (C1–C7) with the standard KiCad `Device:C` unpolarized capacitor symbol.

All symbols are placed horizontally so pin 1 is on the left and pin 2 is on the right. The schematic now uses standard opposing terminals rather than the former custom two-pins-on-one-side rectangular placeholders.

## Electrical mapping preserved

The existing pin 1 and pin 2 net-label assignments are preserved exactly:

| Ref | Value | Pin 1 net (left) | Pin 2 net (right) |
|---|---|---|---|
| R1 | 5.1k | CC1 | GND |
| R2 | 5.1k | CC2 | GND |
| R3 | 22R | USB_DP | MCU_DP |
| R4 | 22R | USB_DM | MCU_DM |
| R5 | 10k | RESET | 5V |
| R6 | 10k | HWB | 5V |
| C1 | 1uF | UCAP | GND |
| C2 | 100nF | 5V | GND |
| C3 | 100nF | 5V | GND |
| C4 | 100nF | AVCC_FILTERED | GND |
| C5 | 4.7uF | 5V | GND |
| C6 | 18pF_TBD | XTAL1 | GND |
| C7 | 18pF_TBD | XTAL2 | GND |

## Preserved data

- Reference designators and component values.
- Existing 0603 resistor and capacitor footprint assignments.
- Existing component UUIDs and project instance references.
- All pin numbers and the original pin 1/pin 2 net-label mapping.
- Other schematic symbols, including the ferrite bead and all connector/IC symbols.
- PCB layout, schematic net names, BOM and enclosure data are not changed by this edit.

## Layout adjustment

The 13 passive symbols were rotated to horizontal orientation. Each existing two-net label pair was repositioned so pin 1 connects to the left terminal and pin 2 to the right terminal. The wires were redrawn to the standard symbol pin locations; labels and their UUIDs were retained.

Reference/value fields were moved closer to the smaller standard symbol bodies. Hidden footprint and datasheet fields remain hidden.

## Validation

Source-level checks passed:
- 6 resistor instances now reference `Device:R_US`.
- 7 capacitor instances now reference `Device:C`.
- All 13 instances contain unique pin UUIDs for pins 1 and 2.
- All 26 net labels and 26 short wires were repositioned.
- Original pin 1/pin 2 net mapping, component values and footprint strings were preserved.
- Schematic S-expression parentheses and quoted strings are balanced.
- No `Draft:SNEStoUSB_R1..R6` or `Draft:SNEStoUSB_C1..C7` references remain in the active schematic.

KiCad 10 GUI open, ERC and visual review have not been executed in this environment. Please open the schematic in KiCad 10, confirm symbol rendering and label connections, and run ERC before using it as a release source.
