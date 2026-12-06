# v0.90 — Dedicated AVCC filter schematic proposal (not released hardware)

## Verified baseline
All ten v0.89 Windows files archived in validation/v0.89/windows, all five validation gates PASS, both DRC reports and ERC zero, all four capture hashes and all three independent audits match. Active design remains identical to v0.89.

## Candidate implementation
Isolated editable schematic `design-candidates/avcc-v0.90/SNEStoUSB_AVCC_PROPOSAL.kicad_sch` adds FB1 candidate BLM18PG221SN1D and separates U1.32/C4.1 from 5V into AVCC_FILTERED. Static S-expression label/wire comparison passed. Candidate symbol and BOM delta included; no active PCB, schematic, BOM, library or rules changed. ERC for proposal and physical PCB routing remain pending.

## Placement review
Redirecting the feed from inside the MCU to UVCC rather than AVCC is geometrically promising, screened clearance 0.262 mm. Bounded all-top placement searches identified 858 and 1424 eligible component placements, but did not establish a complete accepted route. Two-layer search identified 20 local AVCC via locations, 86 right-side bead/via locations and 1711 in expanded region. These are preliminary placement counts, not successful routes. Searches were bounded and some stopped before exhaustion. Avoid cutting USB reference copper, do not accept a remote filter solely because it routes. Consider coordinated movement of C2, C4, nearby resistors or crystal, or a backside option with explicit enclosure and plane review; preserve short C4 supply path where practical.

## Acceptance
Require independent schematic netlist agreement, exact distinct AVCC and 5V nets bridged only by FB1, both power nets routed without dangling copper, C4 on filtered side, U1.31 and U1.4 on main 5V. Update active schematic/PCB/library/BOM together only after route found; zero DRC/ERC, no waivers, no USB/oscillator coverage regression, 256/256 samples and power audit adapted for filtered topology. Verify bead MPN footprint, DCR including temperature, filter response and damping, actual DC/load current, supply envelope, USB suspend and inrush. 16 MHz 4.5 V minimum and universal USB supply margin remain unresolved. No fabrication approval; GitHub deferred.
