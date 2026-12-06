# v0.58 USB routing preparation — 2026-12-05

## Validated baseline
v0.57 Windows DRC: zero violations, 10 unconnected pads, zero footprint errors; ERC zero messages; firmware build command passed. Five ignored DRC and four ignored ERC checks remain. No PCB changes in this revision.

## Direct top-layer screening
Existing pads approximated by rectangles/circles and tracks/vias by buffered geometry. Direct centerlines screened at 0.25 mm width and 0.20 mm clearance (0.325 mm centerline-to-obstacle threshold). Does not assess simultaneous pair routing, exact pad shapes, drilled-hole clearances, impedance or actual filled plane. No-obstruction results are not approved routes.

| Net | Endpoints | Direct length (mm) | Potential foreign-net obstructions |
|---|---|---:|---|
| USB_DM | J1.B7 → J1.A7 | 1.595 | 5V |
| USB_DP | J1.B6 → J1.A6 | 1.595 | 5V |
| USB_DM | D1.3 → D1.4 | 2.275 | 5V |
| USB_DP | D1.1 → D1.6 | 2.275 | None in model |
| USB_DM | J1.A7 → D1.3 | 4.786 | None in model |
| USB_DP | J1.A6 → D1.1 | 5.001 | GND |
| USB_DM | D1.4 → R4.1 | 11.651 | 5V, GND, USB_DP, XTAL1, XTAL2 |
| USB_DP | D1.6 → R3.1 | 12.154 | GND, XTAL1, XTAL2 |
| MCU_DM | R4.2 → U1.30 | 7.076 | 5V |
| MCU_DP | R3.2 → U1.29 | 10.571 | 5V, GND, MCU_DM |

## Routing decisions
- J1 duplicate D+/D- pad connections cross in plan view; evaluate short opposite-layer escape paths, retaining ground reference and minimizing stubs. Existing 5V fanout obstructs direct paths.
- D1 pin 3–4 path intersects 5V geometry; evaluate local supply reroute and verify actual ESD device pinout and recommended flow-through routing before modification.
- D1-to-R3/R4 routes encounter oscillator region. Evaluate relocating series resistors as a matched adjacent pair nearer U1 USB pins, and local power redistribution. No placement change approved or implemented here.
- U1 USB pad pitch 0.8 mm; R3/R4 MCU-side pad center spacing about 3.16 mm. Evaluate matched breakout and minimize asymmetric fanout.
- Existing bottom GND zone (net 4) retained; other bottom tracks can interrupt return paths. Inspect actual filled plane and keep high-speed return path continuous.
- USB full-speed 12 Mbps, nominal differential impedance 90 ohms. Final trace width and spacing pending PCBWay actual dielectric thickness, Dk, finished copper, solder mask assumptions, recommended geometry/tolerance and impedance-control pricing. Do not treat 0.25 mm default track width as impedance-verified.
- Keep existing PCBWay standard-line design rules unchanged. Check actual pair gap, neckdowns, vias, skew, stubs and reference-plane continuity before release.

## Next milestone
v0.59: evaluate local USB placement and power-track reorganization, then validate any physical modifications. Final impedance geometry remains pending manufacturer confirmation. Archive retains all previous source and validation history. Not fabrication ready.
