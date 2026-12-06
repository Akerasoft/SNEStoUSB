# v0.31 DRC correction and component selection gate

- Windows v0.30 evidence archived: ERC 0 errors/0 warnings; DRC four hole clearance errors, one silk warning, 56 unconnected items, zero footprint errors; firmware PASS.
- R2 reference moved from local (0,-2) to (0,2), global (108,128) mm. Copper and component position unchanged. Windows DRC pending.
- J1 A1/B12/A12/B1 clearance to NPTH is 0.1944 mm versus 0.25 mm required. No rule exception or geometry change applied. Obtain manufacturer land-pattern drawing and selected fabricator's written NPTH-to-copper capability including tolerances before approving any scoped exception. Four errors remain open.
- Provisional component candidates (not procurement-approved): Y1 Abracon ABM3B-16.000MHZ-12-B2-T (16 MHz, nominal 12 pF; verify exact ordering code, ESR, drive level, package and availability); SW1/SW2 Omron B3U-1000P (top-actuated SMT tactile; verify dimensions, pad mapping and actuator access). No footprint or BOM release change until datasheets are checked. Crystal capacitor values remain provisional.
- MCU manufacturer pinout, schematic/PCB parity, physical connector fit, routing and fabrication approval remain open. No local KiCad or hardware verification performed.
