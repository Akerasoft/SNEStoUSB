# v0.124 — Combined firmware build verification

Owner-supplied AVR-GCC 15.1.0 Windows build of v0.123. All five original artifacts are preserved (binary/listing/map filenames normalized) under validation/v0.124. This is an offline review, not an independent source rebuild or a release approval.

## Findings
- 14 target translation units, 8 MHz F_CPU, 16 MHz F_USB, ATmega16U2, -Werror and successful fatal-warning link; zero logged diagnostics.
- All 250 HEX records validate. ELF load bytes exactly equal the contiguous HEX image at 0x0000–0x0F73 (3956 bytes). LSS matches all 3922 text bytes; map matches section geometry. 34 initialized data bytes, 16 BSS bytes, 50/512 static SRAM. 8332 bytes before proposed boot boundary 0x3000. Eight negative controls rejected.
- Main grew from 0x40 to 0x72 bytes (+50). All 3532 post-main text bytes are identical after relocation by 0x32; all 34 initialized data bytes are identical. Five startup bytes differ (USB interrupt vector displacement, initialized-data load address, startup exit jump). HID code and existing USB ISR remain byte-identical after relocation.
- 15 instruction groups checked: prescale before init; SNES latch/clock delays and 16 iterations; PLL start/lock on init and wake; idle mask 0xF1; masked guard tests Unattached, FRZCLK and WAKEUPE; sleep enable; adjacent SEI at 0x170 and SLEEP at 0x172; clear SE and recheck after return; restore interrupts and poll on false guard; suspend freeze/PLL off and wake unfreeze. Actual electrical timing and bus wake not measured.
- Recalculated fixed-frame call graph: foreground 127 B, ISR 19 B, total 146 B, conditional remainder 316 B. HID control and task frames 15 and 19 B respectively. No indirect transfers or recursive edges; three SEI sites all in main; SP write sites match relocated fixed-frame functions. This is a conservative screening estimate, not a certified maximum or runtime watermark. See JSON for chains and limitations.

## Repeat
From project root, with Python 3 and GNU readelf: `python tools/verify_integrated_v124.py`. Prior v0.123 source/host results remain in validation/v0.123; not rerun in this milestone.

## Readiness
P01 offline pass; P02 static only. P07/P09/P13 remain blocked. Next milestone: review consolidated prototype programming/bench readiness, reconcile clock and BOD/USB regulator constraints with suspend test criteria, prepare read-only signature/fuse/lock and recovery checklist, resolve USB identity authorization and define runtime stack/current/USB acceptance gates. No additional build currently required. Actual reset clock, fuse/lock readback, bootloader compatibility/backup, independent rebuild, stack watermark, controller supply and total suspend current, electrical operation and physical gates remain pending. No fabrication, flashing, fuse changes, promotion or GitHub publication approved.
