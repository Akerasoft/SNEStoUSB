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

## v0.35 — USB-C replacement integration draft
- User selected replacement rather than PCBWay Advanced line. PCBWay quoted standard copper-to-hole-edge 0.20 mm; 0.18 mm requires Advanced. Retain intended 0.25 mm project clearance; actual .kicad_pro is empty, so Windows settings must be checked.
- J1 replaced with user-supplied KiCad USB4085 footprint; original numbered pad nets and schematic path retained. Provisional origin (106.1,117.025), rotation -90, aligns footprint edge reference to left board edge x=100 and center y=120. Removed obsolete NPTH rule. New BOM_v0.35.csv.
- Archived original footprint and v0.34 validation reports. Nominal adjacent hole-to-copper 0.30 mm; copper spacing and annular ring 0.15 mm. PCBWay plated-slot and other capability checks pending.
- No KiCad CLI here; ERC, DRC, library parity, actual placement, routing, enclosure fit and 3D model availability unverified. Enclosure and firmware unchanged. Historical designs retained; licensing review pending; no GitHub publication. Do not fabricate.

## v0.36 — PCBWay-approved USB4085 geometry
- PCBWay response supplied by user, 2026-12-05: “yes, all these specifications can be manufactured in our standard PCB line without additional manufacturing charges.  and 0.125 mm annular ring is acceptable.  our minimum annular ring is 0.075 mm.”
- v0.35 Windows evidence archived: ERC and firmware PASS; 28 copper clearance errors, two silk edge warnings, 68 unconnected pads.
- Modified 16 J1 contact pads to 0.650 mm diameter; 0.400 mm drill, locations, nets, shell slots unchanged. Nominal copper clearance 0.200 mm, adjacent hole-to-copper 0.325 mm, annular ring 0.125 mm. Removed three overhanging silk outline segments; fab outline retained.
- Added project-local modified KiCad footprint and library table entry; updated active PCB, schematic instance and BOM. Original footprint retained as evidence. KiCad library attribution/licensing review remains pending.
- Project settings unchanged (empty .kicad_pro); confirm intended global hole clearance 0.250 mm in Windows. No exception added. Firmware, enclosure and historical boards unchanged.
- ZIP and structural checks only; Windows ERC/DRC, routing, mechanical fit, licensing and fabrication release remain pending. Do not fabricate.


## v0.37 - Routing preparation
- Archived v0.36 Windows reports: zero geometric violations, 68 unconnected items, ERC and firmware PASS.
- Added project-wide custom copper clearance 0.20 mm, hole clearance 0.25 mm, annular width 0.125 mm. Windows rule syntax and effective constraints unverified. Project JSON remains empty pending native KiCad save.
- Added routing preparation instructions. No PCB tracks, schematic, firmware or enclosure changes. USB stackup, placement, routing, licensing and mechanical verification pending. Do not fabricate.


## v0.38 configuration draft - 2026-12-05
- Integrated user-saved KiCad project configuration from Windows.
- Board minimum copper clearance 0.200 mm; minimum via annular width 0.125 mm; default track width 0.250 mm. Existing minimum track width 0.200 mm retained for routing flexibility.
- Retained 0.250 mm hole clearance, 0.600/0.300 mm default via, 0.500 mm edge clearance and v0.37 custom rules.
- PCB, schematic and firmware unchanged. Local editor preferences not imported.
- USB differential geometry and power routing width not yet configured. Windows ERC/DRC/build pending; no routing or fabrication approval.


## v0.39 placement draft - 2026-12-05
- Adopt v0.38 baseline; archive latest Windows reports.
- Provisional placement changes (mm, unchanged rotations):
  - Y1: ('126', '130') -> (117, 114)
  - C6: ('121.0', '130.0') -> (113, 115.5)
  - C7: ('131.0', '130.0') -> (117, 110.5)
  - R3: ('116.0', '119.0') -> (119, 107)
  - R4: ('116.0', '122.0') -> (119, 110)
  - C1: ('120.0', '113.0') -> (128, 112)
  - C2: ('125.0', '112.0') -> (123, 112)
  - C3: ('130.0', '112.0') -> (120, 124)
  - C4: ('133.0', '116.0') -> (123, 109)
- J1, U1, D1, schematic, firmware, design rules and enclosure unchanged. No tracks added. Placement is provisional; check courtyard, silk, copper clearance, oscillator routing and decoupling in KiCad. USB stackup pending. Do not fabricate.


## v0.40 placement correction draft - 2026-12-05
- Archived v0.39 Windows reports: 7 geometric violations (2 errors, 5 warnings), 68 unconnected pads, ERC and firmware PASS.
- R4 moved (119,110) to (120,110); C6 moved (113,115.5) to (112,114); Y1 reference moved from local (0,-2.8) to (0,3.4). These are provisional corrections for reported short, mask bridge and silk conflicts.
- No design-rule, pad, net, schematic, firmware or USB-C changes; no tracks added. Windows DRC and placement verification pending. Do not fabricate.


## v0.41 — Initial oscillator routing draft (2026-12-05)
- Baseline v0.40: zero reported geometric DRC violations, 68 unconnected items, ERC and firmware build pass.
- Added two 0.250 mm F.Cu segments connecting U1 pad 1 to Y1 pad 1 (XTAL1), approximately 6.872 mm total.
- Conservative planar pad clearance screening performed; not a KiCad DRC. Other trial oscillator routes rejected due to long detours. XTAL2, load capacitors, ground and decoupling remain pending.
- No changes to footprint, firmware, schematic or rules. USB stackup and licensing review remain pending. Not fabrication ready.
- Expected unconnected count 67, subject to Windows validation.


## v0.42 — Oscillator load routing draft (2026-12-05)
- v0.41 Windows reports: zero geometric DRC violations, 67 unconnected items, ERC and firmware build pass; overall DRC fails.
- Added three 0.250 mm F.Cu segments: Y1.1 to C6.1 (XTAL1, 4.504 mm) and Y1.3 to C7.1 (XTAL2, 3.500 mm). No vias.
- Conservative planar clearance screening including existing tracks; actual KiCad DRC pending. U1.2 to Y1.3 could not be routed by this method; oscillator grounding and decoupling remain pending. Expected 65 unconnected items.
- No footprint, placement, firmware, schematic or rule changes. USB stackup, ignored checks and licensing review pending. Not fabrication ready.


## v0.43 — Oscillator ground routing draft (2026-12-05)
- v0.42 Windows reports: zero geometric DRC violations, 65 unconnected pads, ERC and firmware build pass; overall DRC fails.
- Added five 0.250 mm F.Cu segments joining Y1.2 to Y1.4 (3.859 mm), Y1.4 to C6.2 (2.739 mm), and Y1.2 to C7.2 (6.024 mm). No vias.
- Preliminary planar clearance screening passed; KiCad DRC and ground-plane connectivity verification pending. Local ground network still requires connection to system ground. U1.2 to Y1.3 XTAL2 remains unresolved; review placement or layer transition before final routing.
- Expected 62 unconnected items, subject to KiCad connectivity calculation. No footprint, placement, firmware, schematic or rule changes. USB stackup, ignored checks and licensing review pending. Not fabrication ready.


## v0.44 — MCU supply routing draft (2026-12-05)
- v0.43 Windows reports: 0 geometric DRC violations, 62 unconnected pads, ERC and firmware build pass; overall DRC fails.
- Added three 0.250 mm F.Cu segments: U1.27 to C1.1 UCAP (3.838 mm), U1.31 to C2.1 5V (4.239 mm), C2.1 to C4.1 5V (3.000 mm). No vias.
- XTAL2 top-layer search failed; rejected 14.572 mm oscillator ground detour. Both remain pending; prioritize local placement and ground return review. No rule, placement, footprint, schematic or firmware changes.
- Preliminary clearance screening only; expected 59 unconnected items, actual KiCad validation pending. Ignored checks, USB stackup and licensing review remain open. Not fabrication ready.


## v0.45 — Supply routing continuation (2026-12-05)
- v0.44 Windows DRC: zero geometric violations, 59 unconnected pads. ERC and build pass per summary.
- Added four 0.250 mm F.Cu segments connecting U1.31 to U1.32 (0.800 mm), U1.4 to C3.1 (5.602 mm), R5.2 to R6.2 (3.000 mm), all 5V.
- Rejected 23.988 mm oscillator ground detour; XTAL2 and short ground return remain open. No placement or rule changes. Evaluate local oscillator redesign and ground vias next.
- Preliminary clearance screening only; target 56 unconnected items and zero geometric violations. KiCad validation pending. Not fabrication ready.


## v0.46 — Ground via fanout draft (2026-12-05)
- v0.45 Windows validation: 0 geometric DRC violations, 56 unconnected pads; ERC and firmware build PASS.
- Added seven GND vias (0.600 mm diameter, 0.300 mm drill) and seven 0.250 mm F.Cu fanout segments at Y1.2, U1.3, U1.28, C1.2, C2.2, C3.2 and C4.2.
- Existing B.Cu ground zone must be refilled and connectivity checked in KiCad. Preliminary clearance screening only; no claim of completed ground connectivity. XTAL2 remains open; no placement changes or rule relaxation. Not fabrication ready.


## v0.47 - Ground-plane validation correction
- v0.46 Windows reports: seven dangling GND vias, 56 unconnected items, ERC and firmware command PASS.
- Source B.Cu GND zone has no saved filled polygons; net 4 matches all seven vias.
- Add --refill-zones to PCB DRC command; requires a KiCad CLI version supporting that option. If unsupported, refill and save in PCB Editor and use the v0.46 validation script.
- No PCB geometry, manufacturing rules or warning severities changed.
- Pending Windows verification: zero dangling vias, zero geometric violations, target <=53 unconnected items. XTAL2 and ignored checks remain open.


## v0.48 — Extended ground fanout draft (2026-12-05)
- v0.47 Windows validation: 0 DRC violations, 40 unconnected pads; ERC and firmware build PASS.
- Added screened GND via fanouts for remaining ground pads; automatic zone refill retained.
- Existing B.Cu ground zone must be refilled and connectivity checked in KiCad. Preliminary clearance screening only; no claim of completed ground connectivity. XTAL2 remains open; no placement changes or rule relaxation. Not fabrication ready.


## v0.49 — USB-C configuration and connector supply draft (2026-12-05)
- v0.48 Windows DRC: 0 violations, 34 unconnected pads. Ground connectivity retained as validated baseline.
- Added CC1 J1.A5 to R1.1 (5.268 mm), CC2 J1.B5 to R2.1 (8.167 mm), and three 5V connections J1.A4–B9, A9–B4, A4–A9 (1.350, 1.350, 5.211 mm). CC tracks 0.250 mm; connector power tracks 0.200 mm (existing minimum).
- Preliminary conservative pad/track/via screening only; KiCad DRC and zone refill pending. Target 29 missing connections, zero geometric violations. Review connector power routing against future USB data routing and ground return. Longer supply routes deferred. No placement, firmware, schematic or rule changes. Not fabrication ready.


## v0.50 — 5V power distribution draft (2026-12-05)
- v0.49 DRC report: zero violations, 29 missing connections. Archive validation reports.
- Added four 0.250 mm F.Cu supply connections: J1.A4–C5.1, D1.5–U1.4, U1.4–U1.32, C3.1–J2.1. Preliminary geometric screening only; actual KiCad DRC and zone refill pending.
- Deferred J1–D1 and MCU–pull-up/ISP supply links to avoid committing longer routes before signal routing review. Target 25 missing connections, zero geometric violations and dangling vias. No schematic, placement, firmware or rule changes. Not fabrication ready.


## v0.51 — Remaining 5V distribution draft (2026-12-05)
- v0.50 reports: zero DRC violations, 25 missing connections, ERC and firmware build pass. Reports archived.
- Added three F.Cu 0.250 mm supply routes J1.A4–D1.5 (13.603 mm), U1.4–R5.2 (22.922 mm), R5.2–J3.2 (18.428 mm). Preliminary clearance screening only; review routing detours and signal access.
- XTAL2 top-layer route search failed; remains open. Target 22 missing connections, zero geometric violations and dangling vias; verify with automatic zone refill. No rule, schematic, firmware or placement changes. Not fabrication ready.


## v0.52 — SNES signal routing draft (2026-12-05)
- v0.51 validation: 22 missing connections, zero reported geometric DRC violations; archive reports.
- Added SNES_DATA U1.8 to J2.4 using 0.25 mm tracks and one 0.6/0.3 mm via; length 22.856 mm. Top-layer search failed for all three signals; CLK and LATCH remain open after limited bottom-layer search.
- Bottom-layer signal routing interrupts ground copper locally; refill and verify ground connectivity and return paths. Preliminary geometry screening only, not KiCad DRC. Target 21 missing connections, zero geometric violations, zero dangling vias, ERC/build pass. No rule or placement changes. Not fabrication ready.


## v0.53 — SNES routing draft (2026-12-05)
- v0.52 validation: 21 missing connections, zero reported DRC violations, ERC/build pass.
- 
- Target 21 missing connections, zero geometric violations and dangling vias. Preliminary clearance screening only; verify with KiCad zone refill and review ground return paths. No manufacturing rule changes. Not fabrication ready.


## v0.54 — Inward MCU escape routing (2026-12-05)
- v0.52 validation (unchanged in v0.53): 21 missing connections, zero reported DRC violations, ERC/build pass.
- SNES_CLK: 20.696 mm, via (122.9375, 121.35), bottom path [(122.9375, 121.35), (120.48285, 122.18521), (120.26696, 122.32946), (120.12271, 122.54535), (120.07206, 122.8), (120.75, 139.0)]
- SNES_LATCH: 30.267 mm, via (123.3375, 122.3), bottom path [(123.3375, 122.3), (129.09679, 125.45321), (129.21414, 125.64156), (130.365, 136.885), (130.365, 141.115), (127.135, 141.115), (124.75, 139.0)]
- Target 19 missing connections, zero geometric violations and dangling vias. Preliminary clearance screening only; verify with KiCad zone refill and review ground return paths. No manufacturing rule changes. Not fabrication ready.


## v0.55 — ISP signal routing (2026-12-05)
- v0.54 validation: 19 missing connections, zero reported DRC violations, ERC/build pass.
- SCK: 19.854 mm, via (128.15, 123.0625), bottom path [(128.15, 123.0625), (136.515, 108.325), (137.73, 107.0)]
- MOSI: 24.544 mm, via (128.8, 120.1625), bottom path [(128.8, 120.1625), (136.515, 105.785), (138.945, 105.785), (140.27, 107.0)]
- MISO: 26.954 mm, via (131.2625, 123.1), bottom path [(131.2625, 123.1), (128.15, 123.72794), (127.95683, 123.69929), (127.72785, 123.57689), (127.56313, 123.37619), (127.48776, 123.12772), (127.51321, 122.86933), (128.21313, 119.84881), (136.10762, 105.51192), (136.28413, 105.3523), (137.73, 104.46)]
- Target 16 missing connections, zero geometric violations and dangling vias. Preliminary clearance screening only; verify with KiCad zone refill and review ground return paths. No manufacturing rule changes. Not fabrication ready.


## v0.56 — RESET and HWB routing (2026-12-05)
- v0.55 Windows reports: 16 missing connections, zero DRC violations and footprint errors; ERC and firmware build commands passed. Five DRC and four ERC ignored checks remain for review.
- RESET U1.24 to R5.1: 6.604 mm, 0 new vias
- RESET U1.24 to J3.5: 10.768 mm, 0 new vias
- RESET J3.5 to SW1.1: 8.533 mm, 1 new vias
- HWB U1.13 to R6.1: 9.389 mm, 2 new vias
- HWB R6.1 to SW2.1: 9.517 mm, 0 new vias
- Target 11 missing connections, zero geometric violations and dangling vias. Preliminary approximate clearance screening only; verify with KiCad zone refill and review ground return paths. No manufacturing rule changes. Not fabrication ready.


## v0.57 — XTAL2 oscillator routing (2026-12-05)
- v0.56 Windows reports: 11 missing connections, zero geometric DRC violations; ERC and firmware build passed.
- XTAL2 U1.2 to Y1.3: 7.303 mm, two signal vias at (120.7375, 118.0) and (117.87218, 113.77782), 0.25 mm tracks, 0.6/0.3 mm vias.
- Rejected long top-layer detour; selected short two-layer candidate. Preliminary approximate clearance screening only; oscillator parasitics, ground return, under-package via suitability and actual KiCad DRC must be reviewed.
- Target 10 missing connections, zero geometric violations and dangling vias. No manufacturing rule changes. Automatic zone refill retained. Not fabrication ready.


## v0.58 — USB routing preparation (2026-12-05)
- v0.57 Windows reports archived: zero DRC violations, 10 missing USB connections, zero footprint errors; ERC and firmware build commands passed.
- Direct top-layer screening at provisional 0.25 mm width and 0.20 mm clearance found potential obstructions on 8 of 10 paths. See hardware/USB_ROUTING_ASSESSMENT_v0.58.md for endpoints, lengths, limitations and next steps.
- No PCB, schematic, firmware or manufacturing rule changes. Final differential width/gap pending PCBWay stackup. Target local USB corridor reorganization in v0.59; no fabrication release.


## v0.59 — USB placement evaluation and provisional local routing (2026-12-05)
- Retained R3/R4 positions: limited adjacent-pair placement search did not yield unobstructed routes. Identified VBUS obstructions at J1 and D1; power rerouting deferred.
- USB_DP D1.1 to D1.6: 2.275 mm, approximate minimum copper clearance 0.525 mm.
- USB_DM J1.A7 to D1.3: 4.786 mm, approximate minimum copper clearance 0.396 mm.
- Target 8 missing connections and zero geometric DRC violations; actual Windows validation pending. USB trace widths provisional pending PCBWay stackup. See hardware/USB_LOCAL_ROUTING_v0.59.md. Existing rules and automatic zone refill retained. Not fabrication ready.


## v0.60 — USB-C duplicate data pads (2026-12-05)
- v0.59 Windows reports: 8 missing connections, zero DRC violations; ERC and firmware build commands passed.
- Evaluated short paths on both layers for plated USB-C pads, and top layer for D1. No VBUS tracks removed; retaining power connectivity preferred.
- USB_DP J1.B6 to J1.A6: 1.595 mm, B.Cu, 0.25 mm width, no new vias.
- Target 7 missing connections; zero geometric violations, no missing power or ground connections. Preliminary approximate clearance screening only; actual KiCad DRC and zone refill pending. Bottom-layer signal paths interrupt ground locally; check return paths. USB geometry provisional pending stackup. No rules relaxed. Not fabrication ready.


## v0.61 — USB D− routing (2026-12-05)
- v0.60 Windows reports: 7 missing connections, zero geometric DRC and footprint errors; ERC and firmware build passed.
- USB_DM ('J1', 'B7') to ('J1', 'A7'): 1.595 mm F.Cu
- USB_DM ('D1', '3') to ('D1', '4'): 2.275 mm F.Cu
- 5V ('J1', 'A4') to ('J1', 'A9'): 5.336 mm B.Cu
- 5V D1.5 to J1.A9: 9.817 mm, one via at (114.2375, 119.0)
- Removed 10 existing VBUS segments; replacement supply routes added.
- Target 5 missing connections, zero geometric violations and no missing power or ground. Preliminary approximate copper screening only; KiCad DRC, hole clearances, ground return paths, and USB impedance remain unverified. No rule changes. Not fabrication ready.


## v0.62 — USB ESD and resistor routing (2026-12-05)
- v0.61 Windows DRC: zero geometric violations, five missing connections, zero footprint errors; ERC and firmware build passed.
- USB_DP J1.A6 to D1.1: 5.004 mm, F.Cu, 0 new vias
- USB_DP D1.6 to R3.1: 15.859 mm, F.Cu, 0 new vias
- Target 3 missing connections; unresolved routes retained. Preliminary approximate copper screening only, not actual KiCad DRC or impedance verification. Existing routing and manufacturing rules preserved. Not fabrication ready.


## v0.63 — Final USB connectivity routing (2026-12-05)
- v0.62 Windows reports: 3 missing connections, zero DRC violations and footprint errors; ERC and firmware build commands passed. Five DRC and four ERC ignored checks remain for review.
- USB_DM D1.4 to R4.1: 12.796 mm, 2 new vias
- MCU_DM R4.2 to U1.30: 7.363 mm, 2 new vias
- MCU_DP R3.2 to U1.29: 13.220 mm, 0 new vias
- Target 0 missing connections, zero geometric violations and dangling vias. Preliminary approximate clearance screening only; verify with KiCad zone refill and review ground return paths. No manufacturing rule changes. Not fabrication ready.


## v0.64 — Comprehensive rule audit (2026-12-05)
- v0.63 Windows reports archived: zero DRC violations, unconnected pads and footprint errors; ERC zero errors/warnings; firmware build command PASS. Configured checks only.
- Enabled all nine previously ignored rule categories as warnings for diagnostic audit; no exclusions added and all other settings preserved.
- DRC: footprint_filters_mismatch, footprint_type_mismatch, missing_courtyard, track_not_centered_on_via, tuning_profile_track_geometries (ignore → warning).
- ERC: footprint_filter, four_way_junction, simulation_model_issue, single_global_label (ignore → warning).
- PCB, schematic, firmware, custom rules and validation script unchanged. Preserve v0.63 as rollback baseline.
- Audit acceptance: zero missing connections and geometric regressions; inspect every new warning, correct or document justified dispositions before release. Windows audit not yet executed. USB impedance, electrical review, licensing and prototype testing pending. Not fabrication ready.


## v0.65 — Footprint courtyard correction (2026-12-05)
- v0.64 Windows audit: 14 missing courtyard warnings, zero unconnected pads and footprint errors, no ignored DRC/ERC categories; ERC and firmware build passed.
- Added 3.00 x 1.50 mm front courtyards to six resistors and seven capacitors (existing pad envelope 2.50 x 0.95 mm, nominal 0.25 mm margin). Added 5.60 x 8.20 mm courtyard to J3 assuming an unshrouded 2x3 2.54 mm header with nominal 5.08 x 7.62 mm body. Exact purchased part body/assembly clearance remains to verify.
- Created three project-local provisional footprint definitions and aligned schematic footprint assignments and PCB footprint identifiers. Existing pad positions, nets, tracks, vias, zones and rule settings retained. No physical placement changes.
- Windows validation pending: zero courtyard warnings/overlaps, zero unconnected pads, ERC/DRC/build pass. New overlaps must be corrected, not suppressed. Verify actual library matching and schematic-to-board associations before release. USB impedance, electrical verification, provenance and prototype testing remain pending. Not fabrication ready.


## v0.66 — Partial courtyard correction and library synchronization (2026-12-05)
- v0.65 Windows results: three courtyard overlaps (R1/J1, R2/J1, C3/U1), 14 local footprint mismatches, zero unconnected pads or footprint errors, zero ignored checks; ERC/build passed, DRC failed.
- Shift R1 from (108,114) to (108,113.75) mm and R2 from (108,126) to (108,126.25) mm; update their four attached top-layer track endpoints. Existing courtyard dimensions retained. Approximate clearance and courtyard screening passed for these two moves; no actual KiCad DRC available locally.
- Align all 14 embedded local footprint attributes with library type (SMD or through-hole). Regenerate three library definitions directly from representative PCB instances, preserving pad geometry and courtyard dimensions and normalizing reference/value strings and removing net assignments. Individual reference text placement overrides retained. Actual library mismatch results pending Windows validation.
- C3/U1 conflict remains: direct endpoint relocation search did not produce a clearance-safe solution. No C3 routing or placement changes. Next stage requires local rerouting.
- Expected: one remaining courtyard overlap, zero unconnected pads, no newly introduced copper violations. Library warnings targeted for elimination, not verified. All rules remain enabled; no manufacturing constraints relaxed. USB impedance, electrical verification, provenance and prototype testing remain pending. Not fabrication ready.


## v0.67 — C3 courtyard correction (2026-12-05)
- v0.66 Windows validation: one C3/U1 courtyard overlap, zero missing connections, zero footprint errors and no ignored DRC checks; ERC and firmware build passed. Archive all three reports.
- Move C3 from (120,124) to (118.25,124) mm; retain existing footprint and courtyard dimensions. Approximate C3-to-U1 courtyard gap 0.85 mm.
- Replace three attached F.Cu tracks: 5V from existing junction (120.75,119.775) to C3.1 (117.45,124), length 5.361 mm; C3.1 to J2.1 (116.75,139), length 15.016 mm; GND from C3.2 (119.05,124) to new via (119.05,125.1), length 1.100 mm. Replace original C3 ground via (121.7,124) with new via, same 0.6/0.3 mm dimensions. Track widths 0.25 mm.
- Preliminary conservative copper geometry and courtyard screening only; no KiCad DRC executed. Refill zones and validate on Windows. Preserve all other footprint positions, local libraries, rule settings, schematic and firmware.
- Target zero DRC/ERC violations, zero unconnected pads, zero ignored checks and firmware build PASS. C3 supply route length and ground return require electrical review; USB impedance and other release blockers remain. Not fabrication ready.


## v0.68 USB routing assessment
- v0.67 Windows validation passed all configured checks; reports archived.
- Measured USB signal tracks and vias; see docs/USB_ROUTING_REVIEW_v0.68.md.
- No geometry, firmware or rules changed; validated baseline retained.
- Next: evaluate paired series resistor placement and top-layer routing; stackup and impedance unverified.
- GitHub publication deferred by user; licensing/provenance and fabrication gates remain open.


## v0.69 — Firmware warning cleanup (draft)
- FW warning gate: zero compiler/linker warnings on a clean AVR build; no diagnostic suppression.
- Original Windows GCC 15.1.0 log archived; 23 warnings in LUFA.
- Device-only core and HID device class selected; HIDParser and unused host/class sources excluded from target.
- LUFA Events.h void event stub const attribute removed; upstream notices preserved. Fetch build applies same targeted patch.
- Validation captures firmware-build.log and records combined warning count; nonzero count fails build.
- Existing warning flags retained for isolated regression; stronger flags and -Werror deferred until clean Windows build.
- PCB, schematic, enclosure and application C sources unchanged; GitHub deferred. AVR compilation and PowerShell execution pending Windows validation.


## v0.70 - strict compiler diagnostics (draft)
- v0.69 Windows validation: ERC, DRC, firmware build PASS; compiler/linker warnings 0 (AVR-GCC 15.1.0). Archived evidence in validation/v0.69.
- All target C compilation uses -Werror; linker uses --fatal-warnings. Application objects additionally use -Wextra -Wformat=2 -Wshadow -Wundef -Wmissing-prototypes. Existing -Wall and -Wstrict-prototypes retained. No new suppression. Conversion diagnostics deferred to next incremental stage.
- Hardware, enclosure, LUFA source and application C source unchanged. Native AVR build and Windows validation pending; dry-run verifies flags only. GitHub deferred. Fabrication not approved.


## v0.71 - integer conversion diagnostics (draft)
- v0.70 Windows validation: ERC, DRC, firmware build PASS; zero compiler/linker warnings, zero unconnected pads and footprint errors. All 14 compilation units used -Werror; four application units used additional diagnostics; linker fatal warnings enabled. Reports archived.
- Add -Wconversion and -Wsign-conversion to four application objects only; retain all previous warnings and fatal linker flags. No new suppression.
- Explicitly narrow bounded gamepad bit mask and MCU reset register mask to uint8_t; no intended behavior change. Native GCC exhaustive gamepad test passed 65536 inputs under strict conversion diagnostics. AVR target compilation, flag propagation and hardware behavior pending Windows/physical validation.
- Hardware, enclosure, LUFA and validation scripts unchanged. GitHub publication deferred; USB optimization, stackup, enclosure fit, licensing and fabrication gates remain open.


## v0.72 - LUFA conversion compatibility
- v0.71 Windows ERC/DRC passed; firmware failed with 33 conversion diagnostics in LUFA headers.
- Explicit register and endpoint conversions and audio inline conversions; no diagnostic suppression. Preserve upstream notices. Reapply patches on fresh LUFA checkout.
- Validation reports count errors and warnings separately (combined compiler/linker categories), and both gates require build success.
- Native exhaustive mapping regression passed; Windows AVR-GCC and PowerShell validation pending. v0.70 remains rollback baseline. Hardware, enclosure and compiler flags unchanged. GitHub deferred.


## v0.73 — Incremental USB routing (2026-12-05)
- v0.72 Windows validation passed all five gates; archived reports. Preserve v0.72 as rollback.
- R3 moved from (119, 107) to (121.5, 107) mm without rotation. R4 and all other components remain unchanged. Replaced 9 top-layer segments with 10 top-layer segments, maintaining both D+ net endpoints. No vias added or removed. R3 courtyard remains 3.00 x 1.50 mm; nearest screened courtyard gap 0.50 mm (C4).
- MCU-side mismatch 5.857 -> 3.494 mm; total planar mismatch 9.138 -> 8.871 mm. Four signal vias unchanged.
- Preliminary screening only; KiCad DRC/ERC, build, ground continuity, impedance, mechanical fit and hardware tests pending. No fabrication release. See docs/USB_ROUTING_v0.73.md. All previous requirements retained; GitHub deferred.


## v0.74 — C4 silkscreen correction (2026-12-05)
- v0.73 Windows validation: ERC and firmware build PASS, zero compiler/linker warnings and errors, zero unconnected pads and footprint errors; DRC FAIL solely due to one silk_over_copper warning at C4 reference (123,107) and R3.2 (122.3,107). Four reports archived in validation/v0.73.
- Relocate C4 F.SilkS reference from local (0,-2) to (2.5,-2), absolute (125.5,107) mm. Retain font and thickness. No other board text, placement, copper, vias, zones or rules changed. Preliminary bounding-envelope screening only; exact glyph/mask clearance and library match require KiCad validation.
- Retain v0.73 routing improvement; v0.72 remains last fully clean rollback baseline. D- routing and impedance/stackup, enclosure fit, electrical review and prototype testing remain open. GitHub deferred. No fabrication approval.
- Acceptance: zero DRC/ERC violations, zero unconnected pads and footprint errors, zero compiler/linker errors and warnings, successful build.


## v0.75 — MCU-side D− via reduction (2026-12-05)
- v0.74 Windows reports PASS all five checks, zero DRC/ERC violations, no ignored checks, zero unconnected pads and footprint errors. All four reports archived.
- Replace MCU_DM three segments and two vias with 11 0.25 mm top-layer segments. No component position or other net changes. MCU mismatch 3.494 -> 0.561 mm; complete planar mismatch 8.871 -> 4.816 mm. USB signal vias 4 -> 2. Minimum preliminary copper clearance 0.2149 mm. See docs/USB_ROUTING_v0.75.md.
- KiCad zone refill/DRC/ERC and Windows build pending. R4 relocation deferred, upstream D− routing, differential impedance, reference plane, mechanical fit and prototype verification still open. No fabrication approval; GitHub deferred. Preserve v0.74 as rollback.


## v0.76 — USB routing feasibility and audit (2026-12-05)
- v0.75 Windows validation: all five checks PASS; zero DRC/ERC violations, unconnected pads, footprint errors and compiler/linker diagnostics. Four original reports archived.
- Bounded fixed-placement and paired upstream route searches did not yield a practical via-free candidate. Reject long D− detour and marginal D+ shortening; keep validated v0.75 copper unchanged. No fabrication approval.
- Added standard-library Python USB planar track audit, checked against v0.74 and v0.75 and a negative disconnection test. Both A/B complete planar mismatches 4.816 mm; MCU mismatch 0.561 mm; two signal vias remain. See docs/USB_ROUTING_v0.76.md and validation/v0.75/usb-routing-audit.json.
- v0.76 tooling/documentation only; board, firmware, enclosure, schematic and constraints byte-identical. Differential impedance, actual filled ground reference, placement refinement, mechanical fit and hardware test remain open. PCBWay stackup pending; GitHub deferred.


## v0.77 — USB impedance and ground-reference review (2026-12-05)
- v0.75 remains validated hardware/firmware baseline; v0.76 and v0.77 preserve design bytes. Prior reports already archived; no new Windows validation or hardware test performed.
- Added standard-library reference screen and JSON evidence; one unfilled bottom GND zone, no explicit stackup or top GND zone. Preliminary projected interruption and opposite-trace proximity measurements are screening only, not actual plane or impedance verification.
- Ideal uniform microstrip sensitivity 148.4–161.5 ohm for explicitly hypothetical stackup and gap; no claim of actual impedance. 90 ohm nominal target remains open. Preserve standard two-layer 1.6 mm design intent and approved clearances pending PCBWay response; no layer/thickness changes without approval.
- Added review and vendor inquiry draft (not sent). Next gate: actual filled ground-plane inspection, vendor stackup/geometry/cost confirmation and electrical/mechanical review. No fabrication approval. GitHub publication deferred; provenance/VID/PID and physical testing gates remain open.


## v0.78 — Local USB ground-reference candidate (2026-12-05)
- Add localized F.Cu GND zone (22 x 21 mm nominal outline) and two 0.60/0.30 mm ground stitching vias at (115.2375,120.15) and (120.8209,112.6163). Existing B.Cu GND zone and all signal copper, components, firmware, enclosure, stackup and manufacturing constraints unchanged. No saved filled copper.
- Preliminary geometry screen passes for candidate vias; nearest ground-via center distances 4.575/3.997 -> 1.020/2.000 mm. USB endpoint path audit exactly unchanged (0.561 mm MCU-side and 4.816 mm total planar mismatch, two signal vias). This is not impedance or filled-plane verification.
- v0.75 remains validated rollback; v0.78 actual refill/DRC/ERC/build and visual ground/thermal/ESD/crystal review pending. PCBWay stackup, 90-ohm nominal impedance, prototype, enclosure fit, provenance and VID/PID remain open. No fabrication approval; GitHub publication deferred.


## v0.79 — Ground thermal correction candidate (2026-12-05)
- Archive v0.78 reports: 4 F.Cu starved_thermal errors (U1.3, J1.A1 and two J1.SH); 0 unconnected pads/footprint errors, ERC/build PASS and 0 compiler/linker diagnostics.
- Append two F.Cu-only custom connection rules: solid U1.3; no direct front-zone connection for J1.A1 and two SH slots at X=105.12 mm. Preserve B.Cu thermal settings, minimum 2 spokes, error severity, clearances, all other pads, copper tracks/vias, zone outlines, firmware and enclosure. PCB bytes unchanged but refill copper will differ. Coordinate filter must be reviewed if J1 moves. This is a physical connection-style change, not a DRC suppression.
- Static board pad matching and archive checks pass. KiCad custom-rule syntax/evaluation, actual refill, DRC/ERC/build and visual ground/solderability/return-path review pending; direct front connector ground paths reduced, so review ESD/shield return. v0.75 remains validated rollback. PCBWay stackup, differential impedance, enclosure fit, prototype testing, provenance/VID/PID unresolved; no fabrication approval, GitHub deferred.


## v0.80 - Filled ground-plane evidence capture (2026-12-05)
- v0.79 Windows validation: all five checks PASS, zero DRC/ERC violations, ignored checks, unconnected pads, footprint errors and compiler/linker diagnostics. Archive four original reports. v0.79 is the validated rollback baseline.
- Preserve all PCB, schematic, project settings, custom rules, firmware and enclosure bytes. Source PCB has two GND zone outlines but no saved filled polygons. Add standalone capture-ground.ps1 to refill/save a separate hardware copy and retain DRC, hashes and polygon audit. Existing validate.ps1 unchanged.
- Add Python standard-library ground fill screen for polygon areas/records, opposite-layer USB projected coverage and two stitching via annulus samples. Four synthetic tests pass; unfilled active board correctly rejected. No actual ground continuity, impedance, island or solderability approval. KiCad and Windows PowerShell unavailable here; Windows capture and manual ESD/shield/crystal/ground review pending. See docs/GROUND_FILL_REVIEW_v0.80.md. PCBWay stackup, mechanical fit, manufacturing outputs, licensing/VID/PID and prototype gates remain open. No fabrication approval; GitHub deferred.


## v0.81 — Upstream USB ground-reference candidate (2026-12-05)
- Archive all four successful v0.80 filled review files, verified by manifest/hash and independent fill audit. Baseline v0.80 (v0.79 design) has zero filled DRC violations, zero unconnected pads and zero footprint errors. MCU-side projection 100%, USB_DM upstream top projection 5.408/10.856 mm.
- Replace one B.Cu 5V segment with three 0.25 mm segments between same endpoints; length 8.717 -> 9.662 mm. No USB, via, footprint, zone, rule, schematic, firmware or enclosure changes. Preliminary screened copper clearance 0.306 mm. Modeled D− top centerline clearance overlap 2.473 -> 0.662 mm; potential net baseline sample coverage opportunity 1.082 mm, not actual fill prediction.
- Endpoint USB audit unchanged. Require Windows validation and saved zone capture; compare actual USB_DM coverage, preserve MCU-side 100% and no USB_DP regression. Review topology, thermal spokes, ESD/shield and crystal regions. Retain v0.80 as rollback. PCBWay impedance stackup, enclosure, manufacturing, prototype, licensing and VID/PID gates open. No fabrication approval; GitHub publication deferred.


## v0.82 - ESD and shield return review (2026-12-05)
- Archive eight verified v0.81 validation files; v0.81 remains validated hardware/firmware baseline. DRC/ERC/build pass, zero diagnostics, independent filled audit matches, all hashes verified.
- D1.2 direct F.Cu GND track 1.10 mm x 0.25 mm to 0.60/0.30 mm via; saved zone annulus samples 30/32 F.Cu, 32/32 B.Cu. Eight J1 ground/shield PTH pads show nonzero bottom mid-annulus and external contour polygon samples; three deliberate front exclusions retained. No additional via selected: exploratory candidates farther than existing direct ground via, no demonstrated improvement.
- Add standard-library ESD/shield audit, tests and engineering report. Four unit tests pass and unfilled board rejected. Samples are screening only, not ESD immunity, thermal spoke counts or electrical return-path verification. Preserve board, rules, schematic, firmware and enclosure byte-for-byte. No fabrication approval; GitHub deferred. Next crystal/load-capacitor circuit review, stackup/impedance and mechanical/manufacturing/physical testing gates remain open.


## v0.83 — Crystal oscillator review (2026-12-05)
- Validated v0.81 geometry preserved; verified filled PCB and source hashes. Added repeatable crystal audit and four passing unit tests; rejects missing ground fill.
- Y1 generic pad geometry differs from candidate Abracon ABM3B Rev U recommended land pattern (1.60 x 1.30 vs 1.80 x 1.20 mm, pitch 3.30 x 2.00 vs 4.00 x 2.40 mm). Pins 1/3 oscillator, 2/4 GND match. Manufacturing hold: select exact orderable 16 MHz crystal, confirm recommended land pattern, correct footprint/routing and validate.
- C6/C7 18pF_TBD remain provisional C0G/NP0. For candidate 12 pF CL and assumed 3 pF effective parasitic, 18 pF each is plausible, not measured. No MPN selection or BOM approval. Verify fuses/mode, startup margin, drive, frequency and USB function on hardware.
- XTAL1/XTAL2 MCU-to-crystal planar lengths 6.872/7.303 mm; XTAL2 5.103 mm B.Cu and two vias. 3.743 mm of USB_DM B.Cu centerline beneath nominal crystal body, a potential noise concern. Next: part-specific footprint and coordinated short oscillator layout, preserve USB and ground coverage. No fabrication approval, no GitHub change; impedance, mechanical, manufacturing, licensing and VID/PID gates open.


## v0.84 — Crystal land pattern candidate (2026-12-05)
- Selected ABM3B-16.000MHZ-12-B3Y-T as engineering candidate; local Rev U land pattern and schematic assignment updated; provisional 18 pF C6/C7 retained.
- Adjusted oscillator endpoints and C7 ground path; same-layer attempt not adopted, two XTAL2 vias and under-crystal USB trace remain. USB routing audit unchanged. Static clearance screen 0.214605 mm; actual filled DRC/ERC/build and ground coverage pending. No fabrication or GitHub approval. See v0.84 engineering report.


## v0.85 — Local oscillator ground candidate (2026-12-05)
- Archive eight verified v0.84 reports; v0.84 validated rollback. Added two local GND traces/vias C6.2 and Y1.4, no existing design copper removed; minimum conservative via copper margin 0.300 mm, new trace clearance 0.668 mm or greater. No USB/XTAL signal geometry, footprint, project/rules, schematic, firmware or enclosure changes.
- Fixed-neighbor via-free XTAL2 attempt unsuccessful; rejected under-body USB D- detour due to modeled ground reference regression. Two XTAL2 vias and under-body route remain.
- Added saved-fill local-ground audit and static screen evidence; old-fill overlay synthetic test only, actual candidate DRC/ERC/build/fill and coverage pending. Retain manufacturing constraints, no fabrication approval, GitHub deferred; see engineering report.

## v0.86 — MCU clock, fuse and programming review (2026-12-05)
- Archive nine v0.85 Windows reports; all five gates pass, zero DRC/ERC/diagnostics/unconnected/footprint errors, no ignored checks. Four capture hashes and independent ground-fill and oscillator audits match. v0.85 validated design baseline; both new via annuli 128/128 and original stitches 128/128, USB ground coverage unchanged from v0.84.
- Preserve hardware, schematic, firmware, project and rules, enclosure byte-for-byte. Review ATmega16U2 rev A/B full-swing >8 MHz erratum: choose 16 MHz low-power crystal mode. Existing firmware prescaler /1 and LUFA auto PLL with 16 MHz input consistent with datasheet. No actual clock or PLL test.
- Candidate fuses only: low FF, high D9, extended F8 ISP-only or F0 conditional DFU (BOD code 000, nominal 4.3 V). Preserve ISP/reset; BOOTSZ=00 reserves 4096 bytes, BOOTRST unprogrammed. No write/erase/lock operation authorized; verify device revision, supply margin, readback, bootloader and recovery plan first. BOD threshold tolerance does not guarantee speed-grade margin. No factory DFU assumption or approved boot image.
- Add offline fuse/HEX decoder, six regression tests, programming review and historical HEX boundary audit. Historical HEX 4304 bytes below 0x3000; latest build HEX not uploaded. Actual fuse readback, hardware oscillator/PLL/USB/DFU tests remain pending. PCBWay stackup/impedance, mechanical, manufacturing, prototype, provenance and VID/PID gates open. No fabrication approval; GitHub deferred.

## v0.87 — USB power and decoupling review (2026-12-05)
- Preserve v0.85 validated PCB/schematic/firmware/rules/enclosure. Add offline power path audit, five regression tests and power engineering review. Nominal direct VBUS caps 5.0 uF, C1 UCAP 1 uF separately; exact MPN, ±10% UCAP tolerance/effective capacitance and inrush validation pending. C5 4.7 uF provisional; reconcile datasheet 10 uF recommendation with USB inrush before increasing.
- U1 VCC, UVCC, AVCC direct 5V; datasheet §2.2.3 recommends AVCC low-pass for PLL/comparator; evaluate filtered candidate and local decoupling placement. 16 MHz rated VCC >=4.5 V; USB low-power port may be 4.4 V, and BOD tolerance not adequate guarantee. Resolve power/clock operating envelope before fabrication, no universal USB compliance claim. Model VBUS path to MCU ~3.84–5.06 mV trace-only at hypothetical 100 mA, excludes return/cable/contacts/vias/load sharing. Duplicate 5V segment identified, deduplicated for screen; physical cleanup pending.
- 100 mA firmware descriptor; no application suspend handler/sleep, LUFA automatic PLL suspend alone not sufficient evidence of 2.5 mA bus suspend limit. Measure total board/controller current, evaluate low power design. J3.2 hardwired to VBUS: never power through ISP and USB simultaneously; programmer sense-only when host supplies, USB disconnected when externally powering. No physical tests performed. See docs/POWER_SUPPLY_REVIEW_v0.87.md. No fabrication approval; GitHub deferred. Next v0.88 AVCC filter, decoupling and supply operating-envelope candidate.

## v0.88 — Staged AVCC decoupling layout candidate (2026-12-05)
- Relocate C4 100 nF to (121.75,114.5), 90 degrees; retain direct 5V assignment, connect U1.32 directly and C4.2 to existing GND via (120.8209,112.6163). Supply path 8.039 -> 1.546 mm; ground via approach 0.900 -> 1.427 mm. Retain all vias and zones, remove duplicate 5V segment only plus old C4 connections. No USB/XTAL signal, schematic, rules, firmware or enclosure changes. Static minimum local copper clearance 0.383 mm; courtyard/silk screen preliminary; actual KiCad fill/DRC/ERC pending. Update power regression test to use historical baseline and new active board separately. See docs/DECOUPLING_LAYOUT_CANDIDATE_v0.88.md and validation/v0.88 evidence.
- AVCC low-pass filter not implemented: evaluated Murata BLM18PG221SN1D 220 ohm at 100 MHz, 0.10 ohm max DCR candidate; bounded fixed-neighbor layout search did not establish a complete filter route. No FB1 or separate AVCC net adopted, no BOM change. Continue filter placement and electrical review; validate noise/ripple, DC drop and resonance before fabrication. 16 MHz voltage envelope remains unresolved for all USB ports; controlled prototype only with measured 4.5–5.5 V rails and safe isolated supply procedures. No new fuses, sleep behavior or power architecture change.
- Require fresh Windows standard and filled validation with no USB ground coverage regression, all four audited via annuli retained and power graph checks. v0.85 validated hardware rollback baseline. PCBWay impedance, mechanical fit, manufacturing, prototype and licensing/VID/PID gates still open. No fabrication approval; GitHub deferred.


## v0.89 - Orphaned C4 ground via removal (2026-12-05)
- v0.88 Windows standard and filled DRC FAIL: one `via_dangling` warning at (124.700,109.000), no other violations, no unconnected pads/footprint errors; ERC/build and compiler diagnostic checks PASS. Archive all eight submitted files in validation/v0.88/windows; independent audits agree, USB projection unchanged from v0.85. Capture manifest unavailable.
- Remove exactly one GND via UUID 752e44d9-cb36-4772-bd00-abbd28341e3d. Preserve every other PCB record, C4 optimized placement/routing, all signal traces, zones, rules, schematic, firmware and enclosure. USB endpoint audit identical; power audit identical except hash, C4 supply path 1.546417 mm, zero duplicate segments. Update active-board power regression and add orphan-removal guard. See v0.89 evidence and docs/VIA_CLEANUP_v0.89.md.
- Pending actual Windows DRC/ERC/build, saved fill and no-regression coverage validation. No change to AVCC direct supply or unresolved 16 MHz voltage envelope, suspend power, PCBWay stackup/impedance, mechanical, manufacturing, physical testing, licensing/VID/PID gates. v0.85 remains validated hardware rollback. No fabrication approval; GitHub deferred.


## v0.90 - Dedicated AVCC filter schematic proposal (2026-12-05)
- v0.89 validated hardware baseline: archive ten user-submitted Windows reports, all five gates PASS, zero DRC/ERC/diagnostics/unconnected/footprint errors, no ignored checks; four source/capture SHA-256 hashes and three independent engineering audits match.
- Preserve active schematic, PCB, BOM, libraries, rules, firmware and enclosure byte-for-byte. Add separate unreleased editable KiCad AVCC filter schematic proposal with FB1 BLM18PG221SN1D, AVCC_FILTERED labels for U1.32/C4.1, 5V input, C4.2 GND; static label/wire checks only, no proposal ERC or routed PCB. Provisional footprint and separate BOM delta.
- Bounded fixed-neighbor all-top and two-layer placement searches did not establish accepted complete route. No hardware filter implemented. Continue coordinated local placement/routing with no USB reference regression; retain validated C4 connection and existing manufacturing constraints. See v0.90 engineering report and evidence.
- Voltage envelope, effective capacitance/filter characterization, suspend current, inrush, PCBWay stackup/impedance, mechanical/manufacturing/physical verification, licensing and VID/PID gates remain open. No fabrication approval; GitHub deferred.


## v0.91 - AVCC proposal project configuration (2026-12-05)
- Archive v0.90 ERC report verbatim: 40 warnings (22 symbol, 18 footprint), zero errors, four ignored checks. Missing matching project file is likely cause; real ERC rerun required.
- New isolated avcc-v0.91 project, schematic identical to v0.90, project configuration cloned from validated v0.89 with filename adjusted, strict ERC policy and zero exclusions retained. Existing local library paths resolved; standard KiCad footprint availability requires actual installation. Add static project audit and strict Windows proposal capture script.
- Correct prior routing screen to use filled courtyard bounding boxes. Reject under-MCU top bead placement (125,119.5); two bounded corrected searches did not establish complete route. No PCB/active schematic/firmware/BOM/rule change. Dedicated AVCC filter and coordinated layout remain pending.
- Preserve v0.89 validated rollback baseline. Supply voltage envelope, filter characterization, suspend current, impedance, enclosure, manufacturing, prototype testing, licensing/VID/PID remain open. GitHub deferred; no fabrication approval.


## v0.92 — Isolated AVCC PCB routing candidate (2026-12-05)
- Archive two v0.91 Windows proposal validation files; verified five SHA-256 hashes, ERC exit 0 and zero messages/ignored checks.
- Isolated avcc-v0.92 matching schematic/project/PCB/custom rules. FB1 top (119,119.5) 270°, C2/C4 fixed, AVCC_FILTERED distinct from 5V. Two new 0.60/0.30 mm vias, 0.25 mm traces, short C4 path 1.546417 mm retained. Static minimum delta copper clearance 0.223144 mm; opposite-layer USB projection guard 2.684273 mm from new copper to centerline. USB endpoint audit unchanged; no guarantee of filled reference or physical behavior.
- Candidate power endpoint graph connects every 5V pad to VBUS and all three filtered pads to bead output; actual KiCad DRC/ERC/refill/parity and local oscillator/noise review pending. Provisional bead footprint/MPN remain engineering candidates. Separate Windows capture script. Keep active v0.89 PCB, schematic, BOM, firmware, rules and enclosure unchanged; no fabrication approval.
- User identifies restored Fiverr files New_Library.kicad_sym and SNES_CONN.kicad_mod. Bytes not available; compare pin map, mechanical footprint, provenance and license before incorporation. Existing Nintendo library licensing gate, VID/PID, voltage envelope, suspend current, impedance, enclosure, fabrication and physical verification remain open; GitHub deferred.


## v0.93 — Fiverr connector library candidate (2026-12-05)
- User supplied restored `New_Library.kicad_sym` and `SNES_CONN.kicad_mod`; originals now available and archived byte-for-byte with SHA-256 evidence. User requires reversed pad numbers 1↔7, 2↔6, 3↔5, 4 unchanged. Corrected number-only file verified against prior delivered correction. No independent physical mapping claim.
- Separate connector-v0.93 candidate local symbol and footprint: new rectangular project-specific symbol preserving all existing J2 pin roles and wire endpoints; only J2 embedded definition/library identifiers changed in isolated schematic. Corrected Fiverr land pattern keeps round 2.3 mm pads and 1.3 mm drills, adds provisional courtyard from supplied outline and pin 1 mark. No confirmed fab outline or actual dimensions, license or 3D model. Source includes generic KiCad-derived description; obtain provenance and redistribution permission. Do not relabel third-party material as CC BY 4.0.
- Static fit: at (143.25,139), rotation 180°, all seven corrected pad centers match active J2, but outline faces interior rather than original south edge. Unrotated pin 4 is displaced 2.5 mm; other pins reverse. Do not mirror or rotate production connector without physical mating-side, pin continuity, drill clearance, housing and enclosure verification. No PCB change. Candidate ERC requires Windows run; no DRC/physical proof.
- Preserve all active v0.89 hardware/firmware and v0.92 isolated AVCC PCB bytes; AVCC candidate DRC/refill/parity still pending, no AVCC reports uploaded. Add static audit, regression tests and strict isolated connector ERC capture script. Existing Nintendo material remains in active/historical files; licensing, VID/PID, voltage envelope, suspend current, impedance, enclosure and fabrication gates remain open. GitHub deferred; no fabrication approval.


## v0.94 — Mirrored SNES connector candidate (2026-12-05)
- User explicitly requires mirror instead of 180-degree rotation. Supersedes v0.93 rotation proposal. Reflect corrected pad/outline geometry left-to-right about local X=13.25 mm (x_new=26.5-x_old; y unchanged), retain F.Cu, 0-degree placement at existing J2 anchor (116.75,139). All seven numbered pad centers align exactly; body outline remains toward +Y/south. Retain pin map, readable text, pad dimensions and drills; no second pin renumbering.
- Separate connector-v0.94 candidate, original v0.93 preserved. Root connector validation script targets mirrored proposal. Active v0.89 PCB/schematic/firmware and separate v0.92 AVCC candidate unchanged. Physical connector measurements, continuity, enclosure fit, licensing and actual KiCad ERC/DRC remain pending; no fabrication approval, GitHub deferred.


## v0.95 — Mirrored connector PCB integration candidate (2026-12-05)
- Integrate v0.94 mirrored footprint and its matching schematic into an isolated candidate from the validated v0.89 board. Keep F.Cu, 0 degrees, anchor (116.75,139), all 7 pad centers and nets, all 154 track segments and 30 vias. J2 pin 7 connects through the bottom GND zone; verify fresh fill. Pin numbering correction and horizontal reflection must not be undone.
- Candidate-local library tables and BOM updated; no Nintendo library registration in candidate schematic/PCB. Preserve historical originals and active hardware; legal provenance and redistribution clearance pending.
- Candidate retains 2.3 mm circle pads and 1.3 mm drills from Fiverr, rather than original 2.5 x 3.5 mm oval pads and 1.5 mm drill. Physical fit, mating direction, housing dimensions, continuity, enclosure clearance and assembly require verification. Candidate courtyard is provisional.
- New isolated Windows validation script runs ERC and filled DRC with unchanged rules, captures hashes, and runs ground/oscillator/power audits. No v0.94 connector ERC evidence or v0.92 AVCC PCB validation received. Keep candidates separate until validated. Active v0.89 hardware unchanged; GitHub deferred; fabrication not approved.

## v0.96 — Combined connector and AVCC clearance correction (2026-12-05)
- Archive all eleven v0.95 Windows uploads unchanged. Verify 21 connector source file hashes, two connector report hashes, four AVCC source hashes and both filled PCB hashes; reproduce three connector audits and independently regenerate two AVCC geometric audits. Connector ERC/DRC pass; AVCC ERC passes, DRC fails one 0.0825 mm clearance against 0.200 mm rule (U1 pad 32 versus old UVCC-to-C2 trace); neither design has unconnected pads. Prior static screening missed a retained track when a pad was reassigned to a different net.
- Isolated combined-v0.96 candidate: use validated v0.95 J2 geometry, corrected numbering, horizontal mirror, F.Cu, 0° at (116.75,139); retain seven pad centers/nets and original 1.3 mm drill, provisional physical fit. Apply v0.92 FB1/AVCC filter and replace one 4.238680 mm 5V segment (U1.31 to C2.1) with three 0.25 mm F.Cu segments totaling 4.284712 mm. New path (124,115.8375) -> (123.575,114.3) -> (122.525,112.75) -> (122.2,112). Screen all different-net copper pairs involving filtered net or new route; min 0.216235 mm against 0.200 mm. No USB/oscillator segment changes, no new vias relative to AVCC candidate. C4 path remains 1.546417 mm. Source contains 161 segments and 32 vias. Static screen is not actual KiCad DRC; filled zones and parity require fresh review.
- Match 22 schematic component references, footprint IDs, values and explicit instance links, plus four board-only mounting holes. Repair 18 previously missing/inconsistent PCB instance paths in combined candidate only; no electrical geometry change from these metadata edits. No Nintendo library identifier in combined schematic, PCB or local tables. Preserve legacy material and active v0.89 hardware unchanged. Include revised BOM, new filtered-supply audit, 43 regression tests and isolated Windows validation with schematic parity; real parity, ERC, filled DRC and USB projection verification pending. No rule suppressions.
- **Connector licensing resolved based on owner confirmation:** owner commissioned and paid for Fiverr files, confirms necessary rights and authorizes CC BY 4.0 for SNES connector symbol, footprint, and corrected/mirrored derivatives, consistent with hardware license. Record Akerasoft 2026 attribution, SPDX, CC license links and original Fiverr provenance in separate license notice and library metadata. Keep original files unchanged; unrelated symbols in supplied library and Nintendo-derived historical material are outside this authorization. No independent legal review or public redistribution approval of legacy files. GitHub publication deferred.
- Physical continuity, pin drill/connector body dimensions, enclosure fit, FB1 footprint and filter characterization, supply-voltage envelope, USB suspend current, PCBWay stackup/impedance, VID/PID authorization and fabrication/physical testing remain open. Retain v0.89 active rollback and v0.95 connector-only validated candidate. No fabrication approval.

## v0.97 — Schematic-to-PCB net synchronization (2026-12-05)
- Archive all four v0.96 Windows files unchanged; verify 23 source hashes, both report hashes and filled PCB hash; regenerate three engineering audits and USB routing audit. Physical DRC/connected pads and ERC pass; 107 net_conflict parity warnings (89 root-sheet slash differences and 18 missing named no-connects).
- Isolated combined-v0.97 candidate: apply exact schematic names from report to all 107 pad instances. Preserve all 20 routed net IDs and introduce 18 unique isolated no-connect nets (38 total). Verify all non-net PCB records identical, 161 segments and 32 vias unchanged. Update both zone names and two ground-specific custom rule conditions to /GND; no severity/clearance changes. Schematic, libraries, BOM and geometry unchanged.
- Update eight net-dependent audit utilities using known root-sheet aliases only; reject canonical collisions, preserve historical audit output keys. Verify previous filled-board audits unchanged and synthetic alias-only fill parsing; no actual v0.97 refill, ERC/DRC or parity execution in this environment. Run retargeted validate-combined-pcb.ps1 on Windows.
- Active v0.89 hardware retained pending zero-warning combined verification. Owner-confirmed CC BY 4.0 connector license, horizontal mirror, physical fit/continuity, supply voltage, suspend, impedance, VID/PID, fabrication and historical licensing gates carry forward. GitHub deferred; fabrication not approved.


## v0.98 — Active hardware promotion (2026-12-05)
- Archive all seven v0.97 Windows uploads; 23 source hashes, filled board and two report hashes match; independently reproduced all three JSON audits. Actual v0.97 ERC, DRC and schematic parity pass with zero violations, unconnected pads, footprint errors or ignored checks.
- Promote exact validated board, schematic, project, rules, library tables and library files into active hardware. Preserve full historical v0.89 hardware snapshot at design-candidates/rollback-v0.89, and keep all prior candidates. Active BOM_v0.98.csv is identical to validated BOM_v0.96.csv. No copper, placement, schematic, firmware or enclosure macro changes.
- Remove legacy Nintendo registration and material from active hardware directory; historical material remains, subject to original license and not approved for publication. Owner-authorized CC BY 4.0 mirrored connector remains F.Cu, 0 degrees, corrected pin map.
- Standard validate.ps1 now includes schematic parity; capture-ground.ps1 includes parity, saves diagnostic manifest even on DRC failure, and runs ground-fill, oscillator and combined-power audits on successful review copy. Historical audit comparisons explicitly use the fixed v0.89 snapshot. Repeat Windows checks on promoted directory.
- FreeCAD enclosure macro remains unchanged; generate FCStd, STEP, Base.stl and Lid.stl by executing macro. User requested generation instructions; physical fit and connector cutouts remain unverified. Supply voltage, suspend current, PCBWay stackup, VID/PID, fabrication and physical validation remain open. GitHub deferred. No fabrication approval.


## v0.99 — Photo-estimated SNES enclosure revision (2026-12-05)
- User supplied original FreeCAD model and six connector photos, requested provisional 3D estimate and application to enclosure. Archive original FCStd, validate its three BREP solids, use known 26.5 mm outer-pad span as scale reference; no manufacturer drawing or physical measurement. Nominal connector flange 39 x 14 x 1.5 mm, body width 36 mm, body height 12 mm, total depth 12 mm incl flange, pin-to-face offset 14 mm assumed. Rectangle envelope only; no accurate mating cavity or pins.
- Keep 65 x 60 x 25 mm enclosure, PCB origin, mounts, original lid/branding and USB opening. Replace front window with 43 x 16.4 mm open-top notch (x11..54, z6.6..23); nominal connector face setback 4.5 mm, nominal lid gap 1.4 mm. At upper estimated flange height gap only 0.4 mm; actual seating height and plug insertion remain unverified. USB opening alignment remains provisional. No PCB placement changes.
- Export revised actual BREP base, original lid, nominal envelope and reference assembly STEP via OpenCascade; base/lid STL watertight, valid single solids and reimport checks pass; six envelope/PCB/base/lid volumetric intersections zero. Macro updated, syntax checked, not executed in FreeCAD locally; preserve prior macro. No complete populated board collision or print-strength verification. See docs/ENCLOSURE_MECHANICAL_v0.99.md and validation/v0.99/mechanical-audit.json.
- Active hardware, schematic, project, rules, BOM, firmware and validation scripts byte-identical to v0.98. Windows validation of promoted active directory still pending. Measure connector/plug and verify physical fit, continuity, print coupon, USB-C alignment and hardware clearances. Prior voltage, suspend, impedance, VID/PID, historical licensing and fabrication gates unchanged. GitHub deferred, fabrication not approved.


## v0.100 — Asymmetric SNES connector profile (2026-12-05)
# v0.100 — Single rounded end SNES connector reference
User corrected the connector profile: one end is curved, the other substantially flat. The supplied photos show the curved end adjacent to the three-contact group. The existing J2 spacing places that group on pins 5–7 (+X in enclosure coordinates; left in the upright external mating view). The flange uses a semicircle R7 mm at that end; housing R6 mm. Both radii are provisional, derived from half the estimated respective heights. The other end is flat with square corners in the simplified reference. Width, height, depth and placement are retained from v0.99; no exact mating cavity, pins or measured corner radii. The existing 43 x 16.4 mm rectangular open-top notch remains unchanged deliberately to preserve plug approach and dimensional tolerance. Base and lid STEP/STL files are identical to v0.99. New connector and assembly STEP files generated with OpenCascade/CadQuery. Six pairwise solid intersection checks zero; macro syntax checked but not run in FreeCAD. No physical fit proof. Active hardware and firmware unchanged; GitHub deferred and fabrication not approved.



## v0.101 — J2 STEP attachment (2026-12-05)
# v0.101 — SNES J2 STEP attachment

The v0.100 one-rounded-end connector envelope was re-exported in KiCad footprint-local coordinates: enclosure pin 1 at (19.25, 41.5, 7.6) maps to (0,0,0); enclosure +Y (toward mating face) maps to model -Y; +X and +Z retained. The rounded end stays on the pin 5–7 side. Both active board J2 and `hardware/Akerasoft_SNES.pretty/SNES_CONN.kicad_mod` reference `${KIPRJMOD}/3dmodels/SNES_CONN.step` with zero offset, unit scale and zero rotation. Model bounds in local coordinates: X -6.25 to 32.75, Y -14 to -2, Z 0 to 14 mm. Predicted PCB plan bounds X 110.5–149.5, Y 141–153 mm, mating face toward +PCB Y. STEP is a solid approximate envelope, not a measured detailed connector; it does not include pins or cavity. The provisional 2D courtyard is shorter than the estimated 3D envelope; leave unchanged pending measurement, and do not treat DRC as a 3D clearance check. No pad, copper, drill, silk, courtyard, net, schematic, project rule, enclosure or firmware edits. Historical candidates and validation evidence untouched. PCB and footprint are byte-identical to their validated predecessors after removing only the added model record. CAD STEP reimport and inverse-coordinate overlap verified; actual KiCad viewer and DRC/ERC must be checked on Windows. Open `hardware/SNEStoUSB.kicad_pro`, then PCB Editor → View → 3D Viewer (Alt+3). Use `validate.ps1` and `capture-ground.ps1` for fresh verification. CC BY 4.0; GitHub deferred; fabrication not approved.



# v0.102 — PCB 3D model refinement (2026-12-05)

User v0.101 KiCad screenshots confirm J2 loading and outward orientation, with curved end on pins 5–7 side. Replaced solid envelope with colored STEP: recessed cavity, 4+3 contact islands, seven hollow metallic contact sleeves, seven nominal 0.8 mm right-angle solder terminals and simplified rear ribs. External flange 39 x 14 mm, main housing depth 12 mm retained; rear ribs extend 0.4 mm behind housing. Pins align with PCB drill centers; nominal 3 mm tail below PCB top. Mating geometry and pin bends estimated; no claim of actual plug fit or electrical contact geometry. Envelope source preserved.

Added local generic models for R1–R6/FB1 (same 0603 proxy), C1–C7, Y1 (5 x 3.2 x 1.1 mm nominal), J3 (unshrouded 2x3 2.54 mm header, 8.5 mm above board). 22 populated footprints have model references; four mounting holes require none. Existing five stock models remain referenced. J2 F.CrtYd extended from y=5 to 14.5 mm, x -8.5..35.5 and y minimum -1.65 unchanged; F.Fab rectangular maximum plastic projection -6.25..32.75 x 1.6..14 mm added. Existing silkscreen retained provisionally; flange fillets not modeled. No changes to pads, copper, drills, nets, rules, schematic, firmware or enclosure; USB/power audits identical except hash. CAD STEP reimports and terminal alignment checked; new KiCad viewer and actual ERC/DRC/parity pending. Run validate.ps1 and capture-ground.ps1 and inspect 3D viewer. Enclosure assembly remains v0.100; full assembly collision checks pending. Akerasoft 2026 CC BY 4.0; GitHub deferred; fabrication not approved.


# v0.103 — SNES connector width correction (2026-12-05)
User reports the v0.102 connector is too narrow and pin 7 does not sit in the groove. Widened the provisional flange from 39 to 42 mm and main housing from 36 to 39 mm, by 1 mm toward the flat end and 2 mm toward the curved pin-7 end. Main mating recess width 34 to 37 mm; three-contact island width 12 to 14 mm; pin 7 to island end 2.3 to 4.3 mm. Pin centers, contact height, terminal diameter, body depth, height and orientation unchanged. Pin openings, surrounding plastic ring, front approach and through-board terminal center tested on reimported STEP for all seven pins. Updated J2 fabrication projection only; existing courtyard already covers the wider envelope with 0.75 mm on the right and 1.25 mm on the left. No pads, copper, drills, rules, firmware, schematic changes. Previous detailed STEP retained as SNES_CONN_v0.102.step. Enlarged enclosure notch from 43 to 46 mm and shifted center 0.5 mm toward pin 7, nominal 2 mm lateral clearance each side. New base STEP/STL and assembly reference generated; lid retained. CAD intersections zero for base/lid/PCB reference/envelope and detailed connector with base/lid. Full populated assembly and actual physical plug fit not verified. Dimensions are provisional design estimates, not measured. FreeCAD macro syntax checked only, KiCad rendering and ERC/DRC rerun pending. Akerasoft 2026 CC BY 4.0. GitHub deferred; fabrication not approved.


# v0.104 — Solid SNES mating pins (2026-12-05)
User clarified that the connector mating contacts are projecting pins, not openings. This supersedes the hollow-contact geometry used in v0.102/v0.103. Replaced seven hollow sleeves with seven solid metallic cylindrical contacts, nominal diameter 1.0 mm, 2.5 mm exposed projection from recessed insulating support, tips recessed 0.8 mm behind the flange. Dimensions are provisional estimates; not a manufacturer drawing. Both 4+3 insulating supports are set back to y=-10.7 mm to permit projection, pin tips y=-13.2 mm, flange y=-14 mm. Contact X centers, contact Z=6.3 mm, seven right-angle solder terminals, body width (42 mm flange), height, depth, asymmetry and model transform unchanged. Reimported STEP contains 15 valid solids; all seven solid center probes and solder terminal alignment probes pass, and exposed pin volumes do not overlap plastic. Overall STEP bounding box matches v0.103. Detailed connector intersection with existing enclosure base and lid is zero. Enclosure opening stays 46 x 16.4 mm; existing macro and envelope-based assembly remain valid for nominal external shape, not full populated assembly. Prior STEP archived as SNES_CONN_v0.103.step. Active PCB, schematic, footprint, firmware and enclosure files unchanged byte-for-byte. CC BY 4.0, Akerasoft 2026. Actual KiCad rendering, physical plug fit and dimensions pending; no fabrication approval, GitHub deferred.


# v0.105 — Individual molded SNES mating pin rims (2026-12-05)
User's v0.104 KiCad screenshots show seven solid male contacts but missing individual molded rims. Add seven integral plastic annular collars surrounding the solid pins on the existing 4+3 supports; no hollow metallic mating contacts. Provisional collar dimensions: 2.8 mm OD, 1.8 mm bore, 0.5 mm radial wall, 1.5 mm projection from support face (y=-10.7 mm); 1.0 mm of the existing 1.0 mm diameter solid pin projects beyond each collar; tip remains 0.8 mm behind the flange. Dimensions are modeling choices, not supplier specifications. All seven contact centers, 14 metallic solids, asymmetrical 42 mm flange, external envelope, pin row and placement are unchanged. Reimported STEP solid checks confirm full annular geometry, unobstructed plastic bore, solid pin centers, solder terminal alignment, unchanged metallic geometry and external bounding box, and zero nominal connector intersection with existing base/lid. Previous STEP retained as SNES_CONN_v0.104.step. Active schematic, PCB, footprint, enclosure and firmware unchanged. User screenshots verify v0.104 rendering only. Fresh KiCad rendering and physical dimensions/plug fit pending. No fabrication approval; GitHub deferred. CC BY 4.0, Akerasoft 2026.


# v0.106 — Widen curved groove around pin 7 (2026-12-05)
Owner reports pin 7 is too close to the groove. Extend curved support tip from x=30.8 to 31.8 mm; extend curved cavity tip from x=32.2 to 34.2 mm; extend curved housing and flange tips by 2 mm. Thus support-to-wall groove at axial centerline is 2.4 mm (was 1.4), pin 7 molded rim to support edge is 3.9 mm (was 2.9), rim to cavity edge is 6.3 mm (was 4.3). All contact centers, 2.8 mm OD rims and 14 metal solids unchanged. Flange width 44 mm, housing 41 mm, recess 39 mm. Enclosure opening 48 x 16.4 mm, centered x=34; base regenerated, lid unchanged; connector/base/lid intersection zero. PCB and library fabrication and courtyard graphics updated only, no pad/copper/net/drill changes. Expanded J2 courtyard now overlaps H4 nominal courtyard by 1.45 mm along X: explicit unresolved mechanical/DRC issue, do not waive. Actual screw head dimensions and plug fit need measurement; consult CAD height sensitivity screen. No mounting hole moved. Do not use for fabrication. KiCad 3D rendering, DRC/ERC and FreeCAD macro execution remain pending; macro syntax checked. Previous model archived. CC BY 4.0 Akerasoft 2026. GitHub deferred.


# v0.107 — H4 mounting clearance and provisional populated enclosure (2026-12-05)
Owner screenshots confirm seven pin jackets and solid mating pins in v0.106; retain detailed connector STEP byte-for-byte. Move board-only H4 NPTH from (156,151) to (156,145) mm (6 mm inward along Y), move matching enclosure standoff from (58.5,53.5) to (58.5,47.5), and use a stepped J2 courtyard covering rear body and wider flange. Nominal H4 courtyard gap 0.30 mm (before stroke allowances). Preserve all electrical copper, pads, other footprints, net IDs and rules. Fresh KiCad ERC/DRC and zone filling mandatory. Reconstruct drilled PCB reference and assemble all 22 populated parts (17 project-local STEP instances, five provisional external-model bounding proxies U1,D1,J1,SW1,SW2). See validation/v0.107/mechanical-integration-audit.json for measured intersections and limitations. H4 screw/driver screen uses 6.4 mm diameter, not actual hardware. Base STL valid/watertight, lid unchanged. FreeCAD macro updated for hole and standoff but generates simplified reference, not populated STEP. No connector flange fillet change because visual geometry accepted and dimensions provisional. Require actual KiCad populated STEP export, physical measurements, USB/plug and screw fit before fabrication. GitHub deferred.


# v0.108 — Flush-mounted SNES connector candidate (2026-12-05)

Owner requests connector mating face flush with the outside of the enclosure, not only a cosmetic STEP offset. Move active J2 footprint from (116.75,139) to (116.75,143.5) mm, +4.5 mm Y. All seven pads/drills move together, keeping local pin positions, pinout, mirrored F.Cu orientation, courtyard and detailed 44 mm STEP model unchanged. Extend/adjust seven track segments on 5V, SNES_CLK, SNES_DATA and SNES_LATCH; preserve remaining 154 segments, all 32 vias, all other footprints and the USB routing/AVCC decoupling paths. Static minimum changed different-net copper gap 0.220730 mm, minimum board edge gap 9.26 mm; H4 nominal courtyard gap 0.30 mm. No rules or schematic changes. Pin 7 GND requires fresh zone fill. Actual KiCad validation pending.

Archive all eleven v0.107 Windows validation uploads including original KiCad STEP under validation/v0.107/windows-20261205-211802; ground manifest hashes match source PCB/project/rules and filled PCB; all three audit board hashes match. v0.107 remains the validated rollback baseline. v0.108 CAD assembly is derived from that 109-solid KiCad STEP export, moving all 15 J2 solids and relocating the seven drill bores in the substrate. Not a fresh KiCad export. Nominal mating face Y=60.0 mm equals outer enclosure wall Y=60.0 mm (old setback 4.5 mm); face extends 2.5 mm beyond PCB edge. Base and lid exports unchanged byte-for-byte; 48 mm front opening retained. Model screens find zero volumetric intersection with enclosure, relocated PCB bores, other components, and four 6.4 mm screw/driver envelopes. J2 top-to-lid gap 1.4 mm; terminal-to-floor gap 2.6 mm. FreeCAD macro now imports the positioned populated PCB reference. If FreeCAD runs a copied macro, set SNESTOUSB_PCB_STEP to absolute path of enclosure/generated-v0.108/PCB_reference.step before executing; no duplicate socket reference in assembly export. Macro syntax checked only. CAD does not establish physical dimensions, plug/cable engagement, insertion forces, mounting tolerances or manufacturing readiness. No fabrication approval. GitHub deferred.

Next: run validate.ps1 and capture-ground.ps1 on Windows, upload all reports plus fresh populated PCB STEP from v0.108. Check connector fit with actual hardware and cable insertion.


# v0.109 — Verified populated PCB enclosure integration (2026-12-05)

## Status and change
v0.108 is the validated active electrical baseline: Windows summary 5/5 PASS; both standard and filled KiCad DRC zero violations, zero unconnected pads, zero footprint errors, no ignored checks; ERC zero, schematic parity enabled in validate.ps1; AVR-GCC 15.1.0 strict build zero diagnostics, flash 4304 bytes/static SRAM 50 bytes. Archived all ten electrical uploads and canonical raw KiCad STEP under validation/v0.108/windows-20261205-213327. The two uploaded STEP copies are byte-identical. All four capture file hashes and all three independent engineering audit JSON comparisons match. USB projected ground coverage MCU DP/DM 100%, upstream DP 90.1463%, DM 63.6388%; all 256 via samples; C4 AVCC path 1.546417 mm. These are geometric screens only. No hardware, firmware, base or lid changes. GitHub deferred.

## Mechanical integration
Use the actual v0.108 STEP export, not the translated v0.107 approximation. Align the export by the established mirror-XZ/translation (-97.5,-97.5,6.005) mm coordinate mapping; no component or bore edits. Original STEP preserved; positioned reference groups colors rather than retaining exact imported material assignments. 109 PCB solids, 111 including enclosure, all valid on reimport. J2 face Y=60 mm equals case outer wall, USB shell 0.010 mm proud, J2 overhang 2.5 mm, lid gap 1.4 mm, solder terminal floor gap 2.6 mm. All seven drill probe cylinders (1.2 mm diameter) clear the board. Zero detected base/lid, J2-to-substrate/other-component, and nominal four 6.4 mm screw-head/driver intersections above 1e-6 mm³. Export substrate 1.51 mm vs nominal 1.6 mm; prior mounting-plane alignment retained. The rectangular 44 x 14 mm SNES gauge and centered 10 x 5 mm USB gauge clear the enclosure alone across each opening and 5 mm outward. Oversized 49 x 17 and 13 x 8 gauges collide as positive controls. These gauges are chosen screening dimensions, NOT plug CAD, and do not test actual contacts, insertion depth, retention or cable overmold. No fabrication approval.

## FreeCAD
Open enclosure/generated-v0.109/SNEStoUSB_Enclosure_reference.step directly for the pre-generated assembly, or run enclosure/SNEStoUSB_Enclosure.FCMacro to generate editable FCStd, STEP and STL. The macro reads the packaged positioned PCB_reference.step, checks its hash and solid count, and performs interference checks. If the macro is run from another directory, in FreeCAD's Python console set `import os; os.environ['SNESTOUSB_PCB_STEP'] = r'C:\path\to\SNEStoUSB\enclosure\generated-v0.109\PCB_reference.step'` using the actual extracted path. Do not substitute the raw KiCad export. Output ~/SNEStoUSB_enclosure_v0.109_output. Macro syntax checked; actual FreeCAD runtime execution remains pending. Pre-generated Base.stl and Lid.stl remain unchanged. Do not print the reference assembly.

## Manufacturing readiness gates (not approval)
| Gate | Status | Evidence/action |
|---|---|---|
| Electrical DRC/ERC/parity/build | PASS for v0.108 source | Archived reports and hashes; rerun on changed hardware or firmware |
| Flush connector nominal CAD | PASS | Fresh export and nominal intersection/gauge screens |
| Physical socket fit and pinout | OPEN | Measure actual AliExpress connector width/height/depth, pin pitch/diameter, pin row to mating face, mating profile and continuity (especially pin 1 and 7); confirm 1.3 mm plated drill finished size and tolerance |
| Mechanical enclosure | OPEN | Run FreeCAD macro, print fit test; verify both plugs and cables, mounting screws, lid bosses, insertion forces, solder protrusions and clearances with actual parts |
| VBUS margin | OPEN | Verify 16 MHz supply range, voltage drop/cable worst case, BOD, effective decoupling and inrush |
| USB suspend | OPEN | Design/measure compliant suspend behavior including connected SNES controller |
| USB signal integrity | OPEN | Obtain actual PCBWay stackup and differential geometry/impedance decision; electrical compliance not demonstrated by ground projection |
| Component sourcing | OPEN | Verify exact BOM availability, crystal/load/startup, UCAP and ESD, ferrite and connector dimensions |
| Programming & USB identity | OPEN | Verify ISP/fuses and DFU if required, authorization for VID/PID, Windows HID and full controller operation |
| Fabrication outputs | NOT RELEASED | After design gates, generate and inspect Gerbers (F/B Cu, mask, silk, Edge.Cuts, paste if assembled), plated/nonplated drills and slots, BOM and placement; confirm stackup, board dimensions, drill tolerances and orientation with PCBWay. No manufacturing order yet. |
| Prototype test | OPEN | Bring-up, power/USB both orientations, enumeration, controller controls, suspend/resume, thermal/mechanical checks |
| Publication | DEFERRED | Legacy Nintendo-derived historical materials retain original restrictions; do not publish cumulative archive unreviewed; GitHub deferred |

Next milestone: physical fit measurements and FreeCAD execution; resolve supply/suspend and fabrication gates before releasing manufacturing files. Preserve the validated active board until a justified design change is made.


# v0.110 — Rounded SNES enclosure opening (2026-12-05)

User screenshot confirmed the previous rectangular opening left exposed corners around the asymmetric SNES flange. The uploaded v0.109 FreeCAD document was opened at the BREP level: Base and Lid each one valid solid, PCB reference 109 valid solids, envelope one valid solid. The new opening is D-shaped, flat on the pin 1–4 side, semicircular on the pin 5–7 (+X) side. The outer flange is 44 x 14 mm, nominal offset 0.5 mm on each side gives a 45 x 15 mm cutout with 7.5 mm curved radius, x=11.5..56.5, z=7.1..22.1. Front face y=60 mm remains flush. Case 65 x 60 x 25 mm, wall 2 mm, USB-C opening, PCB, lid, mounting positions unchanged. The new base restores 272.6854 mm³ of wall material with no removed existing material; 0.9 mm top rail needs physical print-strength/assembly check. Nominal full PCB, envelope, lid, base and D-gauge intersection volumes are zero; an oversized D-shaped control collides (115.3473 mm³). USB gauge still clears. STEP exports reimport as valid 111 assembly solids, both STL meshes watertight. Existing rectangular gauge from v0.109 is superseded by the D-shaped gauge; real plugs and dimensions still unverified. The base and lid STL and assembly STEP are derived from the user's uploaded FreeCAD geometry; lid STL exactly matches v0.109. Actual FreeCAD unavailable locally; both macros syntax checked but not executed. Use updated main macro to regenerate with verified v0.109 positioned reference, or open the user's original v0.109 FCStd and execute Patch_Rounded_Opening_v0.110.FCMacro to save a revised native FCStd. Output ~/SNEStoUSB_enclosure_v0.110_output. Pre-generated files are in enclosure/generated-v0.110. Source document and screenshot archived under validation/v0.110. All active hardware and firmware bytes remain unchanged. Validated electrical baseline v0.108 remains current; no fabrication approval; GitHub deferred. Physical measurements, plug insertion and tolerance, rail strength, USB power/suspend/impedance and other manufacturing gates remain open.

# v0.111 — Verified native enclosure and USB suspend experiment (2026-12-05)
Owner screenshot verifies the v0.110 rounded cutout closely follows the flush SNES flange. Archive native FCStd and screenshot under validation/v0.111; audit confirms valid base, lid, PCB reference (109 solids) and envelope, zero base/lid symmetric-difference volume versus v0.110. Adopt as visual mechanical baseline. Retain 65 x 60 x 25 mm enclosure, 45 x 15 mm D-shaped opening, radius 7.5 mm, nominal 0.5 mm flange clearance, zero setback, 0.9 mm rail. Physical dimensions, strength, plug fit still pending. All active hardware, firmware and enclosure files unchanged; v0.108 electrical reports remain applicable.

USB suspend remains OPEN. Add isolated design-candidates/suspend-v0.111 containing replacement main.c and helper, host mock and baseline hash manifest; tools/prepare_suspend_candidate.py builds a fresh source workspace without old binaries and refuses existing destination. Series 2 LUFA uses Unattached state during suspend; require Unattached AND frozen USB clock AND wake interrupt enabled, mask interrupts for state test, arm Idle, then SEI/SLEEP; preserve LUFA PLL handling and descriptors, controller power and fuses. Host mock 24 combinations plus simulated wake/re-entry PASS; 66 project unit tests PASS. Candidate AVR build/disassembly and physical current/resume testing pending, not promoted. USB-IF 2.5 mA total suspend limit includes controller; no measured current or compliance claim. Supply review: rated 16 MHz VCC >=4.5 V; potential 4.4 V USB low-power input is below rating even before trace loss. Hypothetical 100 mA VCC trace drop 3.839 mV implies 4.396 V from 4.4 V; BOD candidate does not guarantee 4.5 V. No power, fuse or clock architecture changes. See docs/SUSPEND_POWER_REVIEW_v0.111.md for build instructions, limits, and prototype test plan. Retain existing validated firmware until experimental build and hardware review pass. Physical fit, voltage/suspend, signal integrity, sourcing, identity and manufacturing gates remain open; fabrication not approved; GitHub deferred.


# v0.112 — Suspend candidate compiler compatibility fix (2026-12-05)

The owner's AVR-GCC 15.1.0 build of isolated v0.111 stopped at main.c:17, `set_sleep_mode(SLEEP_MODE_IDLE)`, with `-Werror=sign-conversion` (-15 to uint8_t). The original log is archived in validation/v0.112/v0.111-failed-build.log. The AVR-LibC macro complements the three mode-bit mask without explicit narrowing (reference: https://avrdudes.github.io/avr-libc/avr-libc-user-manual/sleep_8h_source.html). This is a compiler compatibility fix, not a hardware failure. No compiler flag or toolchain header is changed.

New isolated design-candidates/suspend-v0.112 selects Idle (SM2:SM0=000) using an explicit uint8_t mask in SMCR. Other bits are preserved, including SE. The sleep decision and interrupt sequence are unchanged. The v0.111 candidate and preparation script remain available for history. Active firmware, hardware, and enclosure are byte-for-byte unchanged. Host GCC 14.2.0 strict build and run passed all 256 starting SMCR values, 24 state/clock/wake combinations plus simulated wake/re-entry; 69 project unit tests passed. Host tests are not AVR compilation or timing verification. Candidate AVR-GCC 15.1.0 build/link/disassembly and physical suspend current/resume remain pending. Supply voltage margin, physical fit, USB impedance and manufacturing gates remain open. No fabrication or flashing approval. GitHub deferred.

## Windows build (fresh extracted project root)
```powershell
python .\tools\prepare_suspend_candidate_v112.py
powershell.exe -ExecutionPolicy Bypass -File .\suspend-candidate-v0.112\build.ps1 -BuildLog "$PWD\suspend-candidate-v0.112-build.log"
```
Upload the build log, `suspend-candidate-v0.112/snestousb.lss` and `.map` if generated. If preparation reports existing directory, use `--output` with a new directory and adjust the build path. Do not flash yet. Inspect AVR disassembly for adjacent SEI/SLEEP and correct SMCR handling before further promotion.

# v0.113 — Owner acceptance and bench-test readiness (2026-12-05)
Owner explicitly accepts v0.112 as compile-verified suspend firmware candidate; original firmware remains active until physical testing. Preserve all existing firmware, candidate source, PCB, enclosure, USB descriptors and fuses. The successful owner AVR-GCC 15.1.0 build log, map and LSS are archived byte-for-byte in validation/v0.113. 0 compiler/linker diagnostics; 4354 B flash (+50), 50 B static SRAM (unchanged). Automated exact-layout static audit passes 20/20 checks, including SEI 0x170 directly followed by SLEEP 0x172, guards, PLL and wake path, and RETI. 77/77 project tests pass, including seven negative controls. A different compiler/layout requires review; no ELF/HEX evidence, runtime timing, stack or measured current established. docs/SUSPEND_BENCH_VALIDATION_v0.113.md defines proposed screening counts, comparison with baseline, current and voltage measurement, rollback requirements and promotion gates; validation/v0.113/bench-results-template.csv is entirely NOT_RUN. Physical tests require an authorized prototype and separate programming review. USB suspend <=2.5 mA including controller and 16 MHz VCC >=4.5 V remain unresolved; voltage architecture alternatives documented without selection or circuit/fuse/clock changes. No fabrication, flashing or promotion approval. GitHub deferred. Physical connector dimensions, fit, USB impedance, identifier authorization, sourcing and manufacturing gates remain open.

# v0.114 — Independent 8 MHz CPU feasibility candidate (2026-12-05)

Owner accepted v0.112 as compile-verified suspend candidate, not active; unchanged. Add clock-only candidate derived from original active firmware to avoid combining experiments. CPU /2, F_CPU=8000000, F_USB=16000000, 16 MHz crystal and 48 MHz PLL retained; USB descriptor, SNES timing requests and hardware unchanged. Build-time frequency guards added. Datasheet section 20.3 internal USB regulator floor 4.0 V; CPU speed grade 2.7 V at 8 MHz does not imply USB works at that voltage. Reset-time 16 MHz with CKDIV8 unprogrammed and 4.3 V provisional BOD remain open; LF=0x7F is a possible study only, no fuse selection/write. Bootloader/DFU, controller voltage, measured timing, enumeration, power and stack remain unverified. No flashing or fabrication approval. See docs/CPU_CLOCK_REVIEW_v0.114.md and validation/v0.114 for source/dry-run verification; actual Windows AVR build and disassembly pending. GitHub deferred.


# v0.115 — 8 MHz candidate build and static disassembly verification (2026-12-05)

Recovered owner-supplied AVR-GCC 15.1.0 Windows log, map and LSS. Archived byte-for-byte under validation/v0.115. Exact-layout audit passes 16/16 checks; four deliberately altered inputs rejected. All 14 compilation commands specify ATmega16U2, F_CPU=8000000UL, F_USB=16000000UL, -Werror; application units have additional strict flags. No compiler/linker diagnostics in supplied log. Flash 4270+34=4304 B, static SRAM 34+16=50 B; stack and bootloader reservation not assessed. CLKPR writes 0x80 then 0x01 at 0x138/0x13c with CLI and SREG restoration, before SNES/USB init. PLLCSR at I/O 0x29 (data 0x49) receives 0x04 then 0x06 and polls lock in init and wake; configured 48 MHz, not measured. Latch loop 32 iterations = 96 delay cycles, low/high loops 16 iterations = 48 cycles each, corresponding to 12/6/6 us at 8 MHz, exclusive of GPIO and data-dependent overhead and interrupts. Loop counts 16 bits. No runtime timing, USB traffic, current, voltage, reset/BOD, bootloader, actual ELF/HEX or stack evidence. Original active firmware, v0.112 suspend candidate, PCB, enclosure, fuses and candidate source unchanged. Do not flash or fabricate; GitHub deferred. Next design-review gate: independent reset-clock/BOD/bootloader analysis and approved bench-programming plan before physical tests or merging candidates. No fuse values selected or changed. Retain the candidate separately pending owner acceptance. See docs/CLOCK_BUILD_VERIFICATION_v0.115.md.

# v0.116 — Reset clock, BOD and bootloader review (2026-12-05)

Rechecked v0.115 exact-layout disassembly evidence (16/16 static checks). New review establishes a conditional CKDIV8 reset-clock study (LF 7F relative to v0.86 FF reference; not selected/programmed) for 16 MHz crystal, 2 MHz startup and 8 MHz clock-only application; 48 MHz USB PLL configuration unchanged. Original active firmware and bundled LUFA DFU explicitly select divide-by-one; DFU example targets a different MCU and flash layout. No factory bootloader evidence or qualified DFU binary. BOD 4.3 V code 000 has 4.1–4.5 V specified threshold range and cannot guarantee operation at 4.4 V input or 16 MHz rating; 4.0 V code 001 has only nominal value in datasheet table and cannot guarantee USB regulator floor. No new BOD/fuse selection. Proposed initial route is readback-first ISP at nominal 5 V after separate prototype authorization, with single supply, signature, fuse/lock readback, backup and recovery. Actual candidate ELF/HEX, stack, oscillator/rails, controller voltage, runtime timing, USB behavior, DFU and physical power tests remain pending. See docs/RESET_CLOCK_BOD_BOOTLOADER_REVIEW_v0.116.md and validation/v0.116/bench-readiness-template.csv. All prior firmware, candidate source, hardware and enclosure files preserved. No programming, fabrication, candidate combination or GitHub publication approved. Next: obtain actual build ELF/HEX (same v0.115 build or regenerate matching complete evidence), verify image and flash boundary; then prototype readiness review.


# v0.117 — Clock-only candidate binary verification (2026-12-05)

Owner supplied ELF and HEX; archived byte-for-byte under validation/v0.117. Exact equality of 4,304 flash bytes in HEX and ELF PT_LOAD segments; 271 valid Intel HEX records, no overlaps or gaps, flash span 0x0000–0x10CF. Complete 4,270-byte .text match to previously audited v0.115 LSS; .data/.bss layout matches map. Prior .data content is not independently available in LSS. AVR35 ELF note ATmega16U2. Proposed 4 KiB boot section 0x3000–0x3FFF untouched by image addresses; 7,984 B free within proposed application space. Programmer erase behavior and actual fuses/bootloader not verified. Static SRAM 50/512 B; 462 B remains for stack/runtime, maximum stack not established. Repeatable offline verifier and eight passing negative controls; SHA-256 evidence retained. No independent rebuild, actual programming, source changes, hardware/enclosure changes, fuse changes, candidate promotion/combination, fabrication or GitHub publication. Next: stack/call-chain and baseline artifact review, then prototype readiness with readback/recovery gates. See docs/BINARY_VERIFICATION_v0.117.md.

# v0.118 — Stack, interrupt and original baseline review (2026-12-05)

Original active ELF/HEX/LSS/map/BIN already present and internally consistent; clock-only v0.117 binary reverified. Both images have 4,304 B flash and 50 B static SRAM. Direct call graph and DWARF fixed-frame screen, two-byte report buffers, and one non-nested USB ISR give conditional 136 B foreground + 19 B interrupt = 155 B, excluding host-sized SetReport. ISR push count manually cross-checked against CFI. The resulting 307 B conditional remainder is NOT a certified margin. New blocking issue: bundled LUFA HID SetReport allocates an unchecked host-length VLA; both compiled images retain it, despite input-only report descriptor and no-op output callback. Global maximum stack cannot be certified. Require isolated hardening candidate rejecting unsupported reports before allocation, bounded valid input response, new build and binary audit, runtime high-water and recovery testing when authorized. Baseline and clock images have distinct hashes; no independent rebuild or on-device verification. Keep suspend candidate separate and review it independently. P02/P07/P09/P13 blocked; no firmware edits, programming, fuse changes, fabrication, merging or GitHub publication. See docs/STACK_AND_INTERRUPT_REVIEW_v0.118.md and validation/v0.118. Next v0.119 HID hardening candidate.

# v0.119 — Independent HID hardening source candidate (2026-12-05)

Resolve v0.118 unchecked host-length SetReport VLA at candidate source level. Separate candidate based on original 16 MHz active firmware; 8 MHz and suspend candidates retained unchanged. Project-specific LUFA driver leaves unsupported SetReport and protocol requests pending for core STALL; validates input report type/ID/interface/direction and idle fields, uses fixed two-byte arrays for control/interrupt input, rejects unexpected callback size/ID, and adds application compile-time report-size assertion. No active firmware, descriptor, USB ID, clock, fuse, PCB or enclosure change. Host GCC strict driver/mocked endpoint tests passed 262,929 scenarios; exhaustive original mapping passed 65,536 patterns. Mock does not demonstrate target compilation, timing, bus-level STALL/recovery or stack depth. AVR compiler unavailable locally. Source preparation checks 1,465 baseline hashes and excludes stale binaries. See docs/HID_HARDENING_CANDIDATE_v0.119.md; build on Windows and upload log, ELF, HEX, LSS and map. New target binary and stack audits, runtime watermark and USB regression tests remain required. P02/P07/P09/P13 remain blocked. No flashing, fuse changes, fabrication, merging or publication approved. Next v0.120 target build and binary/stack verification after upload.


# v0.120 — HID hardening build and binary verification

## Scope and evidence
Independent v0.119 16 MHz HID candidate. Owner supplied all five Windows AVR-GCC 15.1.0 artifacts; original bytes retained under validation/v0.120 (ELF, HEX, LSS and MAP renamed to canonical names). No independent AVR rebuild. Build log shows 14 ATmega16U2 translation units, F_CPU=F_USB=16000000UL, -Werror, successful link and zero warning/error diagnostics. No clock, suspend, hardware or enclosure changes.

## Offline checks
ELF AVR35 device note ATmega16U2, 3,872 bytes .text exactly match LSS; 246 valid Intel HEX records match all 3,906 ELF flash load bytes without overlap/gaps. Map section sizes and addresses agree. Initialized data: 34 bytes at flash 0x0F20–0x0F41, SRAM 0x0100–0x0121; BSS 16 bytes at 0x0122–0x0131. Static SRAM 50/512; flash 3906/16384, 398 fewer bytes than baseline; 8382 bytes free before proposed boot section at 0x3000. All eight negative binary controls rejected. Actual fuse and erase behavior not assessed.

## Compiled stack review
HID control handler 0xBB2–0xD47: eight register pushes and five fixed local bytes, plus 2-byte return address = 15 bytes. Dispatch compares request codes 2, 10 and 1 only; other requests jump to epilogue 0xCE6, with no SetReport payload consumption. GetReport validates 0xA1, 0x0100 and nonzero wLength, callback result ID zero and size two before sending. Core 0x732–0x734 sets STALL in pending-SETUP path. Output callback and control-read stream not linked as executable functions. HID USB task 0xD78–0xECD uses nine saved registers and fixed eight-byte locals, plus return address = 19 bytes. All explicit SP writes reviewed: reset initialization at 0xE4/E6; fixed 8-byte gamepad frame allocation/restoration, fixed 42-byte standard request frame allocation/restoration and fixed 8-byte HID task frame allocation/restoration. No host-length VLA in the HID functions. Only explicit SEI is startup at 0x148; USB ISR has 15 pushes, with 2-byte hardware return address and maximum 2-byte child frame. No indirect calls/jumps or recursive edges in extracted graph. Screen using maximum CFI frames and conservative tail-call charging: 127 bytes foreground + 19 bytes interrupt = 146 bytes; 512 - 50 - 146 = 316 bytes conditional remainder. This is a static screening estimate for this particular linked image, not a formal proof or measured stack high-water value. The longest graph path may include infeasible combinations. Requires runtime stress and watermark measurements; do not infer absence of all malformed USB behavior from stack review.

## Regression and readiness
Host mock rerun: 262929 scenarios pass. Original mapping test evidence retained. The known host-length stack blocker is resolved statically for this candidate only. Original 16 MHz, clock-only 8 MHz and suspend candidates are not promoted or patched. Continue with independently integrated candidate proposal (8 MHz + HID first; suspend separately), integration regression and actual target build, then programming readiness review. No approved fabrication, programming, fuse changes or publication; USB identifier, voltage, bootloader, power and all physical gates remain open. No rebuild requested from owner for v0.120. Repeat audit with GNU readelf and Python: `python tools/stack_v120.py validation/v0.120`.

# v0.121 — Integrated 8 MHz + HID source candidate (2026-12-05)

Compose v0.114 clock-only and v0.119 HID-only sources (both previously separately AVR-build-verified). Baseline manifests identical. New isolated `design-candidates/integrated-v0.121` uses exact clock Makefile, exact hardened HID driver, and main.c combining CPU/USB clock guards, /2 prescaler before initialization, and two-byte input report assertion. Only these three staged files differ from the baseline. No suspend, active firmware, hardware, enclosure, descriptors, fuses or bootloader modifications. Source integration 4/4 tests PASS; clock source regression 5/5 PASS; make dry-run confirms 14 ATmega16U2 compile commands, 8 MHz CPU and 16 MHz USB oscillator definitions; host endpoint mock 262929/262929 PASS; staged gamepad mapping 65536/65536 PASS. Actual integrated AVR compilation/link, ELF/HEX identity, disassembly, stack estimate and physical tests PENDING. Prior independent results are not treated as integrated binary verification. See docs/INTEGRATED_CLOCK_HID_CANDIDATE_v0.121.md, validation/v0.121 and tools/prepare_integrated_candidate_v121.py. User Windows build required; request log + ELF/HEX/LSS/MAP. All physical, voltage/fuse, bootloader, USB identity and manufacturing gates remain open; no programming/fabrication/publication approval. Suspend integration deferred until independent combined image review.

# v0.122 — Integrated 8 MHz + HID target build verified (2026-12-05)
Owner supplied five Windows AVR-GCC 15.1.0 build artifacts preserved under validation/v0.122. Offline audit passes 14 compile units at 8 MHz CPU/16 MHz USB oscillator, zero logged diagnostics, ELF/HEX (246 records)/LSS (3872 text bytes)/map consistency; 3906 flash bytes at 0x0000–0x0F41, 8382 bytes before proposed boot region, 50 B static SRAM. Eight negative controls rejected. Exactly four bytes differ from v0.120 HID-only image (prescaler and three SNES delay constants); all other flash bytes identical, including hardened HID driver. Eight linked clock/timing checks pass. Recalculated fixed-frame screen 127 B foreground + 19 B ISR = 146 B, conditional SRAM remainder 316 B, not a certified runtime maximum. Integration 4/4 and host mock 262929/262929 rerun pass. No independent target rebuild or physical tests. P01 offline pass; P02 static only; P07/P09/P13 blocked. No source, active firmware, hardware, enclosure, fuse, bootloader or descriptor changes. Suspend remains separate; next v0.123 isolated suspend integration and regression before AVR rebuild. Runtime stack watermark, actual timing/current/voltage/USB behavior, fuse/bootloader readback, physical gates and identity authorization remain open; no fabrication, flashing, promotion or publication approval. See docs/INTEGRATED_CLOCK_HID_VERIFICATION_v0.122.md and tools/verify_integrated_v122.py.

# v0.123 — Integrated clock + HID + USB suspend source candidate (2026-12-05)

Compose v0.121 clock/HID (v0.122 linked binary verified) with v0.112 suspend (v0.113 compiled disassembly verified). All 12 common suspend manifest hashes match the 1,465-entry integrated baseline. Copy exact Makefile, HID driver, suspend helper and suspend host mock; merge only main.c changes. Stage four overlays (Makefile, main.c, HIDClassDevice.c, new suspend_idle.h), refuse existing destination and verify baseline hashes. Preserve all prior entries except this requirements ledger. Six integration tests pass: parent identity, reversible main merge, clean staging, 14-command build dry run, host suspend mock covering 256 SMCR values and 24 state/freeze/wake combinations plus wake/re-entry, 65,536 controller input patterns. HID host regression 262,929/262,929 pass. No AVR compiler locally; actual combined binary, stack, sleep/wake timing and physical suspend current pending. The controller remains powered, remote wake not advertised; no USB PLL, descriptor, USB ID, fuse, active firmware, PCB, enclosure or bootloader changes. Prior stack margin not transferred to new build. P01/P02 pending for new image; P07/P09/P13 blocked. Build instructions and scope in docs/INTEGRATED_CLOCK_HID_SUSPEND_CANDIDATE_v0.123.md, validation/v0.123. Next v0.124 audit user-uploaded log, ELF, HEX, LSS, MAP. No fabrication, programming, fuse writes, promotion or publication approved.

# v0.124 — Integrated clock + HID + suspend target build verified
Owner-supplied five v0.123 AVR-GCC 15.1.0 artifacts preserved at validation/v0.124. 14 correct compile commands, zero logged diagnostics; 250 HEX records, ELF/HEX 3956 bytes equal, LSS 3922 text bytes equal, map layout agrees; flash ends 0x0F73, 8332 bytes before proposed boot boundary; 50 B static SRAM. Eight negative controls rejected. Main grows 50 B; 3532 post-main text bytes identical after relocation, 34 initialized data bytes identical; five startup relocation bytes changed. 15 instruction checks pass including clock and SNES delays, idle selection, masked state/freeze/wake guard, adjacent SEI/SLEEP, disable/recheck and wake PLL restoration. Fixed-frame screen recomputed 127 B foreground + 19 B ISR = 146 B, conditional remainder 316 B; not a runtime maximum. Prior host tests retained, not rerun here. P01 offline pass; P02 static only; P07/P09/P13 blocked. No active source, hardware, enclosure, descriptors, fuse or bootloader changes. No independent AVR rebuild or physical validation. Next v0.125 consolidated programming/bench readiness review; no rebuild currently needed. Fabrication, programming, fuse changes, promotion and GitHub publication remain deferred. See docs/INTEGRATED_CLOCK_HID_SUSPEND_VERIFICATION_v0.124.md and tools/verify_integrated_v124.py.

# v0.125 — Consolidated prototype readiness review (2026-12-05)
Re-ran exact v0.124 offline audit: 15 instruction groups and eight negative controls pass; 3956 flash bytes, 50 B static SRAM, 146 B conditional stack screen and 316 B conditional remaining. No independent rebuild or physical tests. Candidate remains v0.123 source/v0.124 owner binary; active firmware and all previous files preserved except this ledger. Added exact prototype-input SHA-256 manifest, P01–P19 gate matrix, read-only signature/fuse/lock/flash/EEPROM evidence template, T01–T14 bench results template and docs/PROTOTYPE_READINESS_v0.125.md. Proposed ISP study LF 7F/HF D9/EF F8 remains unapproved; no automatic corrections, no erase or writes, no DFU qualification. Voltage/UVCC/BOD/controller constraints separate; initial nominal 5 V only if approved, no reduced-voltage sweep. Total suspend target <=2.5 mA including powered controller and uncertainty. Proposed runtime observed margin >=128 B is internal screening only, not a certified maximum; separately identify instrumented build. Bundled LUFA VID/PID documentation permits private demo-derived reuse with collisions but prohibits commercial use; confirm scope/current permission and obtain authorized identity for intended release, no descriptor changes. P01 offline pass; P02 static only; all remaining gates open, blocked or review required. Fabrication, flashing, fuse/lock changes, promotion and GitHub publication deferred. Next v0.126: pre-fabrication evidence closure including actual connector/fit measurements, stackup/impedance, sourcing and manufacturing output inspection; independent clean rebuild remains outstanding. No rebuild requested from owner in this milestone.

# v0.126 — Pre-fabrication evidence review (2026-12-05)
Offline recheck: 23 prototype manifest and 11 historical evidence hashes pass; active v0.108 PCB hash matches archived verification. Archived ERC/DRC zero, not rerun. Parsed 60 x 55 mm 1.6 mm two-layer board, no explicit stackup, 22 BOM footprint matches and four mechanical-only holes. J2 2.3 mm pads/1.3 mm holes, pitch 4/4/4/6.5/4/4 mm; J1 0.4 mm pin holes and four plated slots; confirm actual component/finished-hole dimensions. Owner-verified v0.111 nominal CAD retained; real fit and 0.9 mm rail pending. Re-ran USB endpoint path audit (0.561/4.816 mm mismatch, two signal vias); impedance unknown. PCBWay public guidance and exact crystal listing reviewed; no vendor quote or approval. C6/C7 18pF_TBD not finalized. Added fabrication gates, connector measurement, sourcing and CAM review templates, unsent inquiry and repeatable offline audit. No Gerber/drill/centroid files found; KiCad CLI unavailable, no new exports or CAM inspection. No changes to hardware, firmware, BOM, enclosure, fuse or prior evidence. P16 blocked; all other P gates unchanged. v0.127: actual connector/plug measurements, PCBWay stackup response, BOM approval evidence and review-only CAM exports as available; no rebuild requested. Fabrication, programming, promotion and publication deferred.

# v0.127 — Review-only CAM export preparation
Added isolated Windows/Python staging/export script, documented KiCad 9 CLI plan, grouped RFQ worksheet, and local workflow test record. Six preliminary workflow checks pass; no KiCad executable available, no actual ERC/DRC or export run. Output requires manual zone refill of staged copy, reports with severity-all and exit-on-violations, nine Gerber layers, separate metric PTH/NPTH drill/maps, SMD placement, IPC-D-356 and input/output hashes. Inventory checks are not CAM validation. 22 BOM components grouped for RFQ only, exact MPNs/quotes remain open; C6/C7 remain TBD, load-cap sensitivity study only. Connector measurements, vendor stackup/impedance/slot reply, actual CAM inspection and approval outstanding. Active design, BOM, firmware and enclosure unchanged. F04–F08 open; F09–F11 not run; F12/P16 blocked. Next v0.128 audit owner-generated REVIEW_ONLY bundle and close applicable evidence gates. No firmware rebuild, fabrication, programming, fuse changes, promotion or publication approved.


# v0.127 -- GitHub master snapshot preparation
Owner requested replacement of the GitHub master tree with the complete cumulative v0.127 project. Prepared a Git snapshot including all archive entries and the separate editable BOM review workbook at validation/v0.127/BOM_review.xlsx. Publication is authorized by the owner request but remote push has not been performed by this preparation. All fabrication, programming, fuse changes and firmware promotion holds remain unchanged. Historical ledger entries remain intact.


# v0.128 — Owner CAM export evidence audit (2026-12-05)
Owner REVIEW_ONLY.zip preserved with original outputs under validation/v0.128. Remote v0.127 tree previously verified; cumulative baseline 2,393 entries. CRC, 33/33 active and 22/22 output hashes, 14/14 nested CAM files and BOM workbook identity pass. KiCad 10.0.8 owner log seven commands exit 0; ERC/DRC/parity zero, no ignored checks; no independent KiCad rerun. Staged PCB format upgraded 20240108 to 20260206, core geometry/net comparison passes (26 footprints/111 pads/161 segments/32 vias, 2 zone outlines); both zones filled, format defaults not fully certified. Nine Gerber identities and 60 x 55 outline, 61 plated round holes/4 NPTH/4 plated slots, 19 top placement records and 74 top paste flash centres verified; drill coordinates within 0.001 mm. IPC-D-356 present; no CAM electrical comparison or full visual review. F09 owner-report pass/format review partial; F10/F11 partial; F04–F08 open; F12/P16 blocked. No active hardware, BOM, firmware or enclosure changes. Next v0.129: complete visual CAM review and collect actual connector/fit, vendor stackup/impedance/slot and BOM purchasing evidence. No fabrication, programming, fuse/lock changes, promotion or new GitHub publication authorized. See docs/CAM_EXPORT_VERIFICATION_v0.128.md.


## v0.129 — Enclosure lid laser engraving (2026-12-06)

- MECH-004 owner-approved manufacturing update: preserve centered `Akerasoft` lid lettering and 5.0 mm nominal font size, but supersede the provisional 0.6 mm recessed CNC-style cut with a nominal 0.1 mm laser engraving. The 2.0 mm lid therefore retains 1.9 mm nominal material below the engraving.
- Only engraving depth changes. Preserve logo outline/font/position, 65 x 60 x 25 mm enclosure, 2 mm walls/lid, screw holes, base, D-shaped SNES opening, USB-C opening, PCB and connector reference geometry.
- Updated source: `enclosure/SNEStoUSB_Enclosure_v0.112.FCMacro`; synchronized current macro: `enclosure/SNEStoUSB_Enclosure.FCMacro`. Manufacturing outputs: `enclosure/generated-v0.112/`. Audit: `validation/v0.112/laser-engraving-audit.json`; details: `docs/ENCLOSURE_LASER_ENGRAVING_v0.112.md`.
- The exact original glyph outlines were retained from the v0.111 verified lid; only the lower 0.5 mm of the former 0.6 mm pocket was filled. Updated lid STEP/STL and 2D DXF outline re-import/geometry checks pass. Base.step, Base.stl and PCB_reference.step remain byte-identical to v0.110; the unchanged connector envelope is retained from the v0.107 macro-generated reference.
- FreeCAD macro syntax checked; FreeCAD execution and native FCStd regeneration not performed in this environment. The v0.111 native FCStd remains preserved. Regenerate the v0.112 FCStd by running the updated macro in FreeCAD and inspect it before production. Laser legibility, supplier toolpath and sample finish remain unverified. No fabrication authorization.


## v0.130 — ABS enclosure fastener thread specification (2026-12-06)

- MECH-005 (owner-approved specification; manufacturer confirmation pending): enclosure bottom/base material is ABS. Use conventional ISO metric coarse machine-screw threads in the ABS base: four PCB mounting points M3 × 0.5, target internal tolerance 6H, 2.50 mm tap-drill diameter; four lid mounting points M2 × 0.4, target internal tolerance 6H, 1.60 mm tap-drill diameter. Recommended screw material/type: A2 stainless metric machine screws; self-tapping and thread-forming screws are not the selected process.
- Existing CAD bores were checked from the current FreeCAD macro: M3 bore diameter 2.50 mm, effective straight cylindrical blind depth 4.00 mm (the Boolean cutter is 4.10 mm long with 0.10 mm top-face overrun); M2 bore diameter 1.60 mm, effective straight cylindrical blind depth 4.50 mm (the cutter is 4.60 mm long with 0.10 mm top-face overrun). These are bore depths, not a guarantee of equal fully formed thread engagement; tap lead/chamfer and runout reduce usable full-thread length.
- Preserve all existing enclosure geometry and hole locations. Tap only the eight holes in the ABS base. Do not tap the PCB or lid clearance holes and do not break through the base floor. Manufacturer must confirm that class 6H and adequate usable full-thread engagement can be achieved in the supplied ABS within the existing boss geometry; also confirm tapping depth/process and safe installation torque. If not achievable, stop and return for design review; do not enlarge or relocate bosses without approval.
- Screw lengths, head style and drive remain open pending manufacturer confirmation of mating stack-up and usable engagement. No fastener test, FreeCAD execution, or physical verification completed.
- Updated synchronized macro comments and output folder only: `enclosure/SNEStoUSB_Enclosure.FCMacro`; new versioned copy `enclosure/SNEStoUSB_Enclosure_v0.113.FCMacro`. Enclosure README and `docs/ENCLOSURE_ABS_FASTENERS_v0.113.md` record the process. No geometry lines or generated STEP/STL files changed; existing v0.112 geometry remains current.
- Fabrication remains on hold until supplier confirms thread capability and the remaining enclosure fit/inspection gates are closed.



## v0.131 — ABS enclosure fastener decision checkpoint (2026-12-06)

- Owner confirmed the CNC-machined enclosure bottom/base material is ABS and approved the documented conventional tapped metric machine-screw proposal.
- Selected specification remains four M3 × 0.5 PCB mounting threads and four M2 × 0.4 lid fastening threads in the ABS base, target internal tolerance class 6H, with existing 2.50 mm and 1.60 mm tap-drill bores respectively. A2 stainless metric machine screws are recommended; self-tapping/thread-forming screws are not selected.
- Existing effective straight blind-bore depths are 4.00 mm for M3 and 4.50 mm for M2. These are bore depths, not guaranteed fully formed thread engagement. Tap lead/runout must be accounted for by the manufacturer.
- No enclosure geometry, hole positions, bore diameters, STEP/STL exports, PCB clearance holes or lid clearance holes are changed. Only the eight specified holes in the ABS base are to be tapped; no breakthrough of the enclosure floor is permitted.
- Manufacturer confirmation remains pending: actual ABS grade suitability, ability to achieve target 6H and adequate usable full-thread engagement in the existing depths, tapping method/depth, safe installation torque, and screw lengths/head style/drive. Supplier-message dispatch/response has not been verified in this checkpoint.
- If the manufacturer cannot meet the specification within existing geometry, stop and request owner review; do not alter bosses or holes unilaterally.
- Next action: obtain the manufacturer's written feasibility confirmation and recommended fastener details, then update the fastening specification/BOM if needed. No physical screw-fit, torque, pull-out or stripping test has been completed. No fabrication authorization.
- Detailed specification: `docs/ENCLOSURE_ABS_FASTENERS_v0.113.md`; source geometry/macro: `enclosure/SNEStoUSB_Enclosure_v0.113.FCMacro`; verification note: `validation/v0.113/fastener-specification.txt`.


## v0.132 — Manufacturer Gerber preview review (2026-12-06 PST)

- Owner supplied front and back images identified as manufacturer Gerber confirmation. Visual review against v0.128 finds no obvious layout discrepancy at 453 × 415 pixel resolution: four mounting holes including relocated H4, seven J2 pads, USB-C footprint/slots, six ISP pads, component markings and bottom copyright appear consistent.
- This is coarse visual evidence only. No exact submitted Gerber identity, independent layer-by-layer render, electrical CAM/netlist comparison, fabrication stackup/impedance or finished hole/slot tolerances verified by these images.
- F10 advances to PARTIAL_MANUFACTURER_PREVIEW_REVIEWED; F11 remains partial; F04–F08 open; F12/P16 blocked. Preserve historical v0.128 evidence. See `docs/MANUFACTURER_GERBER_PREVIEW_REVIEW_v0.132.md`, `validation/v0.132/fabrication-gates.csv` and `validation/v0.132/preview-sha256.json`. Original images hashed and prepared in a separate binary Git patch; upload pending at this checkpoint.
- Next: confirm exact Gerber package identity, collect vendor stackup/90-ohm differential impedance and plated hole/slot capability, complete independent CAM and remaining assembly/fit gates. Separate ABS tapping and laser engraving confirmations remain open.
- No hardware, firmware, BOM, enclosure geometry or manufacturing outputs changed. No fabrication authorization.


## v0.133 — Root repository license guide (2026-12-07)

- Added root `LICENSE` as a component-level licensing guide. The repository is mixed-license; no single blanket license is asserted.
- Project-owned hardware and mechanical design materials remain under CC BY 4.0 as declared in `COPYRIGHT.txt`; project-owned firmware remains under the modified MIT-style terms in `firmware/LICENSE.txt`.
- Third-party materials remain under their respective terms and are not relicensed. No licensing scope or substantive license terms were changed by this documentation update.
- No hardware, firmware, CAD, BOM, or manufacturing files changed.


## v0.134 — PCB silkscreen license attribution (2026-12-07)

- Added `Licensed under CC BY 4.0` and `creativecommons.org/licenses/by/4.0` to the existing back-side `B.SilkS` copyright area, preserving `Copyright (c) Akerasoft 2026`.
- Attribution text is centered at (130, 131.4) and (130, 132.8) mm, 0.8 mm font height, 0.12 mm stroke, mirrored for the back side.
- Only two `gr_text` objects on `B.SilkS` changed. No board outline, footprint, pad, net, copper, via, zone, component placement, schematic, BOM, firmware or enclosure geometry changes.
- Owner-confirmed project toolchain: KiCad 10 and FreeCAD 26.3. KiCad validation and Gerber regeneration have not yet been run in this environment.
- Previously submitted PCBWay Gerbers/previews predate this silkscreen update. Open in KiCad 10, inspect at manufacturing scale, run DRC, regenerate Gerbers and obtain PCBWay review of the updated bottom silkscreen before production. No fabrication authorization.


## v0.135 — Standard KiCad passive schematic symbols (2026-12-07)

- Replaced six custom resistor placeholder symbols with standard KiCad `Device:R_US` US-style zig-zag resistors and seven custom capacitor placeholders with standard KiCad `Device:C` unpolarized capacitor symbols in `hardware/SNEStoUSB.kicad_sch`.
- Repositioned the symbols horizontally with pin 1 on the left and pin 2 on the right; moved existing pin labels/wires to the corresponding terminals.
- Preserved all 13 references, values, 0603 footprints, and pin 1/pin 2 net mappings. Other schematic components and the PCB layout were not changed.
- Source-level structural checks passed. KiCad 10 GUI inspection and ERC remain pending; do not treat this edit as an ERC-verified schematic until those checks are run.


## v0.136 — PCB project URL and revision marking (2026-12-07)

- Added `github.com/Akerasoft/SNEStoUSB` and `PCB REV A` to the main PCB back silkscreen (`B.SilkS`), below the existing copyright and CC BY 4.0 attribution.
- Both markings are centered at (130, 134.2) and (130, 135.6) mm respectively, with 0.8 mm font height and 0.12 mm stroke, mirrored for the back side.
- `PCB REV A` is the hardware board revision identifier and is distinct from project milestone and firmware version numbers.
- Only two `gr_text` objects on `B.SilkS` changed; PCB geometry, footprints, pads, nets, copper, vias, zones, component placement and schematic are unchanged.
- KiCad 10 GUI inspection, DRC, and Gerber regeneration remain required before sending the updated fabrication package to PCBWay. Previously submitted Gerbers do not include these markings.


## v0.137 — PCB silkscreen inspection and KiCad 10 DRC checkpoint (2026-12-07)

- Owner reports visual inspection of back-side silkscreen legibility and clearance completed, and KiCad 10 DRC returned 0 errors. These are owner-reported results; the report was not independently inspected in this checkpoint.
- Active PCB source in `feature/prerelease1` contains the copyright, CC BY 4.0 attribution/URL, GitHub project URL and `PCB REV A` markings.
- Current branch tree inspection did not locate a new DRC report or regenerated Gerber/drill package after v0.136; the only archived Gerber package found is the v0.128 review-only export and predates the new silkscreen. The owner may identify the exact newer paths/commit if stored elsewhere.
- F09 updated to owner-reported KiCad 10 DRC pass; F13 records owner-reported silkscreen legibility/clearance pass. F10 remains partial pending located/reviewed new Gerbers and CAM checks. Fabrication release remains blocked.
- Next: archive the latest DRC report, export fresh Gerbers/drills including updated B.SilkS, verify the exported URL/license/revision markings, and obtain PCBWay review and remaining stackup/impedance/hole/slot confirmations.


## v0.138 — PCB REV A owner manufacturing exports located (2026-12-07)

- Owner export commit `3c78455f58b4144a24fbf08ab66392b2947c3c93` merged with v0.137 at `f4b5023f629f1bec0b5f7fa58ddb0fd3192e9cd8`. Latest Gerbers/drills/job and 22-component position file are present under hardware/gerbers and hardware/positions. This supersedes the prior missing-export observation.
- KiCad 10.0.8 outputs reviewed: 9 layers, exact 60 × 55 mm profile, 1.6 mm nominal thickness, 61 plated round holes, 4 plated slots, 4 NPTH. Drill commands match v0.128. B.Cu, B.Paste and Edge.Cuts non-comment/non-attribute commands match; F.Cu/F.Mask/B.Mask/F.Paste flash coordinates and aperture definitions match, full sequence equivalence not established. Bottom legend stroke bands present at all 5 expected locations; no independent rendered visual review. All 22 placements match source coordinates/rotation; 3 connector rows included; 4 mechanical holes omitted.
- F09 remains owner-reported zero DRC errors only (raw report, warnings, fresh ERC/parity unverified); F10/F11 advance to current-export partial review. C6/C7 remain TBD; vendor stackup/impedance/slot/assembly, connector fit and full CAM inspection outstanding. No production authorization. See docs/PCB_REV_A_CAM_REVIEW_v0.138.md.


## v0.139 — PCB REV A PCBWay order traceability (2026-12-07)

- Owner identifies PCBWay order W400230ASJ214 as the order for the updated PCB REV A Gerber package from commit `3c78455f58b4144a24fbf08ab66392b2947c3c93` (KiCad 10.0.8, `hardware/gerbers`). Earlier order W400230ASJ210 refers to the prior package; its status is not established here.
- Use W400230ASJ214 for subsequent manufacturer correspondence about the updated package. Order association is owner-reported; exact uploaded-file identity, technical acceptance, stackup/90-ohm impedance, drill/slot and assembly confirmations remain unverified. Do not infer production authorization, cancellation of the earlier order, or a supplier response.
- No PCB, firmware, mechanical or manufacturing-output changes. Fabrication gates unchanged.
