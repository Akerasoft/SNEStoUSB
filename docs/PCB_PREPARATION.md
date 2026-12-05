# PCB preparation — v0.3

Proposed stackup: two layers, 1.6 mm FR4, 1 oz copper. Obtain fabricator stackup before calculating 90 ohm differential USB geometry. Keep a continuous ground reference under USB traces; place ESD at connector and series resistors near MCU. Place bypass and UCAP capacitors close to their pins. Keep crystal loop short.

## Component gates
- USB-C: select exact USB 2.0 receptacle, verify duplicated D+/D- pads, CC1/CC2, VBUS/GND and shield/mechanical pads against drawing. Generic symbol is not a physical pin map.
- SNES: obtain socket drawing or measure actual socket; record mating face, pin numbering, pitch, mounting tabs and body clearance. Confirm continuity with controller plug. Do not assign a guessed footprint.
- Crystal: select 16 MHz part compatible with MCU oscillator; calculate equal capacitors using C = 2*(CL - Cstray), then validate startup. Existing 18 pF is provisional.
- ESD: select low-capacitance USB-rated array, verify working voltage, pinout and ground return; add to schematic before layout.
- Check capacitor DC bias (especially UCAP and bulk), USB inrush, suspend current, and regulator requirements.
- Select reset/boot switches and confirm ISP pin 1 orientation.

## KiCad gate
Import legacy schematic, replace generic passive pin-block symbols with verified electrical symbols, resolve all connector mappings, run ERC, then assign and inspect all footprints. Only then create board outline and placement. Run DRC and review USB routing before fabrication.

## Verification
v0.3 assigns candidate standard 0603 footprints to R1–R6 and C1–C7. Exact parts, KiCad import, ERC, PCB and DRC are not verified. Do not fabricate.
