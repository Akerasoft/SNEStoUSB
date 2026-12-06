# v0.83 — Crystal oscillator design review

2026-12-05. Documentation and tooling revision; v0.81 hardware remains the validated baseline. No fabrication approval.

## Source evidence
Active v0.82 PCB, BOM_v0.36.csv, and archived validation/v0.81/filled/SNEStoUSB.kicad_pcb (capture hash verified against manifest). The current C6/C7 PCB values are both 18pF_TBD; Y1 is 16MHz. Candidate ABM3B-16.000MHZ-12-B2-T is listed in the earlier BOM but exact orderable MPN has not been confirmed. Abracon family ordering code indicates 12 pF load, -20 to +70 C, 20 ppm initial tolerance, default stability; 16 MHz family ESR max 50 ohm, drive typical 10 uW/max 100 uW. Verify exact orderable part with supplier before commitment. A separately listed 12 pF alternate is ABM3B-16.000MHZ-12-B3Y-T (25 ppm initial, 30 ppm stability); not selected or approved. Do not confuse with the default 18 pF ABM3B-16.000MHZ-B2-T.

## Footprint hold point
ABM3B Rev U page 3: pin 1 and 3 crystal, pins 2 and 4 GND, matching current board. Generic 5032 pad size 1.60 x 1.30 mm vs recommended 1.80 x 1.20 mm; center spacing X 3.30 vs 4.00 mm, Y 2.00 vs 2.40 mm. Correct pin mapping does not establish assembly fit. Manufacturer land pattern differs; confirm exact part and implement project-local part-specific footprint, reroute and revalidate. No current footprint modification; avoid changing a generic library or silently approving a non-matching footprint. Nominal body 5.0 x 3.2 mm, max height 1.1 mm. Confirm paste mask and assembly tolerances.

## Load capacitance estimate
For equal external caps, first-order CL = Cext/2 + Cstray, with Cstray an effective combined pin/PCB parasitic term. For a 12 pF crystal, Cstray assumed 2/3/4/5 pF gives Cext 20/18/16/14 pF. Thus 18 pF is plausible if effective stray is 3 pF, but not verified. For an 18 pF crystal and 3 pF stray, estimate 30 pF each, outside the ATmega16U2 low-power 8–16 MHz datasheet guidance of 12–22 pF each. Preserve provisional 18pF_TBD and C0G/NP0 requirement; do not finalize BOM. Verify oscillator mode and actual fuses, startup margin, drive level, frequency over temperature/voltage, and USB enumeration on prototype. Never assume F_CPU programs fuses. Use a suitable low-capacitance measurement technique to avoid perturbing the oscillator.

## Measured geometry
| Path | XTAL1 | XTAL2 |
|---|---:|---:|
| MCU to crystal | 6.872 mm | 7.303 mm |
| Crystal to capacitor | 4.504 mm | 3.500 mm |
| Total trace | 11.375 mm | 10.803 mm |
| Bottom trace | 0.000 mm | 5.103 mm |
| Signal vias | 0 | 2 |

XTAL2 uses a 5.103 mm bottom-layer segment with two vias; prefer short same-side routing in a future localized placement/routing revision. Load capacitor ground-pad centers are 3.100 mm (C6) and 3.688 mm (C7) from nearest ground via, not actual return path lengths. All five sampled oscillator ground-pad centers are in saved top GND fill. The crystal body centerline screen finds 3.743 mm of unrelated B.Cu USB_DM trace underneath nominal Y1 body; this is a potential coupling issue, not proof of noise. Avoid unrelated traces under crystal where practical and coordinate layout with the corrected land pattern. XTAL1 opposite-layer coverage 9.645/11.375 mm; XTAL2 F.Cu 4.103/5.700 mm and B.Cu 1.338/5.103 mm. Ground coverage is not an oscillator performance target by itself: extra copper changes parasitics. Preserve existing zones until routing and load choices are reviewed together. Microchip guidance favors short same-side routes, nearby capacitors and shielding, with unrelated traces away from the oscillator.

## Reproducibility and decisions
Run `python .\tools\crystal_audit.py .\validation\v0.81\filled\SNEStoUSB.kicad_pcb`. Four graph/coordinate unit tests pass, unfilled board rejected. No hardware, firmware, enclosure, BOM or design rule modifications. Exact MPN, actual fuse readback, impedance and physical testing not verified; no fabrication approval. Next: crystal part/land-pattern correction candidate and coordinated oscillator rerouting, retaining v0.81 rollback. PCBWay stackup, mechanical fit, VID/PID, licensing and GitHub publication deferred/open as applicable.

## External sources (reviewed 2026-12-05)
- Abracon ABM3B family datasheet Rev U, pp. 1–3: https://abracon.com/Resonators/abm3b.pdf
- Microchip AVR hardware design considerations, capacitor guidance: https://onlinedocs.microchip.com/oxy/GUID-F626284A-58F0-4C25-A6F3-0EA5054F3E2B-en-US-6/GUID-782EECEC-624C-42AB-BB63-677EC267B920.html
- ATmega16U2 low-power oscillator table (datasheet mirror): https://www.alldatasheet.es/html-pdf/313554/ATMEL/ATMEGA16U2/4764/30/ATMEGA16U2.html
- Microchip external oscillator layout guidance: https://onlinedocs.microchip.com/oxy/GUID-3AFF556D-77AD-488F-9A04-CD7AAB8F7DBC-en-US-1/GUID-AA04B64F-3C38-4E1C-8B51-49DE3CFE2419.html
- Distributor listing of alternate (not selected): https://www.digikey.com/en/products/detail/abracon-llc/ABM3B-16-000MHZ-12-B3Y-T/15909088
