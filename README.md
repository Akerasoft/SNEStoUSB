# SNEStoUSB v0.115 — static 8 MHz clock candidate verification

See `docs/CLOCK_BUILD_VERIFICATION_v0.115.md`. Owner build passed; active design unchanged; no flash, fabrication or GitHub approval. Historical notes follow.

# SNEStoUSB v0.114 — 8 MHz CPU feasibility candidate

Separate clock-only candidate in `design-candidates/clock-v0.114`; original active firmware and accepted v0.112 suspend candidate remain unchanged. See `docs/CPU_CLOCK_REVIEW_v0.114.md` for Windows build, clock architecture, voltage and reset-time limitations. No fuse changes, flash approval, fabrication or GitHub publication. Historical notes follow.

# SNEStoUSB v0.113 — Compile-verified suspend candidate and bench-test readiness

Owner accepted isolated v0.112 candidate after successful AVR-GCC 15.1.0 compilation and static disassembly review. Original active firmware and validated v0.108 PCB remain unchanged; verified rounded enclosure remains v0.110/v0.111. See `docs/SUSPEND_BENCH_VALIDATION_v0.113.md` and `validation/v0.113/` for archived evidence, repeatable audit and NOT_RUN bench template. No flashing, promotion, fabrication or GitHub publication approval. Physical current, resume, supply voltage, fit and manufacturing gates remain open. Historical notes follow.

# SNEStoUSB v0.111 — Verified native enclosure and USB suspend experiment

Active PCB and firmware remain the validated v0.108 design. The owner-generated rounded enclosure is archived in `validation/v0.111/verified-enclosure.FCStd`; the matching print files remain in `enclosure/generated-v0.110/`. No mechanical, PCB or active firmware changes. The experimental suspend helper is isolated in `design-candidates/suspend-v0.111`; run `python tools/prepare_suspend_candidate.py` from the project root, then build in the newly created `suspend-candidate-v0.111` workspace. See `docs/SUSPEND_POWER_REVIEW_v0.111.md` for exact Windows commands, voltage review and pending gates. Host tests pass; AVR build, current/resume measurements, physical fit and fabrication remain pending. Do not flash experimental code as a released firmware. GitHub deferred. Historical notes follow.

# v0.110 — Rounded SNES enclosure opening (2026-12-05)

User screenshot confirmed the previous rectangular opening left exposed corners around the asymmetric SNES flange. The uploaded v0.109 FreeCAD document was opened at the BREP level: Base and Lid each one valid solid, PCB reference 109 valid solids, envelope one valid solid. The new opening is D-shaped, flat on the pin 1–4 side, semicircular on the pin 5–7 (+X) side. The outer flange is 44 x 14 mm, nominal offset 0.5 mm on each side gives a 45 x 15 mm cutout with 7.5 mm curved radius, x=11.5..56.5, z=7.1..22.1. Front face y=60 mm remains flush. Case 65 x 60 x 25 mm, wall 2 mm, USB-C opening, PCB, lid, mounting positions unchanged. The new base restores 272.6854 mm³ of wall material with no removed existing material; 0.9 mm top rail needs physical print-strength/assembly check. Nominal full PCB, envelope, lid, base and D-gauge intersection volumes are zero; an oversized D-shaped control collides (115.3473 mm³). USB gauge still clears. STEP exports reimport as valid 111 assembly solids, both STL meshes watertight. Existing rectangular gauge from v0.109 is superseded by the D-shaped gauge; real plugs and dimensions still unverified. The base and lid STL and assembly STEP are derived from the user's uploaded FreeCAD geometry; lid STL exactly matches v0.109. Actual FreeCAD unavailable locally; both macros syntax checked but not executed. Use updated main macro to regenerate with verified v0.109 positioned reference, or open the user's original v0.109 FCStd and execute Patch_Rounded_Opening_v0.110.FCMacro to save a revised native FCStd. Output ~/SNEStoUSB_enclosure_v0.110_output. Pre-generated files are in enclosure/generated-v0.110. Source document and screenshot archived under validation/v0.110. All active hardware and firmware bytes remain unchanged. Validated electrical baseline v0.108 remains current; no fabrication approval; GitHub deferred. Physical measurements, plug insertion and tolerance, rail strength, USB power/suspend/impedance and other manufacturing gates remain open.

Historical notes follow.

# v0.109 — Verified populated PCB reference

Current active PCB is validated v0.108; use `enclosure/generated-v0.109` (from project root) and see `docs/VERIFIED_ENCLOSURE_v0.109.md`. Historical notes follow. Nominal CAD passes; physical fit, FreeCAD execution and manufacturing gates remain open.

# v0.108 — Flush SNES connector candidate

J2 moved outward 4.5 mm; use enclosure/generated-v0.108. See docs/FLUSH_SNES_CONNECTOR_v0.108.md. Fresh KiCad validation and physical fit pending.

# v0.107 — H4 mounting clearance candidate

See `docs/MECHANICAL_INTEGRATION_v0.107.md`. H4 moved 6 mm toward board center; use generated-v0.107 enclosure. Fresh Windows validation pending.

# v0.106 — Wider curved SNES groove

See `docs/CONNECTOR_CURVED_GROOVE_v0.106.md`. Provisional 48 mm enclosure opening; generated-v0.106; H4 courtyard conflict open.

# v0.105 — Individual SNES mating pin rims

See `docs/CONNECTOR_PIN_RIMS_v0.105.md`. Outer connector geometry and enclosure unchanged.

# v0.104 — Solid SNES mating pins

See `docs/CONNECTOR_SOLID_PINS_v0.104.md`. The v0.103 enclosure geometry and macro remain unchanged.

# v0.103 — Wider SNES connector

See `docs/CONNECTOR_WIDTH_v0.103.md` at project root. Current enclosure macro exports to `~/SNEStoUSB_enclosure_v0.103_output`; generated files in `enclosure/generated-v0.103`.

# v0.102 — PCB 3D model refinement

See `docs/PCB_3D_MODELS_v0.102.md` at the project root. Earlier notes below.

# v0.101 — J2 3D STEP attached

Active PCB and connector library now reference the project-local approximate SNES STEP. See `docs/CONNECTOR_STEP_v0.101.md` (project root). Earlier notes below.

# v0.100 — Corrected SNES connector reference

Single rounded end; see `docs/ENCLOSURE_PROFILE_v0.100.md` in project root. Updated macro exports to `~/SNEStoUSB_enclosure_v0.100_output`. New reference STEP files in `enclosure/generated-v0.100/`; base and lid unchanged. Historical notes below.

# SNEStoUSB — v0.99

Mechanical-only revision. Active v0.98 hardware is unchanged; new provisional SNES connector envelope and enlarged enclosure window are in `enclosure/`. Open the updated FreeCAD macro or inspect the generated STEP/STL files. See `docs/ENCLOSURE_MECHANICAL_v0.99.md`. Windows v0.98 active hardware validation remains pending; physical fit and fabrication approval remain open.

---

# SNEStoUSB

## Current release — v0.98

Active KiCad project: `hardware/SNEStoUSB.kicad_pro`. The v0.97 combined design passed ERC, DRC and schematic parity. This release promotes the exact source design, updates standard Windows validation, and keeps historical v0.89 hardware under `design-candidates/rollback-v0.89`. Use `hardware/BOM_v0.98.csv`. Run `validate.ps1` and `capture-ground.ps1`. Enclosure generation: open and run `enclosure/SNEStoUSB_Enclosure.FCMacro` in FreeCAD; output in `~/SNEStoUSB_enclosure_output`. Mechanical fit unverified; not fabrication-approved. The material below describes historical releases, not current status.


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


## v0.112 — Suspend compiler fix

Isolated experimental candidate only. See `docs/SUSPEND_COMPILER_FIX_v0.112.md` for Windows build steps. Active hardware, firmware, and enclosure unchanged; 69 unit tests and strict host mock passed. AVR build and physical tests pending.
