# v0.81 — Upstream USB ground-reference candidate

Date: 2026-12-05. Status: candidate, not fabrication approved. Validated rollback: v0.80 archive (v0.79 hardware).

## Evidence and rationale
The four v0.80 filled-review files are preserved in validation/v0.80. Source PCB, project and rules hashes match; saved filled board hash matches both JSON files. Independent ground audit matches uploaded JSON (serialized). Filled DRC: 0 violations, 0 unconnected pads, 0 footprint errors. F.Cu ground: 310.719 mm², B.Cu: 2895.026 mm² (summed polygon areas). Baseline MCU_DP/MCU_DM top-side centerlines are fully projected over B.Cu GND; USB_DM top-side 5.408/10.856 mm covered, 5.448 mm uncovered. Both stitching vias: 32/32 samples per layer.

The bottom-layer 5V segment between J1 A9 and the existing 5V via runs diagonally across the upstream D− path projection. Change only this segment; retain all USB copper, components, vias, zone definitions, manufacturing rules and firmware. The 5V width stays 0.25 mm.

## Candidate
Old endpoints: (114.2375,119) to (106.1,122.125). New ordered path: [[114.2375, 119.0], [113.4, 119.0], [113.4, 120.3], [106.1, 122.125]]. Length 8.717 -> 9.662 mm. Minimum screened separation to conservative non-5V copper/pad envelopes: 0.306 mm (0.20 mm copper rule). 556 legal-model candidates screened with a 0.24 mm margin criterion; selected minimum modeled USB overlap then shortest length. The two bends are on a supply trace, not the USB signals.

## Screening, not actual fill
A 0.425 mm buffer around the 5V track represents nominal GND clearance (0.125 mm half width + 0.30 mm zone clearance). Exclude already-modeled clearances of other bottom non-ground copper. USB_DM top centerline overlap attributable to this 5V clearance envelope changes 2.473 -> 0.662 mm; no modeled new USB_DP or MCU-side overlap. Compare against real baseline fill with <=0.05 mm sample spacing: 1.830 mm previously uncovered samples potentially freed, 0.748 mm previously covered samples potentially lost, net opportunity 1.082 mm. Neither area nor coverage improvement is guaranteed after actual fill. Ground-plane topology and thermal spokes may change. No new vias or changes to USB signal lengths. The endpoint path audit is identical before/after.

## Validation required
Run validate.ps1, then capture-ground.ps1. If capture fails, retain DRC and console output. Upload four standard reports and four ground capture outputs. Compare actual USB_DM top coverage to 5.408041 mm of 10.856436 mm baseline; require improvement, preserve 100% MCU-side projection and no regression in USB_DP coverage, zero DRC/ERC/build diagnostics/unconnected/footprint errors; verify stitching samples and manually inspect ground islands, thermal connections and ESD/shield/crystal regions. If no improvement or new issues, revert to v0.80. PCBWay stackup, actual differential impedance, mechanical fit, manufacturing checks, prototype, VID/PID and licensing remain open. No GitHub changes.
