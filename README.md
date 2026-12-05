# SNEStoUSB

One-controller SNES-to-USB HID adapter based on the ATmega16U2-AU (TQFP-32).

## Current status

This is the initial project scaffold, not a finished or electrically validated design.

- MCU: ATmega16U2-AU, TQFP-32
- Hardware CAD: KiCad
- Firmware: C with AVR-GCC
- USB stack: LUFA (source must be placed in `firmware/LUFA/`)
- Host interface target: USB HID gamepad for Windows
- Proposed connectors: PCB-mounted female SNES socket and USB-C receptacle
- Programming: 6-pin ISP; DFU support planned

## Important

The earlier project discussion contained an incorrect USB pin label: on the ATmega16U2, pin 29 is D+ and pin 30 is D-. The package pin map in `docs/MCU_PINMAP.md` is checked against the Microchip datasheet. Do not fabricate a PCB from this scaffold. The complete power, USB-C, clock, reset/HWB, protection, and connector circuits still need schematic review and ERC/DRC.

## Folder layout

- `firmware/src/` — SNES polling implementation and application entry point
- `firmware/LUFA/` — LUFA source goes here
- `firmware/Makefile` — AVR-GCC build configuration (USB integration is not yet complete)
- `hardware/` — reserved for KiCad project files
- `docs/` — pin map, design status, and bring-up notes

## Build status

The SNES polling module is an initial implementation. `main.c` currently contains a USB integration placeholder. A complete HID descriptor, LUFA event handlers, and tested build are still required before this can produce usable gamepad firmware.

## Revision 0.2
Hardware draft now included: open `hardware/SNEStoUSB.sch` in KiCad. See `docs/HARDWARE_REVIEW.md` for limitations and migration steps. Not fabrication-ready.

## v0.3 update
Candidate 0603 passive footprints assigned; see hardware/BOM_v0.3.csv and docs/PCB_PREPARATION.md. Connector selection, ESD integration, KiCad ERC and PCB layout remain blocked. requirements.md is the current requirements baseline.

## v0.4
Draft HID firmware and host mapping tests added. See docs/FIRMWARE_BUILD.md. LUFA required; no AVR build or HEX yet.

## v0.4.1
Default prototype USB VID/PID set to 0x03EB:0x2043 (LUFA joystick demo). Target build pending.

## v0.5
Windows build helper added: see docs/FIRMWARE_BUILD.md. LUFA and AVR-GCC remain external prerequisites; no HEX yet.

## v0.6
Draft USB ESD circuit added; see hardware/BOM_v0.6.csv and docs/HARDWARE_REVIEW_v0.6.md. Not fabrication ready.

## v0.6.1
SNES connector J2 selected by user: https://www.aliexpress.us/item/2251832647647315.html. Use BOM_v0.6.1.csv. Listing unavailable; physical footprint and pinout remain pending. No fabrication release.

## v0.7
Mechanical-only KiCad board draft, candidate USB-C part and updated BOM. See docs/MECHANICAL_v0.7.md. No electrical PCB or fabrication release; requirements.md updated.

## v0.8
Added placement reservation board, coordinate CSV and electrical review gate. No electrical routing or verified footprints. See docs/PLACEMENT_v0.8.md.

### v0.9 — Electrical mapping draft
- Extracted 100 symbol pins from 21 schematic components; every pin resolved to a label or explicit no-connect using the existing wire endpoints. This checks internal consistency only, not manufacturer pinouts.
- Added ELECTRICAL_DRAFT.kicad_pcb with 64 provisional electrical pads for U1, R1–R6, C1–C7 and J3. No routing or copper zones. Hand-generated pad geometry is not a verified library land pattern.
- J1, J2, D1, Y1, SW1 and SW2 omitted from electrical PCB pending footprint verification. Existing schematic retained.
- HW-004/HW-005/HW-008/HW-011/HW-012 remain open; KiCad parsing, ERC, DRC, pinout verification and AVR compilation pending.
- Power and ground net assignments extracted; actual ground plane and routing pending. Do not fabricate.

### v0.10 — Routing preparation
- Added routing endpoint plan for 19 named nets and unfilled bottom GND zone outline. No routed copper or verified connectivity.
- HW-004/HW-005/HW-008/HW-011/HW-012 remain open; zone clearances provisional; manufacturer pinouts, footprints, stackup, ERC/DRC and target build pending.
- See docs/ROUTING_v0.10.md. Do not fabricate.

### v0.10.1 — User-selected Nintendo symbol library
- HW-005: use Nintendo.kicad_sym from https://github.com/pdaehne/SNES-Userport-Adapter/blob/main/Nintendo.kicad_sym for J2. User selection confirmed; integration pending.
- Existing AliExpress connector item 2251832647647315 retained. Symbol pin numbering, physical footprint, upstream license and revision remain unverified.
- Library retrieval failed; legacy schematic and PCB unchanged. Do not fabricate.

### v0.10.2 — User-selected Nintendo footprint
- HW-005: use Nintendo:SNES_Controller_Socket for J2, upstream source https://raw.githubusercontent.com/pdaehne/SNES-Userport-Adapter/main/Nintendo.pretty/SNES_Controller_Socket.kicad_mod.
- Source inspected: seven plated through-hole pads, 1.5 mm drills, 2.5 x 3.5 mm pads; x positions 0, 4, 8, 12, 18.5, 22.5, 26.5 mm, all y=0. Courtyard 45 x 17.25 mm.
- Direct file download in build environment failed; upstream file not bundled. Physical fit, symbol mapping, license, commit pinning and KiCad validation pending. Existing schematic and PCB unchanged. Do not fabricate.

## v0.11
Run `powershell -ExecutionPolicy Bypass -File .\hardware\fetch-nintendo.ps1` from project root to retrieve selected libraries. See docs/NINTENDO_LIBRARY.md. No schematic or PCB integration yet.

## v0.12
J2 footprint reference assigned; see docs/CONNECTOR_INTEGRATION_v0.12.md. Original libraries and actual PCB integration remain blocked.

### v0.13 — Uploaded Nintendo libraries
- HW-005: original user-uploaded symbol and footprint bundled byte-for-byte; project library tables registered. Symbol pins 1–7 match footprint pads and existing J2 net map. Pins 5 and 6 unconnected.
- CONNECTOR_DRAFT.kicad_pcb embeds J2 with five assigned nets. Provisional board enlarged to 60 × 55 mm, J2 origin (116.75,139), lower mounting holes moved to y151. Existing ground zone not extended or filled.
- Legacy schematic still uses cached symbol; modern conversion, physical fit, upstream license, KiCad ERC/DRC, routing and target build pending. Do not fabricate.

### v0.14 — Modern KiCad draft migration
- Added SNEStoUSB.kicad_sch with 21 instances, migrated provisional symbols and actual Nintendo J2 symbol. J2 wire endpoints regenerated for upstream pin geometry; legacy schematic retained.
- Added SNEStoUSB.kicad_pcb based on connector draft; extended unfilled bottom GND zone to 60 × 55 mm outline with existing 0.5 mm inset.
- Basic parenthesis balance and instance/wire counts checked; no KiCad parser, ERC, DRC or target build available. Draft symbols retain passive pin types and manufacturer pinouts remain unverified. Missing footprints, schematic/PCB synchronization, physical fit, routing and license review remain open. Do not fabricate.


## v0.15
Added FreeCAD enclosure macro and mechanical requirements. Native CAD generation and fit validation pending; electronics unchanged.

## v0.16
Run `validate.ps1` as described in `docs/VALIDATION_v0.16.md`. Validation execution pending.


### v0.17 — Copyright identification
- Copyright (c) Akerasoft 2026 added to project-owned C/H sources, tests, PowerShell scripts, Makefile and FreeCAD macro.
- Main PCB: mirrored rear silkscreen, 1 mm text, center (130, 130) mm; schematic title block updated. Historical board drafts and third-party libraries unchanged.
- Requirement IP-001 (confirmed): retain this notice in future project-owned source and main PCB; preserve upstream notices. No license grant implied. KiCad rendering and silkscreen clearance checks pending.

### v0.18 — Enclosure branding
- MECH-004 (confirmed): include Akerasoft branding on the enclosure. Implemented centered recessed lid lettering, nominal 5 mm font size and 0.6 mm engraving depth; these are provisional design choices.
- FreeCAD macro uses an installed TrueType font (override with AKERASOFT_FONT). Python syntax checked; FreeCAD execution, solid validation, export and print legibility remain pending. Electronics and outer enclosure dimensions unchanged.

## v0.19 — Firmware licensing

IP-002 (confirmed): Project-owned firmware source, headers, tests and firmware build scripts are licensed under the same modified MIT terms as LUFA, with Akerasoft 2026 copyright. See firmware/LICENSE.txt. Terms checked against upstream LUFA source: https://github.com/abcminiuser/lufa/blob/master/LUFA/Drivers/USB/Core/AVR8/USBController_AVR8.h . Third-party notices remain intact; PCB, enclosure and other project files are not relicensed. No USB VID/PID authorization is granted by this license. Firmware behavior unchanged; target compilation not performed.


## v0.20 — Hardware licensing

IP-003 (confirmed): Copyright (c) Akerasoft 2026
SPDX-License-Identifier: CC-BY-4.0

SNEStoUSB project-owned hardware and enclosure design materials are licensed under Creative Commons Attribution 4.0 International (CC BY 4.0).
Official legal code: https://creativecommons.org/licenses/by/4.0/legalcode
License deed: https://creativecommons.org/licenses/by/4.0/
The linked legal code governs; this notice is not a substitute or modification of its terms. See section 5 for warranty and liability disclaimers.

Scope: project-owned schematic, PCB, design libraries, BOM and layout data, mechanical design and enclosure generation macro, and hardware design documentation, including historical drafts in this release. Third-party material, including Nintendo symbol and footprint files and their embedded copies, is excluded and retains its original terms. Upstream Nintendo library licensing remains unverified. Firmware retains firmware/LICENSE.txt. Patent and trademark rights are not granted by CC BY 4.0.

License notices added to main schematic title block, PCB title block and enclosure macro. No electrical or mechanical geometry changes. KiCad and FreeCAD validation pending.

### v0.21 host mapping verification
From project root, with native GCC (not AVR-GCC):
```sh
gcc -std=c11 -Wall -Wextra -Werror -pedantic -I firmware/src firmware/src/gamepad.c firmware/tests/test_gamepad.c -o gamepad_test
./gamepad_test
```
All 65,536 input words passed in the release environment. Target verification remains pending.

## v0.22
Windows firmware build verified; see requirements.md and validation/windows-v0.22. Hardware remains provisional.

## v0.23
See docs/HARDWARE_AUDIT_v0.23.md. Open hardware/SNEStoUSB.kicad_pro and rerun validation. Not fabrication-ready.
