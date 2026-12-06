# SNEStoUSB — ABS enclosure fastener specification v0.113

Date: 2026-12-06
Project branch: `feature/prerelease1`
Status: Owner-approved thread selection; supplier confirmation required

## Material and fastening decision

The owner confirmed the enclosure bottom/base is CNC-machined ABS. The selected process is conventional tapping for metric machine screws, not self-tapping or thread-forming screws.

| Location in ABS base | Qty | Internal thread | Target tolerance | Tap-drill diameter | Existing effective cylindrical bore depth |
|---|---:|---|---|---:|---:|
| PCB mounting standoffs | 4 | M3 × 0.5 | 6H | 2.50 mm | 4.00 mm |
| Lid fastening bosses | 4 | M2 × 0.4 | 6H | 1.60 mm | 4.50 mm |

Recommended screw material/type: A2 stainless ISO metric machine screws. Screw lengths, head style and drive are not yet selected.

## CAD geometry interpretation

The FreeCAD macro's `cyl(x,y,z,r,h)` helper takes a radius, not a diameter.

- M3 PCB standoffs: radius 1.25 mm gives a 2.50 mm bore. The cutter begins at the floor top (z=2.0 mm) and has a 4.10 mm length; its 0.10 mm extension above the standoff top is boolean cleanup. Effective straight cylindrical bore depth in the standoff is 4.00 mm.
- M2 lid bosses: radius 0.80 mm gives a 1.60 mm bore. The cutter begins 0.50 mm below the boss top and has a 4.60 mm length; its 0.10 mm extension above the boss top is boolean cleanup. Effective straight cylindrical bore depth in the boss is 4.50 mm.
- The PCB and lid holes are clearance holes and must not be tapped.
- The holes are blind. No drill/tap operation may break through the enclosure floor.

These depths describe existing CAD bores. They do not guarantee the same length of fully formed internal thread: tap lead/chamfer and runout consume some depth. The supplier must confirm achievable full-thread engagement, 6H feasibility in the actual ABS grade, tap/drill depth allowance, and safe installation torque without breakthrough or boss damage. If the existing geometry is insufficient, the supplier must stop and request a design decision rather than alter it unilaterally.

## Scope of this update

- Updated comments in the synchronized current FreeCAD macro and created versioned macro `SNEStoUSB_Enclosure_v0.113.FCMacro`.
- Updated macro output directory to `~/SNEStoUSB_enclosure_v0.113_output` to avoid overwriting prior generated files.
- Updated enclosure README and root `requirements.md`.
- No CAD geometry statements, hole positions, bore diameters, enclosure dimensions, STEP files or STL files changed.
- FreeCAD execution, regenerated FCStd, sample tapping, screw fit, pull-out/stripping strength and torque tests were not performed.

## Supplier confirmation required

1. Confirm ABS grade and suitability for M3 × 0.5 and M2 × 0.4 tapped threads, target 6H.
2. Confirm usable fully formed thread engagement possible within 4.00 mm M3 and 4.50 mm M2 cylindrical bores, accounting for tap lead/runout.
3. Confirm drill depth and tapping method will keep all holes blind and avoid breakthrough.
4. Recommend installation torque and confirm screw lengths/head style/drive against the supplied mating stack-up.
5. Stop and request approval if any geometry change is needed.

No fabrication authorization is implied by this specification.
