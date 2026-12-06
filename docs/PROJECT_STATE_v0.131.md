# SNEStoUSB project state checkpoint v0.131

Date: 2026-12-06
Repository: `Akerasoft/SNEStoUSB`
Working branch: `feature/prerelease1`
Baseline commit: `418720352f26c3e8a44f8b757f604dfca2d0df2e` (v0.130)

## Current state

The owner confirmed the CNC-machined enclosure bottom/base material is ABS and approved the documented tapped-thread proposal. This checkpoint records the decision and the outstanding supplier confirmation. It does not authorize fabrication.

## Approved fastening proposal

| Location | Quantity | Thread | Target internal class | Existing tap-drill bore | Effective straight blind-bore depth |
|---|---:|---|---|---:|---:|
| PCB mounting standoffs | 4 | M3 × 0.5 | 6H | 2.50 mm | 4.00 mm |
| Lid fastening bosses | 4 | M2 × 0.4 | 6H | 1.60 mm | 4.50 mm |

- Fastener type: conventional ISO metric coarse machine screws; A2 stainless recommended.
- Self-tapping/thread-forming screws are not the selected process.
- Tap only the eight holes in the ABS base. Do not tap PCB or lid clearance holes.
- Keep holes blind; do not break through the enclosure floor.
- Preserve all existing boss geometry, hole locations and bore diameters.

The stated depths are existing straight bore depths, not guaranteed fully formed thread engagement. Tap lead/chamfer and runout reduce usable full-thread length.

## Supplier confirmation still required

1. Confirm the actual ABS grade and suitability for the specified threads.
2. Confirm target 6H feasibility and achievable fully formed thread engagement within the existing bores.
3. Confirm tapping process, drill/tap depth and that holes remain blind.
4. Recommend safe installation torque.
5. Recommend/confirm screw lengths, head style and drive against the mating stack-up.

If the existing geometry cannot meet the requirements, the manufacturer must stop and request owner review. No unapproved geometry changes.

## Current verification and limitations

- The current FreeCAD macro was updated in v0.130 with fastening comments and a new output folder; no geometry statements were changed.
- The versioned macro, enclosure README, root requirements ledger, fastener specification and validation note are committed in v0.130.
- No FreeCAD execution, regenerated native FCStd, physical screw-fit, torque, pull-out or stripping test has been completed.
- Supplier-message dispatch and response have not been verified.
- Fabrication remains on hold.

## Next action

Obtain written manufacturer confirmation of ABS thread feasibility, usable engagement, tapping method and torque, plus recommended screw dimensions. Then update the fastener specification/BOM if needed.

Related records:
- `docs/ENCLOSURE_ABS_FASTENERS_v0.113.md`
- `enclosure/SNEStoUSB_Enclosure_v0.113.FCMacro`
- `validation/v0.113/fastener-specification.txt`
- Root `requirements.md`, section v0.131
