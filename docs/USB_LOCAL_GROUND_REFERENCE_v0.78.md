# v0.78 — Local USB ground-reference candidate

2026-12-05. Hardware candidate, not fabrication approved. Validated rollback v0.75 (v0.77 board bytes identical). Existing reports in validation/v0.75 remain baseline evidence; no new Windows run performed.

Added localized F.Cu GND zone, nominal outline x=100.5–122.5 mm, y=105.5–126.5 mm (462 mm² before clearance/filled-island removal). Same 0.30 mm zone clearance, 0.25 mm minimum thickness and 0.30 mm thermal gap/bridge settings as existing B.Cu zone; B.Cu zone unchanged. Added two plated GND vias, 0.60 mm pad / 0.30 mm drill / 0.15 mm nominal annulus. No track, signal via, footprint, board outline, stackup or rule changes. No filled polygons saved. The new local pour is intended to provide additional return reference for the bottom D− route and USB-C B contact branch; it is not a controlled-impedance design.

| GND via x,y (mm) | Nearest target signal via distance (mm) | Min screened clearance to any existing copper (mm) | Min hole edge gap (mm) | Estimated silk gap (mm) |
|---|---:|---:|---:|---:|
| 115.2375, 120.15 | 1.020 | 0.420 | 0.720 | 1.955 |
| 120.8209, 112.6163 | 2.000 | 0.596 | 1.700 | 0.358 |

Preliminary Shapely geometric screen uses conservative pad rectangles, circular via buffers, slot holes bounded by circles, and approximate silk boxes/lines; both copper layers screened together for candidate via placement. No actual KiCad DRC or exact mask/text check. Approximate polygon screen subtracts non-GND obstacles with nominal clearance and applies 0.25 mm neck opening; each new via lies in a top region containing one existing GND via and a bottom region containing 13 existing GND vias. This is not a KiCad zone fill and does not model all thermal, mask, shape, island or rule interactions. Crystal/ESD/USB-C areas require actual filled copper review; additional copper may change parasitics and impedance. Retain 2-layer 1.6 mm construction pending PCBWay confirmation. No impedance guarantee or signal integrity test.

Reproducible standard-library USB routing audit confirms exact equality of all prior USB path lengths and signal via counts. Reference screen reports nearest ground via center distances improving from 4.575/3.997 mm to 1.020/2.000 mm. Center distance is not return-path length. Existing top trace projected bottom-plane interruption values unchanged. Actual filled polygons and continuity must be checked on both layers.

Windows gate: run validate.ps1 and upload erc.rpt, drc.rpt, summary.csv, firmware-build.log. In a working copy open PCB Editor, refill zones (B), inspect top and bottom ground continuity, thermal connections, islands, D1 ground, J1 and crystal vicinity. Review Gerbers and verify manufacturer stackup and impedance before fabrication. If fill or DRC fails, correct candidate or restore v0.75. Firmware, enclosure, licensing/VID/PID and deferred GitHub decisions unchanged.
