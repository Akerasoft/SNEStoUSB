# v0.113 — Compile-verified candidate and physical validation protocol

## Decision and scope
On 2026-12-05 the owner accepted v0.112 as the **compile-verified suspend firmware candidate**, while retaining the original firmware as the active baseline until physical testing. No promotion or flashing authorization, PCB change, enclosure change, descriptor change, fuse write, VID/PID change or fabrication approval follows from that decision. GitHub remains deferred.

The three owner-uploaded AVR-GCC 15.1.0 artifacts are archived unchanged under `validation/v0.113/`. The build completed with 0 compiler/linker diagnostics, text 4320 B, data 34 B, BSS 16 B, total flash 4354 B (+50 B versus baseline), static SRAM 50 B (unchanged). Stack usage is not established. The disassembly confirms the SMCR 0xF1 mask, interrupt-masked three-condition guard, SEI at 0x170 immediately followed by SLEEP at 0x172, sleep disable, LUFA suspend/PLL-off and wake/PLL-lock/clock-restore paths and RETI. These are static checks only.

## Repeatable static verification
From the extracted project root (Windows PowerShell):

```powershell
python .\tools\verify_suspend_disassembly.py .\validation\v0.113\suspend-candidate-v0.112-build.log .\validation\v0.113\snestousb.lss .\validation\v0.113\snestousb.map
python -m unittest discover -s tools -p 'test_*.py'
```

The checker is a fail-closed signature screen for this reviewed compiler/target/address layout, not a universal AVR disassembler. A changed build layout requires new manual review. It checks 20 conditions; the new tests include seven negative controls. SHA-256 hashes establish the archived input identities, not authenticity of an ELF or HEX that was not uploaded. Do not use this text evidence alone to authorize flashing. If a prototype test is separately approved, obtain and hash the candidate and baseline HEX files from clean builds, recheck candidate build output, identify MCU and read existing fuse/lock state, preserve known-good recovery capability, and use a reviewed programming procedure. No programming commands or fuse changes are specified here.

## Bench equipment and prerequisites
- Assembled prototype, inspected for shorts and correct component population, appropriate known-good SNES controllers and USB cables; prototype authorization is still pending.
- Current-limited single supply and USB measurement fixture that preserves data; USB protocol analyzer or equivalent evidence of actual bus suspend/resume; calibrated low-burden current measurement with sufficient resolution near 2.5 mA; scope and suitable probes for supply rails; Windows HID test utility (`joy.cpl` plus raw report capture if available).
- Avoid simultaneous USB and ISP power. Record fixture voltage drop and uncertainty, host and OS, controller ID, cable orientation, ambient temperature, firmware identity/hash and test conditions. Do not apply an out-of-rating supply deliberately to the running 16 MHz MCU. Stop for overheating, shorts, unexpected reset loops or invalid supply voltage.
- First qualify the unchanged baseline; compare candidate under identical conditions only after separate authorization. No hardware tests have been performed here.

## Acceptance matrix
The following counts are proposed internal engineering screening criteria, not USB-IF certification requirements. Apply to baseline and candidate, with each supported controller and relevant cable orientation; record individual failures and evidence in `validation/v0.113/bench-results-template.csv`. Never mark an unperformed test PASS. No-controller tests omit button checks. Host idle is not proof of bus suspend; verify bus state using the measurement fixture.

| ID | Test | Proposed pass criterion |
|---|---|---|
| T01 | Initial enumeration | 10/10 cold connections enumerate as expected HID on Windows; no unknown device or reset loop |
| T02 | All 12 SNES buttons | Each press/release correct; D-pad directions, combinations and neutral state agree with active baseline |
| T03 | Normal HID idle/active | 10 minutes each, no lost device, stuck input or observable report regression; record report timing |
| T04 | Host suspend | Confirm actual bus suspend, with and without controller; capture settling and current |
| T05 | Suspend current | Total bus current including controller <=2.5 mA under applicable USB suspend measurement conditions, including instrument uncertainty; use applicable USB-IF procedure for formal compliance |
| T06 | Host resume | 100/100 confirmed suspend/resume cycles per configuration; correct HID after resume, no hang or unintended disconnect; record latency |
| T07 | Disconnect/reconnect | 20/20 trials including disconnect while suspended; correct enumeration and HID after reconnection |
| T08 | Host reset/power cycle | 10/10 each; recovery without unintended state or stuck button |
| T09 | USB active current | Measure before and after configuration and during polling; remain within applicable USB power rules and existing 100 mA descriptor budget when configured |
| T10 | Voltage margin | VCC/UVCC/AVCC and UCAP within applicable device specifications during operating states and transitions; VCC >=4.5 V at 16 MHz, including uncertainty. Record J2 supply; assess controller specification separately |
| T11 | Rollback | Known-good baseline recoverable and correctly operating; no uncontrolled fuse/lock changes |

For suspend current, record steady and transient traces, measurement interval and one-second average where applicable, no-controller and each attached-controller case. Use the USB-IF electrical compliance procedure for exact timing/averaging and limits; this matrix is pre-compliance only. A measured value plus stated uncertainty above the limit is not a demonstrated pass. Host-initiated resume only: remote wake is not advertised or implemented. Any failed or incomplete promotion gate retains the original active firmware. Document deviations; no automatic promotion.

## Supply voltage decision review
Prior v0.108 power audit gives VCC 3.839 mV modeled trace-only loss at a hypothetical 100 mA. With 4.4 V at the USB input the resulting 4.396 V is below the 4.5 V minimum for 16 MHz. A 4.3 V BOD is not a 4.5 V guarantee. Do not claim rated operation at 4.4 V from successful enumeration or brief testing. Options for a later isolated review:

| Option | Benefit | Outstanding work |
|---|---|---|
| Retain 16 MHz and explicitly restrict supported supply envelope | No design changes | Cannot claim unrestricted USB operation; establish actual rail bounds, port/cable conditions, compliance implications |
| Keep 16 MHz crystal and investigate an 8 MHz CPU prescaler | Potential improved CPU voltage margin without changing reference crystal | Confirm device/USB PLL clock architecture and electrical ratings; F_CPU delays, SNES protocol timing, HID behavior, start-up/reset and fuse settings; separate candidate/build and physical testing |
| Regulated/boosted supply architecture | Potential controlled MCU voltage | USB inrush/current budget, regulator tolerances and efficiency, USB transceiver supply requirements, controller voltage and signal levels, ISP backfeed, layout and BOM; full revalidation |
| Controller load switching | May reduce suspend current | Does not solve active voltage margin by itself; default state, GPIO back-power, controller restart, inrush and switching latency need separate analysis |

No architecture selected and no power circuit or clock changes made. Controller remains powered during candidate suspend. Current compliance and voltage rating are independent gates. See `docs/SUSPEND_POWER_REVIEW_v0.111.md` for prior references to the Microchip datasheet and USB-IF electrical ECN. Physical connector measurements, case fit, 0.9 mm rail strength, USB impedance, sourcing, USB identifier authorization and manufacturing gates remain open. No fabrication or GitHub publication approval.
