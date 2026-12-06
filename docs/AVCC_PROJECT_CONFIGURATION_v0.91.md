# v0.91 — AVCC proposal configuration correction

The v0.90 user ERC report is archived verbatim in `validation/v0.90/avcc-proposal-erc.rpt`: 22 lib_symbol_issues and 18 footprint_link_issues, 0 errors; four ignored checks. Matching project file was absent. v0.91 adds a separate candidate directory with same schematic, existing library table paths, and project file cloned from validated hardware (only meta.filename changed). All ERC rule severities and pin map preserved, no exclusions. Static audit resolves all 22 symbol instances and 18 local footprint instances. Four instances use KiCad installed standard libraries; availability must be confirmed by real ERC. Missing project is likely cause, not verified until Windows rerun.

## Routing correction
Prior two-layer search allowed a candidate at (125,119.5) inside MCU courtyard because individual line outlines were screened without filling the interior. Rejected; the filled courtyard bounding box overlap is recorded in routing-screen.json. Two corrected searches were bounded and timed out. No complete PCB route or component move adopted. Consider coordinated relocation of adjacent passives or backside placement with assembly, ground-plane and enclosure review. Do not reuse invalid placement counts as valid routed designs.

## Validation
Run `powershell.exe -ExecutionPolicy Bypass -File .\validate-avcc-proposal.ps1`. Upload the ERC report and capture JSON even if it fails. Optional `python .\tools\avcc_project_audit.py .\design-candidates\avcc-v0.91`. Actual ERC/PowerShell not executed in development environment. Active v0.89 hardware unchanged. No fabrication approval, GitHub deferred.
