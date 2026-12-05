# SNEStoUSB — Requirements

Revision 0.7 | Baseline: v0.2 | Status: development

This file is the requirements source of truth. IDs remain stable. Proposed choices are not user-approved requirements. Draft implementation is not verification.

## Confirmed requirements

| ID | Requirement | Status | Acceptance criteria |
|---|---|---|---|
| SYS-001 | Support one original SNES controller | Draft | Read all 12 controls on a physical controller |
| SYS-002 | Enumerate as a standard Windows USB HID gamepad | Pending | Windows recognizes device without a custom driver; controls work in joy.cpl |
| HW-001 | Use ATmega16U2 on a custom PCB | Draft | Schematic and PCB use correct MCU and package pinout; board passes bring-up |
| HW-002 | Design hardware in KiCad | Draft | Editable schematic and PCB open in KiCad; ERC/DRC reviewed |
| FW-001 | Firmware in C using AVR-GCC | Draft | Reproducible successful build for ATmega16U2 |
| FW-002 | Use LUFA USB stack (established project choice) | Draft integration | LUFA integrated and USB enumeration tested |
| DOC-001 | Maintain cumulative downloadable ZIP releases | Implemented | Each release contains all current project source and documentation |
| DOC-002 | Maintain root requirements.md | Implemented | Every release includes updated requirements, status and change history |

## Proposed design choices and derived requirements

| ID | Choice / requirement | Status | Acceptance criteria |
|---|---|---|---|
| HW-003 | TQFP-32 ATmega16U2-AU, 16 MHz crystal | Proposed; draft | Validate pinout, clock network and fuse settings |
| HW-004 | USB-C receptacle, bus-powered 5 V | Proposed; draft | Verify CC pull-downs, power, USB data circuit and both plug orientations |
| HW-005 | Use user-selected AliExpress SNES socket, item 2251832647647315 | Confirmed selection; footprint and electrical verification pending | Verify received part, dimensions, mating orientation and pin numbering |
| HW-006 | PD0 clock, PD1 latch, PD2 data | Proposed; draft | Schematic and firmware agree; verify timing and active-low data |
| HW-007 | Six-pin ISP and planned DFU support | Proposed; draft | Program via ISP; verify DFU bootloader and entry if implemented |
| HW-008 | Two-layer PCB | Proposed | Route board and review USB signal integrity, ground and DRC |
| FW-003 | HID eight action buttons plus directional hat | Draft; host mapping test passed | Test all 12 physical controls, diagonals, neutral and simultaneous buttons |
| REL-001 | Include source, BOM, build instructions, HEX and manufacturing outputs in final ZIP | Planned | Verify completeness, build, electrical checks and hardware tests before final release |

## Additional proposed hardware requirements

| ID | Choice / requirement | Status | Acceptance criteria |
|---|---|---|---|
| HW-009 | 0603 passive footprints | Draft assigned | Verify exact parts, ratings, land patterns and effective capacitance |
| HW-010 | USB data ESD protection | Planned | Select device, add schematic and verify placement |
| HW-011 | 1.6 mm FR4, 1 oz copper | Proposed | Confirm fabricator stackup and USB differential geometry |

## Open decisions and blockers

- Exact USB-C part and footprint; selected SNES connector footprint and pinout; crystal load capacitors and protection components.
- Independently recheck MCU pinout and power/USB circuitry against manufacturer documentation before PCB layout.
- Legacy schematic has not been imported into KiCad or checked with ERC; PCB not created.
- LUFA source, HID integration, successful AVR-GCC build and hardware testing remain outstanding.
- No fabrication authorization implied by this draft.

## Verification status

No electrical, firmware build or physical hardware acceptance tests have been completed. v0.3 checks archive integrity and candidate footprint assignments only.

## Change history

| Revision | Change |
|---|---|
| 0.1 | Initial scaffold and project decisions (retrospective) |
| 0.2 | Draft schematic, BOM and HWB correction (retrospective) |
| 0.2.1 | Added requirements baseline, stable IDs, acceptance criteria and explicit verification status |

| 0.3 | Assigned candidate passive footprints; added expanded BOM and PCB preparation gates; connector and ESD selection remain open |
| 0.4 | Added HID descriptors, LUFA callbacks and gamepad mapping; host mapping tests passed; AVR build pending |

### v0.4 verification update
- Host C compiler: mapping test passed for all 4096 input masks (button mapping and hat range), plus selected hat cases.
- USB descriptor and LUFA integration are draft; no AVR compilation or enumeration performed.
- LUFA dependency required before target build. Prototype USB identifiers selected in v0.4.1. Opposing directions cancel on each axis (proposed behavior).

### USB-ID-001 — Prototype USB identity (v0.4.1)
- Confirmed user decision: default to LUFA Joystick Demo VID 0x03EB and PID 0x2043.
- Implemented as overridable Makefile defaults; target compilation and Windows enumeration pending.
- Acceptance: Windows reports USB\VID_03EB&PID_2043 and recognizes the HID gamepad.
- Prototype only; obtain appropriate authorization before distribution.
- Reference: https://devicehunt.com/view/type/usb/vendor/03EB/device/2043

### v0.5 — Build integration
- BUILD-001: repeatable Windows AVR-GCC/LUFA build. Draft script implemented; acceptance requires clean build, nonempty ELF/HEX and memory usage within target limits. Not verified.
- LUFA 170418 retained as proposed dependency; remote tag not verified. Dependency not bundled.
- USB-ID-001 unchanged (03EB:2043).
- Host mapping tests rerun successfully; no target compilation, PowerShell execution or hardware verification.
- Change history: v0.5 adds Windows build helper, explicit make default target and build documentation.

### v0.6 — Hardware review
- HW-010: candidate USBLC6-2SC6 added to draft schematic and BOM; pinout, footprint and electrical verification pending.
- Clock: provisional 12 pF load crystal assumption and 18 pF capacitors; exact part and startup verification pending.
- Power/ISP review checklist expanded; no acceptance tests completed.
- USB-ID-001 unchanged. All previous build blockers remain.

### v0.6.1 — SNES connector selection
- HW-005: user selected https://www.aliexpress.us/item/2251832647647315.html. Listing inaccessible during review; dimensions, variant, mounting and pinout remain unverified. No footprint released.
- BOM and schematic value updated; no electrical changes or new acceptance tests.

### v0.7 — Mechanical draft
- HW-012: proposed 60 x 40 mm board, four 3.2 mm NPTH mounting holes, subject to J2 fit and enclosure review. Acceptance: measured connector and mounting clearance; KiCad DRC. Draft only.
- HW-004: GCT USB4105-GF-A candidate; drawing and footprint unverified.
- HW-005: selected SNES socket unchanged; footprint blocked by measurements.
- HW-008/HW-011: 90 ohm nominal USB differential routing; fabricator stackup and geometry pending.
- Mechanical-only PCB created; no electrical placement, nets or routing. KiCad parsing/ERC/DRC and AVR build remain unverified.

### v0.8 — Placement planning
- HW-012: provisional component reservations and coordinates added; physical fit and DRC pending.
- HW-004/HW-005: connector selections unchanged; physical pad mapping and drawings still unverified.
- HW-008/HW-011: routing review gate documented; 90 ohm target retained, geometry pending fabricator stackup.
- No new electrical acceptance tests completed. Placement drawing is not an electrical PCB.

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

### v0.11 — Nintendo retrieval workflow
- HW-005: added commit-resolving Windows download script, basic pad and library-wide pin checks, symbol registration and SHA-256 provenance recording.
- Retrieval blocked by DNS in build environment; script untested, actual symbol/footprint not bundled, J2 unchanged. License, exact symbol mapping, physical fit, ERC/DRC remain open.

### v0.12 — Connector integration gate
- HW-005: J2 legacy schematic footprint field assigned `Nintendo:SNES_Controller_Socket`; selected upstream symbol and physical socket unchanged. Library import, symbol replacement, pin continuity and mechanical fit remain pending.
- Proposed mechanical orientation: socket along 60 mm board edge; board size remains provisional.
- Acceptance: original libraries retrieved, license reviewed, exact symbol and pad mapping verified, modern schematic saved, PCB updated and ERC/DRC reviewed. Not verified.

### v0.13 — Uploaded Nintendo libraries
- HW-005: original user-uploaded symbol and footprint bundled byte-for-byte; project library tables registered. Symbol pins 1–7 match footprint pads and existing J2 net map. Pins 5 and 6 unconnected.
- CONNECTOR_DRAFT.kicad_pcb embeds J2 with five assigned nets. Provisional board enlarged to 60 × 55 mm, J2 origin (116.75,139), lower mounting holes moved to y151. Existing ground zone not extended or filled.
- Legacy schematic still uses cached symbol; modern conversion, physical fit, upstream license, KiCad ERC/DRC, routing and target build pending. Do not fabricate.

### v0.14 — Modern KiCad draft migration
- Added SNEStoUSB.kicad_sch with 21 instances, migrated provisional symbols and actual Nintendo J2 symbol. J2 wire endpoints regenerated for upstream pin geometry; legacy schematic retained.
- Added SNEStoUSB.kicad_pcb based on connector draft; extended unfilled bottom GND zone to 60 × 55 mm outline with existing 0.5 mm inset.
- Basic parenthesis balance and instance/wire counts checked; no KiCad parser, ERC, DRC or target build available. Draft symbols retain passive pin types and manufacturer pinouts remain unverified. Missing footprints, schematic/PCB synchronization, physical fit, routing and license review remain open. Do not fabricate.

### v0.15 — FreeCAD enclosure
- MECH-001 (confirmed): use FreeCAD for enclosure design. Macro supplied; native model generation pending.
- MECH-002 (proposed): two-piece printable 65 x 60 x 25 mm enclosure, 2 mm walls, 4 mm PCB standoffs, M3 PCB and M2 lid fasteners. Hole centers derived from v0.14 PCB.
- MECH-003 (proposed): front SNES and left USB-C openings; verify connector height, position, plug reach, component clearance and physical fit.
- Acceptance: execute macro in FreeCAD, validate solids, export FCStd/STEP/STL, inspect interference, print and test fit. All pending except Python syntax and ZIP integrity. Electronics unchanged.

### v0.16 — Validation workflow
- VER-001 (proposed): repeatable Windows validation entry point for KiCad ERC/DRC and AVR-GCC build; timestamped summary and rule-check reports. Implemented script, execution pending.
- MECH-001–003: FreeCAD solid generation, interference and physical fit remain manual pending gates.
- No electrical, firmware or enclosure design changes. No new acceptance tests passed; fabrication remains blocked.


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

## v0.21 — Exhaustive host firmware verification
- Host gamepad mapping test now checks all 65,536 input words against independent button bit expressions and a 16-entry direction truth table, including reserved bits, opposing directions and simultaneous buttons. Compile-time checks cover serial bit positions and two-byte report size.
- Verified with native GCC C11, strict warnings and undefined-behavior sanitizer; all inputs passed. Evidence: validation/host-gamepad-v0.21.txt.
- Firmware behavior, hardware, enclosure and licenses unchanged. AVR compilation, USB enumeration, physical timing, MCU pinout audit, missing footprints, routing, ERC/DRC and enclosure fit remain pending. Host test is not target validation.


## v0.22 — Windows verified firmware integration
- Windows AVR-GCC 15.1.0 build completed using ATmega16U2, 16 MHz CPU/USB, LUFA, prototype VID/PID 03EB:2043. Evidence: validation/windows-v0.22/firmware-build(3).log.
- Fixed USB_Init options and portable avr-size invocation; Git Unix utilities (rm, mkdir, sh) must be available on PATH alongside GNU Make and AVR tools.
- Imported user-built ELF, HEX, BIN, EEP, MAP, LSS and SYM and supplied LUFA tree; omitted transient object files, local KiCad preferences and nested Git metadata. LUFA exact commit not independently verified.
- HEX record checksums, EOF, contiguous addresses 0–4303 and byte equality to BIN verified; ELF header identifies AVR. Flash 4304 bytes, static SRAM 50 bytes; runtime stack and bootloader reservation not measured. No independent target rebuild of merged archive.
- Restored v0.21 copyright/license notices, enclosure branding and host test from cumulative baseline; uploaded local copy lacked these. Only the two verified functional firmware corrections applied to baseline source.
- Earlier KiCad reports retained as historical evidence, not validation of merged board. Library recognition, pinout audit, missing footprints, routing, ERC/DRC, LUFA warnings, USB enumeration and physical fit remain open. NOT fabrication-ready.

## v0.23 — Hardware audit and library setup

- Compared MCU pin assignments with Microchip datasheet 7799E Figure 1-1 (https://ww1.microchip.com/downloads/en/DeviceDoc/doc7799.pdf). SNES PD0/1/2 pins 6/7/8, HWB pin 13, ISP pins 15/16/17, reset pin 24, USB and supply pins 27–32 agree. Indexed mirrors contain inconsistent OCR; original drawing review remains required before fabrication.
- Static check: all 32 U1 PCB pad nets match PIN_NET_MAP_v0.9.csv. Firmware GPIO definitions agree. This does not verify schematic connectivity or land pattern dimensions.
- Added minimal KiCad project JSON and symbol library table version 7; validation now runs KiCad from hardware directory. Windows retest required.
- Moved R4 and J3 reference text away from reported overlaps. DRC retest required.
- Missing PCB footprints: D1, J1, SW1, SW2, Y1. J1, Y1, SW1, SW2 lack schematic footprint assignments; D1 has SOT-23-6 assignment but is absent from PCB. Exact part land patterns must be verified before placement.
- Mounting hole mismatches and provisional footprints remain open. No copper, firmware or enclosure changes. KiCad CLI unavailable here; ERC/DRC not rerun. Not fabrication-ready.

## v0.24 — Validation baseline and footprint integration gate
- Archived Windows v0.23 reports: ERC 0 errors/0 warnings, DRC 4 mounting-hole library mismatch warnings and 36 unconnected pads, firmware PASS. ERC ignored checks remain in effect.
- Added Windows library inventory script and footprint integration checklist. No guessed footprints installed; exact manufacturer drawings and installed KiCad libraries are not available in this environment.
- Existing mounting-hole coordinates and 3.2 mm drills retained. No board, schematic, firmware or enclosure geometry changed. MCU original datasheet drawing review remains open.
- Next gate: obtain library inventory and exact crystal/switch part numbers, compare manufacturer land patterns and pin numbers, then synchronize and route. NOT fabrication-ready.


## v0.25 — Footprint evidence intake

All four supplied KiCad 10 footprint files match the SHA-256 inventory. Original files retained in validation/footprint-evidence-v0.25/ for review, not assigned to the board. Mounting hole, SOT-23-6, TQFP-32 and USB4105 pad configurations inspected. Manufacturer dimensional and pinout verification, footprint placement, crystal/switch selection and DRC remain pending. No PCB, schematic, enclosure or firmware changes.

## v0.26 — Footprint replacement

- H1–H4 replaced with supplied KiCad mounting-hole geometry; original coordinates and 3.2 mm drills retained.
- U1 replaced with supplied Package_QFP TQFP-32 footprint; all existing numbered pad nets preserved, not independently electrically verified.
- J1 and D1 integration deferred until manufacturer pin mapping is confirmed; Y1/SW1/SW2 selection pending.
- Board remains unrouted; KiCad 10 parsing, footprint parity, ERC/DRC and manufacturer pinout verification pending. Firmware and enclosure unchanged.


## v0.27 — Silkscreen correction and validation evidence
- Archived user-provided v0.26 ERC, DRC and summary reports. ERC and firmware build PASS; DRC FAIL with 36 unconnected items and two edge-silkscreen warnings.
- Moved H1/H2 reference text from local Y=-4.15 mm to +5 mm (absolute Y=109 mm); hole positions unchanged. KiCad retest required.
- Manufacturer pinout audit, J1/D1 integration, crystal and switch selection remain pending. No electrical net, firmware or enclosure changes. Not fabrication ready.


## v0.28 — electrical audit

# v0.28 electrical audit — not fabrication ready

GCT USB4105 drawing rev B, sheet 1: https://datasheets.ibselectronics.com/USB4105-GF-A-GCT-datasheet-166929323.pdf
ST USBLC6-2 functional diagram: https://datasheets.b-cdn.net/files/USBLC6-2SC6-STMicroelectronics-datasheet-525477.pdf ; current manufacturer page https://www.st.com/content/st_com/en/technical-documents/DS4260.html

J1 schematic labels agree with drawing: A1 A12 B1 B12 GND; A4 A9 B4 B9 5V; A5 CC1; B5 CC2; A6 B6 USB_DP; A7 B7 USB_DM; A8 B8 NC. Shield symbol was S1 but actual footprint uses SH four times. Corrected symbol pin number to SH in embedded and external library; assigned standard footprint. D1 existing schematic labels agree with ST diagram: 1/6 USB_DP, 3/4 USB_DM, 2 GND, 5 5V. No D1 schematic change needed.

U1 original manufacturer pin drawing not verified; existing mapping must not be treated as correct. J1/D1 physical placement and land-pattern dimensional comparison remain pending. PCB unchanged. Do not route or fabricate. Re-run ERC and DRC after schematic changes. Prior Windows v0.27: ERC 0/0, DRC 0 violations and 36 unconnected pads, firmware PASS; ignored checks remain.

## v0.29 — MCU pin audit and provisional D1 placement
- Compared all 32 PCB pad assignments with Microchip 7799S Figure 1-1 and 7799E TQFP diagram; used pins match intended functions, unused GPIO pads unconnected. Firmware PD0/PD1/PD2 matches pins 6/7/8. No MCU net changes. Schematic-to-PCB netlist comparison still required.
- Installed supplied SOT-23-6 D1 at (112,119) mm, provisional location; six pads assigned per v0.28 audit. J1 remains absent pending edge orientation and enclosure alignment. Manufacturer land-pattern checks and KiCad validation pending.
- Archived v0.28 Windows reports: ERC 0/0, DRC 0 layout violations, 36 unconnected pads, firmware PASS. These are not v0.29 results. Do not fabricate.

## v0.30 — J1 provisional integration
- Archived Windows v0.29 reports: ERC PASS, firmware PASS, DRC FAIL (42 unconnected pads, zero layout violations and footprint errors).
- Installed supplied USB4105 footprint on F.Cu at (103.675,120) mm, -90 degrees; nominal mating face x=100, enclosure opening center y=22.5 relative to enclosure.
- Assigned 18 electrical pads (including four SH pads); A8/B8 and two locating holes have no net. Duplicate power/ground contacts share their intended nets.
- Retained D1 at (112,119) pending clearance and USB routing review. No routing or firmware changes.
- Static text transformation only; KiCad parsing, rotation, clearances, schematic parity and physical fit require Windows validation. Manufacturer MCU pinout remains a release gate: earlier audit is not independently reverified here. Do not fabricate.


# v0.31 DRC correction and component selection gate

- Windows v0.30 evidence archived: ERC 0 errors/0 warnings; DRC four hole clearance errors, one silk warning, 56 unconnected items, zero footprint errors; firmware PASS.
- R2 reference moved from local (0,-2) to (0,2), global (108,128) mm. Copper and component position unchanged. Windows DRC pending.
- J1 A1/B12/A12/B1 clearance to NPTH is 0.1944 mm versus 0.25 mm required. No rule exception or geometry change applied. Obtain manufacturer land-pattern drawing and selected fabricator's written NPTH-to-copper capability including tolerances before approving any scoped exception. Four errors remain open.
- Provisional component candidates (not procurement-approved): Y1 Abracon ABM3B-16.000MHZ-12-B2-T (16 MHz, nominal 12 pF; verify exact ordering code, ESR, drive level, package and availability); SW1/SW2 Omron B3U-1000P (top-actuated SMT tactile; verify dimensions, pad mapping and actuator access). No footprint or BOM release change until datasheets are checked. Crystal capacitor values remain provisional.
- MCU manufacturer pinout, schematic/PCB parity, physical connector fit, routing and fabrication approval remain open. No local KiCad or hardware verification performed.

## v0.32 — Component qualification gate

- Windows v0.31 evidence archived: ERC 0 errors/0 warnings; DRC 4 hole-clearance errors, 56 unconnected pads, firmware PASS.
- GCT USB4105 drawing revision B: recommended locating holes 0.65 mm, layout tolerance ±0.05 mm. Source: https://www.mouser.com/catalog/specsheets/Global_Connector_Technology_usb4105.pdf . Existing nominal clearance 0.1944 mm remains below 0.25 mm; no exception or geometry change approved. Rigid-board fabricator approval required.
- Abracon ABM3B family drawing rev U: pins 1/3 crystal, 2/4 ground. Source: https://abracon.com/Resonators/abm3b.pdf . Exact ordering code and oscillator suitability remain pending; four-terminal schematic symbol required.
- Omron B3U-1000P remains provisional; manufacturer land pattern and terminal numbering not verified.
- Added Windows candidate footprint collection script; candidate files are evidence only, not approved footprints. No schematic, PCB, BOM, firmware or enclosure changes. MCU pinout independent verification remains open. Not fabrication ready.

## v0.33 — provisional remaining component integration
- Archived all three supplied footprints and inventory; SHA-256 matched all three.
- Y1 symbol now has pins 1 XTAL1, 3 XTAL2, 2/4 GND in schematic and Draft library. Added ground labels and wires.
- Assigned and inserted Y1 (126,130), SW1 (145,116), SW2 (145,125), all zero rotation; switches use non-boss variant. Positions provisional.
- Added BOM_v0.33.csv with candidate ordering codes; manufacturer qualification not completed.
- Existing USB-C clearance errors remain open; no rule changes.
- KiCad ERC/DRC, schematic-to-PCB consistency, crystal package compatibility (5032 versus exact ABM3B ordering code), oscillator suitability, switch fit and MCU pinout independent verification pending. Do not fabricate.
- Firmware and enclosure unchanged.


## v0.34 — Approved J1 local clearance exception
- User approved 0.1800 mm local hole clearance for J1 locating holes versus pads A1, A12, B1, B12. Nominal reported clearance 0.1944 mm; margin 0.0144 mm.
- Added hardware/SNEStoUSB.kicad_dru with a symmetric pad-pair condition, limited to J1 NPTH and the four named pads. Existing board and project settings unchanged; general 0.2500 mm baseline retained.
- Archived v0.33 Windows reports: 4 hole-clearance violations, 64 unconnected items, ERC and firmware PASS per summary.
- Verification: ZIP integrity and unchanged original design files checked. KiCad rule syntax and effective scope require Windows validation; no local KiCad CLI available. Fabricator capability approval remains mandatory before fabrication. MCU pinout and component qualification remain open.
