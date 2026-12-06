# Public prerelease evidence handling

This candidate is prepared for feature/prerelease1, based on master commit d70d200eeeb7a72bcd359057996ceb135b7c2bdb (tree adc42ef13ee6d1941b4f63dc422ef9d287b30fcf). It is not a fabrication release.

The original owner export remains byte-for-byte in the separate cumulative v0.128 ZIP. The raw REVIEW_ONLY.zip is omitted here because it contains a local user-directory path. The extracted commands.log replaces 28 local directory prefixes with <LOCAL>; no command options, exit status or reported findings were intentionally altered. The public output and evidence manifests were recalculated for the redacted log and omitted archive. Original hashes are retained below for provenance. All other extracted CAM outputs, reports, the nested Gerber archive and workbook remain byte-identical.

| Original private artifact | SHA-256 |
|---|---|
| REVIEW_ONLY.zip | c099b8e9b40dfaac52f90ffef879fe1f0085b783bb46297c5a611a541bdc6d8c |
| commands.log | 404c87deeb3bb02b08ff9b3987cb24d6eed1c4d0570a280a5c854ea0a25d6ab4 |
| output-hashes.json | abf771aea8a7b04ebd1a1a6781382fbb7c5ca0a64cfeb10b6578ab71114dcf01 |
| evidence-sha256.json | 69ea19f107137d14a5c7ce48cd5b4ebe8f48a788a5cc9b6f08b40ad7649617f5 |

Publication remains subject to owner review. No active design, fabrication, programming, fuse/lock, or firmware promotion changes are authorized.
