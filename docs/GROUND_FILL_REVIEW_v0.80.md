# v0.80 — Filled ground-plane evidence capture

## Baseline and scope
v0.79 Windows reports (20261205-154023): ERC, DRC, firmware and both diagnostic gates PASS; zero DRC violations, unconnected pads, footprint errors, ERC messages or ignored ERC/DRC checks. AVR-GCC 15.1.0 completed 14 compilation units, zero errors/warnings, 4304 bytes flash and 50 bytes static SRAM. Preserve board, project, rules, firmware and enclosure unchanged. Neither actual filled polygons nor new electrical results are available in this archive.

## Capture on Windows
From the extracted SNEStoUSB root, with KiCad and Python on PATH:

```powershell
powershell.exe -ExecutionPolicy Bypass -File .\capture-ground.ps1
```

This creates a uniquely timestamped `validation/ground-review-.../hardware` copy including the matching project, custom rules and local libraries. KiCad refills and saves only that copy; its DRC must pass before the polygon screen runs. The active PCB hash is checked. No existing project design is intentionally overwritten. The new evidence consists of `hardware/SNEStoUSB.kicad_pcb`, `filled-drc.rpt`, `ground-capture.json`, and `ground-fill-audit.json` in the output folder. Upload all four. The audit requires standard-library Python only. CLI reference: https://docs.kicad.org/10.0/en/cli/cli.html (PCB DRC, `--refill-zones` and `--save-board`).

If the installed CLI lacks `--save-board`, open the **review copy** shown by the script in KiCad PCB Editor, press B to refill, then Ctrl+S. Run DRC in that copy and save its report. From the project root, use the actual path to the review copy:

```powershell
python .\tools\ground_fill_audit.py '.\validation\ground-review-<timestamp>\hardware\SNEStoUSB.kicad_pcb' --output '.\ground-fill-audit.json'
```

Replace `<timestamp>` with the actual folder name; upload the saved copy, DRC report and JSON. Do not substitute the unfilled source. If the capture script fails for another reason, retain the copy and error output; do not assume the result is validated.

## Review gates (not yet verified)
- Inspect filled F.Cu and B.Cu individually, compare ground coverage and investigate apparent discontinuities, narrow necks, islands and thermal spokes. Polygon record counts are not independent connected component counts.
- Inspect annular contact at the two added GND stitching vias, near the two USB D− layer transitions. Audit reports 32 midpoint-annulus samples per layer, not a connectivity proof.
- Inspect D1 ground/ESD paths and J1 shield/A1 ground continuity, especially the pads excluded from direct F.Cu connection; confirm the intended B.Cu thermal connections and solderability.
- Check crystal Y1 and load capacitors C6/C7 for copper proximity, thermal connections and potential parasitic capacitance; review against component/MCU requirements.
- Inspect USB opposite-layer projected ground gaps, especially B.Cu D− under localized F.Cu zone. This is a sampled centerline projection, not a return-path analysis or impedance solver; narrow gaps may be missed. No numeric coverage threshold has been approved.
- PCBWay stackup/90-ohm verification, fabrication files, mechanical fit, licensing/VID/PID and physical test remain pending. No fabrication approval. GitHub publication deferred.

## Tool checks
Four synthetic unit tests passed: known coverage and via annulus samples, missing-fill rejection, named-net syntax, and a bridged hole. The actual source board is correctly rejected because its ground zones have no saved polygons. KiCad and PowerShell were unavailable locally; capture workflow and real KiCad-generated polygon interpretation require Windows evidence. The separate capture workflow does not alter the existing `validate.ps1` gate.
