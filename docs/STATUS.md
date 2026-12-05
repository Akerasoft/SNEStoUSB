# Design status and decisions

## Working defaults (not yet user-confirmed)

- ATmega16U2-AU, TQFP-32
- One original SNES controller
- PCB-mounted female SNES socket
- USB-C receptacle
- ISP programming; DFU capability planned
- 16 MHz external crystal (verify exact fuse/clock configuration during bring-up)

## Completed in this scaffold

- Project folder structure
- Datasheet-checked MCU pin map
- Initial SNES serial polling module
- AVR-GCC Makefile starting point

## Still required

1. Confirm connector mechanical footprints and SNES socket pin numbering.
2. Draw complete KiCad schematic with power, USB, clock, reset/HWB, ISP, and connector circuits.
3. Run ERC and review all power nets and USB routing.
4. Create PCB layout and run DRC.
5. Integrate LUFA and implement USB HID gamepad descriptor/report callbacks.
6. Build with AVR-GCC and test enumeration on Windows.
7. Test controller polling and all twelve buttons on real hardware.
8. Generate manufacturing outputs and final ZIP.

No PCB has been fabricated and no firmware has been hardware-tested.

## Milestone 2 (0.2)
Draft legacy KiCad schematic, cache library, preliminary BOM and review checklist created. HWB corrected. KiCad import/ERC and connector selection pending.

## v0.3 update
Candidate 0603 passive footprints assigned; see hardware/BOM_v0.3.csv and docs/PCB_PREPARATION.md. Connector selection, ESD integration, KiCad ERC and PCB layout remain blocked. requirements.md is the current requirements baseline.

## v0.4 update
HID firmware draft added; host mapping tests passed. AVR build, USB enumeration and hardware validation pending.

## v0.4.1
Prototype VID/PID defaults implemented; target build and enumeration pending.

## v0.5
Build helper and dependency instructions added. Host mapping test rerun; target build blocked by missing AVR-GCC and network access. PowerShell script not executed.

## v0.6
Draft ESD circuit and candidate BOM added. Clock and power/ISP review documented. KiCad import/ERC and exact connector selection remain pending.

## v0.6.1
SNES connector J2 selected by user: https://www.aliexpress.us/item/2251832647647315.html. Use BOM_v0.6.1.csv. Listing unavailable; physical footprint and pinout remain pending. No fabrication release.

## v0.7
Mechanical-only KiCad board draft, candidate USB-C part and updated BOM. See docs/MECHANICAL_v0.7.md. No electrical PCB or fabrication release; requirements.md updated.

## v0.8
Placement planning draft created; electrical layout, connector verification, ERC/DRC and AVR build remain pending.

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
Nintendo retrieval script added; execution and J2 integration pending.

## v0.12
Legacy J2 footprint field assigned. No modern schematic or routing generated; see integration gate.

### v0.13 — Uploaded Nintendo libraries
- HW-005: original user-uploaded symbol and footprint bundled byte-for-byte; project library tables registered. Symbol pins 1–7 match footprint pads and existing J2 net map. Pins 5 and 6 unconnected.
- CONNECTOR_DRAFT.kicad_pcb embeds J2 with five assigned nets. Provisional board enlarged to 60 × 55 mm, J2 origin (116.75,139), lower mounting holes moved to y151. Existing ground zone not extended or filled.
- Legacy schematic still uses cached symbol; modern conversion, physical fit, upstream license, KiCad ERC/DRC, routing and target build pending. Do not fabricate.

### v0.14 — Modern KiCad draft migration
- Added SNEStoUSB.kicad_sch with 21 instances, migrated provisional symbols and actual Nintendo J2 symbol. J2 wire endpoints regenerated for upstream pin geometry; legacy schematic retained.
- Added SNEStoUSB.kicad_pcb based on connector draft; extended unfilled bottom GND zone to 60 × 55 mm outline with existing 0.5 mm inset.
- Basic parenthesis balance and instance/wire counts checked; no KiCad parser, ERC, DRC or target build available. Draft symbols retain passive pin types and manufacturer pinouts remain unverified. Missing footprints, schematic/PCB synchronization, physical fit, routing and license review remain open. Do not fabricate.

## v0.16
Validation script added; ERC, DRC, target build and FreeCAD execution pending.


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

## v0.21
Exhaustive native gamepad mapping test passed; no target or CAD validation. See validation/host-gamepad-v0.21.txt.


## v0.22 — Windows verified firmware integration
- Windows AVR-GCC 15.1.0 build completed using ATmega16U2, 16 MHz CPU/USB, LUFA, prototype VID/PID 03EB:2043. Evidence: validation/windows-v0.22/firmware-build(3).log.
- Fixed USB_Init options and portable avr-size invocation; Git Unix utilities (rm, mkdir, sh) must be available on PATH alongside GNU Make and AVR tools.
- Imported user-built ELF, HEX, BIN, EEP, MAP, LSS and SYM and supplied LUFA tree; omitted transient object files, local KiCad preferences and nested Git metadata. LUFA exact commit not independently verified.
- HEX record checksums, EOF, contiguous addresses 0–4303 and byte equality to BIN verified; ELF header identifies AVR. Flash 4304 bytes, static SRAM 50 bytes; runtime stack and bootloader reservation not measured. No independent target rebuild of merged archive.
- Restored v0.21 copyright/license notices, enclosure branding and host test from cumulative baseline; uploaded local copy lacked these. Only the two verified functional firmware corrections applied to baseline source.
- Earlier KiCad reports retained as historical evidence, not validation of merged board. Library recognition, pinout audit, missing footprints, routing, ERC/DRC, LUFA warnings, USB enumeration and physical fit remain open. NOT fabrication-ready.
