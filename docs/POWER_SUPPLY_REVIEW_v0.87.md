# v0.87 — USB VBUS, decoupling and power integrity review

Status: engineering review only, no hardware changes, no fabrication approval. v0.85 is the validated hardware/firmware baseline, archived in v0.86. All existing project files remain unchanged except root requirements.md.

## Observations and design gates

- U1.4 VCC, U1.31 UVCC and U1.32 AVCC are all on the same direct 5V net. U1.3 and U1.28 are GND. C1 connects UCAP to GND (1 uF), and C2/C3/C4 are each 100 nF on 5V. C5 is 4.7 uF on 5V. Both CC pins have separate 5.1 kΩ pulldowns. All four J1 VBUS pads are on 5V. J2 controller supply, J3 ISP power and D1 rail clamp also share 5V. These observations come from the actual active board, not a new schematic.
- Microchip datasheet §2.2.3 recommends a low-pass feed from VCC to AVCC (PLL and comparator). Figure 20-3 also shows a simplified direct bus-powered supply. Treat the absence of a dedicated filter as a design review item, not a proven functional failure. Evaluate a low-DCR ferrite or suitable filter with local 100 nF, check impedance/resonance and allowable AVCC–VCC difference, then separate net and reroute in a validated candidate. No part or filter selected here.
- UCAP nominal value agrees with §20.3.3; specify 1 uF ±10% and evaluate effective capacitance over DC bias, temperature, tolerance and aging. Existing BOM does not specify a tolerance or exact MPN. C1 supply path is 3.838 mm. Review ground path/loop and closer placement; do not assume path length establishes regulator stability.
- Nominal VBUS capacitance directly on 5V is 5.0 uF (4.7 + 3 × 0.1); C1 is on regulator output and not directly included. At 5 V, ideal direct-capacitor charge is 25 uC. At hypothetical +20% tolerance of all direct caps, 6.0 uF and 30 uC. Not an inrush measurement; effective capacitance, controller capacitance, regulator startup and USB attach transient are unmeasured. Microchip recommends 10 uF on VBUS; reconcile this with USB inrush before increasing C5 (10 uF plus other caps/tolerance may exceed simple 10 uF design screen). Keep 4.7 uF provisional.
- 16 MHz requires VCC ≥4.5 V per device speed grade. USB 2.0 low-power downstream supply can be 4.4 V, before further board loss. A direct bus-powered 16 MHz design cannot guarantee this margin under all USB 2.0 conditions. BOD candidate 4.3 V (4.1–4.5 V tolerance) is not a 4.5 V guarantee. Before fabrication resolve supported port/cable envelope or architecture (e.g. regulated supply or lower CPU clock with verified timing/PLL). Do not change oscillator/fuses or claim universal USB operation now.
- Firmware declares 100 mA bus-powered, not a measured consumption limit. Main loop continuously executes USB tasks, no application suspend handler or sleep call. Bundled LUFA disables automatic PLL during suspend and restores it on wake; this alone is not proof of ≤2.5 mA total bus suspend current. Attached SNES controller remains powered. Evaluate actual current and need for low-power firmware/controller power gating before release. No remote wake descriptor enabled.
- J3.2 is hardwired to USB VBUS. Do not use programmer target power concurrently with a host connection. With programmer-powered target, disconnect USB physically; with USB-powered target, use programmer voltage sense only, verify no source contention/backfeed. No power switching or isolation on board.

## Geometry and illustrative DC screen

Run `python tools/power_path_audit.py hardware/SNEStoUSB.kicad_pcb`. Assumptions: 35 µm copper, 20 °C, shortest modeled resistance among endpoint-connected tracks, via/through-hole transitions zero resistance. This omits ground return, pads, contacts, cable, actual load sharing and transients. 100 mA hypothetical single-path load; not a guaranteed bound or measurement. Source/filled audit match except SHA-256. One duplicate 5V track record is deduplicated in the graph; retain board bytes for now, clean in next revision and revalidate.

| VBUS destination | Track path mm | Estimated trace drop at 100 mA (mV) |
|---|---:|---:|
| VCC U1.4 | 19.483 | 3.839 |
| UVCC U1.31 | 25.683 | 5.060 |
| AVCC U1.32 | 24.883 | 4.903 |
| J2.1 | 40.962 | 8.071 |
| J3.2 | 60.832 | 11.986 |

Supply-side paths only: U1.27→C1 3.838 mm; U1.4→C3 6.463 mm; U1.31→C2 4.239 mm; U1.32→C4 8.039 mm. Assignment is an engineering review choice; all C2–C4 share a net, not independent feeds. Prefer shorter local supply and return loops, check via locations and USB geometry after changes.

## Prototype verification plan (not executed)

1. Unpowered: inspect polarity, all VBUS contacts, CC resistors, absence of shorts between VBUS/GND/UCAP and correct programmer wiring. Confirm selected MPNs and actual capacitor tolerance/DC bias curves. Use current-limited isolated bench supply and disconnect host when sourcing externally.
2. Characterize rails at U1 VCC, UVCC, AVCC and UCAP with short-ground oscilloscope probe. At supported operating conditions, ensure 4.5–5.5 V at MCU supplies for 16 MHz and appropriate regulator output (USB pads 3.0–3.6 V per §20.2). Test startup, resets, hot plug, controller connection, all buttons, worst supported cables and ports. Do not deliberately operate 16 MHz below rated voltage as a passing condition; test brownout/reset separately with appropriate current limits.
3. Measure total current including controller before configuration and in active mode (≤100 mA declared), suspend (≤2.5 mA per USB-IF ECN; measure after settling per test procedure), resume and unplug. Verify both USB-C orientations. Use approved test fixture for inrush and back-voltage. No simultaneous power sources on unisolated VBUS.
4. Measure AVCC ripple/PLL operation with selected filter, evaluate transient behavior, oscillator startup, UCAP stability and capacitor effective capacitance. Record scope traces, current, supply, cable, firmware hash, controller variant and temperature. Pass criteria for ripple/settling must be based on regulator/MCU specifications and agreed test procedure, not invented numeric limits.
5. Full KiCad ERC/DRC and filled ground review after any changes; preserve USB coverage, oscillator vias and all previous validation gates. No fabrication release until design gates and pre-production review are resolved; physical checks are prototype qualification gates.

## References

- Microchip ATmega8U2/16U2/32U2 datasheet, pp. 1, 4–5, 185–189: https://ww1.microchip.com/downloads/en/DeviceDoc/doc7799.pdf
- Microchip AVR digital supply guidance: https://onlinedocs.microchip.com/oxy/GUID-F626284A-58F0-4C25-A6F3-0EA5054F3E2B-en-US-6/GUID-CC81E0B7-6F43-47A3-B90A-1D521C9E3EE4.html
- USB-IF compliance updates, suspend current ECN: https://compliance.usb.org/index.asp?UpdateFile=Electrical
- USB-IF USB 2.0 specification and ECNs: https://www.usb.org/documents?search=USB+2.0
- Tektronix USB 2.0 physical-layer testing (low-power supply envelope): https://www.tek.com/en/documents/application-note/understanding-and-performing-usb-20-physical-layer-testing
- Analog Devices USB power/inrush overview (historical design screen, consult applicable current USB-IF test procedure): https://www.analog.com/en/resources/technical-articles/usb-battery-charging-overview--maxim-integrated.html
