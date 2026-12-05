# Validation gate v0.16

Run from PowerShell with KiCad 8+ CLI, AVR-GCC, GNU Make and Git installed:

```powershell
powershell -ExecutionPolicy Bypass -File .\validate.ps1 -FetchLufa
```

If KiCad is not on PATH, supply `-KiCadCli 'C:\Program Files\KiCad\8.0\bin\kicad-cli.exe'` (adjust version). Each check runs independently and writes a summary CSV; ERC/DRC reports are written when KiCad can parse the inputs. A missing tool or command failure is a failed gate, not a pass. Send the reports and console build errors back for correction.

Manual gates (not covered by script):
- Verify manufacturer pinouts and land patterns, complete missing footprints, synchronize schematic and PCB, route all nets and fill zones. Review ERC/DRC findings and schematic-to-PCB parity in KiCad.
- Execute enclosure macro in FreeCAD; check base/lid solids, mounting alignment, connector plug access, screw clearance and component interference; export and test print.
- Confirm physical SNES socket fit and library redistribution license.
- After electrical review and prototype assembly, check power before programming, USB enumeration and all controller inputs in Windows joy.cpl.

No manufacturing release until these gates are satisfied. Script is unexecuted in the authoring environment.
