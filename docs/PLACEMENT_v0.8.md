# Placement review v0.8

Open hardware/PLACEMENT_DRAFT.kicad_pcb as a separate board. Dwgs.User rectangles are planning reservations, NOT electrical footprints or keepouts. Coordinates are absolute KiCad mm; board spans (100,100) to (160,140). J1 intentionally overhangs the left edge provisionally. J2 reservation is not a measured envelope. Rotations in CSV are suggestions only; adjust after land-pattern review. Do not route from this draft.

## Electrical review gate
- Verify GCT USB4105-GF-A manufacturer drawing and installed KiCad footprint; map each physical pad to schematic signal, including both D+ and D- contacts, VBUS, GND, CC1/CC2 and shield. Do not assign generic symbol pin numbers blindly. CC1 and CC2 require separate 5.1k pull-downs. Leave SBU unused where applicable.
- Confirm ESD array pin mapping and place near connector with short ground return; series resistors near MCU. Verify MCU package pinout and orient MCU USB pins toward connector before final placement.
- Route D+/D- together over continuous ground, avoid stubs and unnecessary vias; target nominal 90 ohm differential using actual fabricator stackup. No trace width or gap is approved yet. Confirm both connector orientations.
- Verify VBUS current budget including controller, supply bypass placement, UCAP capacitor and ground return; verify USB inrush and shield termination. Keep crystal loop short and away from USB.
- Import verified schematic footprints and nets into a real electrical board; run ERC, schematic/PCB parity and DRC. Check connector mating and mounting clearance. No Gerbers until all gates pass.

## Blockers
No manufacturer drawing or KiCad installation available for validation in this run. J2 dimensions and exact crystal/switch parts pending. Reservations are provisional and not proof of fit. No electrical footprints, nets, routing or impedance calculation added. AVR build remains pending.
