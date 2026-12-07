# v0.138 — PCB REV A manufacturing export review (2026-12-07)

Owner supplied commit 3c78455f58b4144a24fbf08ab66392b2947c3c93 ("new gerbers and drill file and position file"). Merge f4b5023f629f1bec0b5f7fa58ddb0fd3192e9cd8 contains both that commit and the v0.137 checkpoint. Active PCB blob 419e3afc7f1934c0229371c689c9e7b442b220cf is unchanged. This supersedes the v0.137 export availability finding.

## Offline inspection

- hardware/gerbers: nine Gerber layers (all terminate M02), plated and nonplated drill files, job file and plotting log. KiCad 10.0.8, 2026-12-07. Job nominal 1.6 mm, two layers; exact Edge.Cuts centerline 60 × 55 mm. Job bounding dimensions 60.05 × 55.05 mm reflect the 0.05 mm profile stroke extent; revision metadata is rev? despite physical PCB REV A marking.
- PTH and NPTH non-comment command sequences exactly match v0.128: 61 plated round holes, four plated routed slots and four 3.2 mm NPTH holes.
- After excluding comments and attribute records, B.Cu, B.Paste and Edge.Cuts command sequences match v0.128. F.Cu, F.Mask, B.Mask and F.Paste flash coordinates and associated aperture definitions match the earlier files as multisets (139, 111, 37 and 74 flashes respectively). Their complete command sequences differ; this is not complete CAM equivalence or electrical net comparison.
- Bottom legend contains plotted strokes in all five expected text bands at board y=130, 131.4, 132.8, 134.2 and 135.6 mm. No independent visual render or character-by-character verification. Owner's PCB-editor legibility and clearance inspection remains recorded as owner-reported.
- hardware/positions/SNEStoUSB-all.pos: 22 top-side component rows, all match source footprint origins and rotations (with Y sign inversion). H1–H4 are omitted; J1, J2, J3 are included, unlike the earlier SMD-only placement list. Confirm assembly supplier requirements for mixed technology and rotations.
- Job reports nominal FR4 stackup; actual vendor stackup and impedance not confirmed. The plotting report is not a DRC report. Current-revision raw DRC report, warnings/exclusions, ERC and schematic/PCB parity not independently verified. C6/C7 remain 18pF_TBD.

## Disposition

Latest exports located and partially inspected. Retain older evidence unchanged. Full visual CAM review, electrical comparison, exact source/export reproducibility, manufacturer confirmation, BOM closure, connector fit and production approval remain outstanding. Submit only the updated exports for PCBWay review, not the earlier v0.128 package. No fabrication authorization or firmware/PCB design change.


## Subsequent order identification (v0.139)

Owner identifies PCBWay order W400230ASJ214 as the order for these updated Gerbers. W400230ASJ210 refers to the earlier package. Order association is owner-reported; supplier acceptance, actual uploaded-file identity and production authorization are not verified.
