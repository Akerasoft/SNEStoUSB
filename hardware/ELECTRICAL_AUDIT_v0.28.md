# v0.28 electrical audit — not fabrication ready

GCT USB4105 drawing rev B, sheet 1: https://datasheets.ibselectronics.com/USB4105-GF-A-GCT-datasheet-166929323.pdf
ST USBLC6-2 functional diagram: https://datasheets.b-cdn.net/files/USBLC6-2SC6-STMicroelectronics-datasheet-525477.pdf ; current manufacturer page https://www.st.com/content/st_com/en/technical-documents/DS4260.html

J1 schematic labels agree with drawing: A1 A12 B1 B12 GND; A4 A9 B4 B9 5V; A5 CC1; B5 CC2; A6 B6 USB_DP; A7 B7 USB_DM; A8 B8 NC. Shield symbol was S1 but actual footprint uses SH four times. Corrected symbol pin number to SH in embedded and external library; assigned standard footprint. D1 existing schematic labels agree with ST diagram: 1/6 USB_DP, 3/4 USB_DM, 2 GND, 5 5V. No D1 schematic change needed.

U1 original manufacturer pin drawing not verified; existing mapping must not be treated as correct. J1/D1 physical placement and land-pattern dimensional comparison remain pending. PCB unchanged. Do not route or fabricate. Re-run ERC and DRC after schematic changes. Prior Windows v0.27: ERC 0/0, DRC 0 violations and 36 unconnected pads, firmware PASS; ignored checks remain.
