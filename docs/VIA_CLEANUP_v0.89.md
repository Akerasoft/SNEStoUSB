# v0.89 — C4 orphan ground via correction

## Scope
The v0.88 standard and filled DRC each report one `via_dangling` warning at (124.700, 109.000) GND, zero unconnected pads and zero footprint errors. ERC and firmware build pass. Old C4 ground connection was removed in v0.88 but its via remained. Remove exactly that via (UUID 752e44d9-cb36-4772-bd00-abbd28341e3d); keep every other PCB record unchanged. No DRC waivers, severity changes, track changes or new via.

## Verification
All eight user files archived under `validation/v0.88/windows/` with failed status. Independently reproduce power and oscillator reports and USB ground projection from the failed filled review. Capture manifest unavailable. Static comparison confirms only one via removed, USB routing audit unchanged and power audit unchanged except board hash. C4 supply path 1.546417 mm, duplicate power segments zero. See v0.89 JSON evidence and tests.

## Acceptance
Run `validate.ps1`, then `capture-ground.ps1` using Windows KiCad. Require all five standard gates PASS, zero DRC/ERC warnings or errors, zero unconnected pads/footprint errors, no ignored checks, source/filled manifest hashes match, USB ground projection no regression from v0.85, 128/128 original USB and 128/128 oscillator via samples. Generate oscillator and power audits on latest filled review copy. Retain v0.85 validated hardware baseline until passed.

## Open gates
AVCC filter remains unimplemented; 16 MHz supply envelope, suspend power, exact capacitor selection, PCBWay stackup/impedance, mechanical and manufacturing checks, physical prototype testing, licensing and VID/PID review remain open. No fabrication approval or GitHub change.
