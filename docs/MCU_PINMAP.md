# ATmega16U2-AU TQFP-32 pin map

Checked against Microchip ATmega8U2/16U2/32U2 datasheet, Figure 1-1.

| TQFP pin | Signal | Proposed use |
|---:|---|---|
| 1 | XTAL1 | 16 MHz crystal network |
| 2 | XTAL2 / PC0 | 16 MHz crystal network |
| 3 | GND | Ground |
| 4 | VCC | +5 V digital supply |
| 6 | PD0 | SNES clock |
| 7 | PD1 | SNES latch |
| 8 | PD2 | SNES data input |
| 13 | PD7 / HWB | Active-low hardware boot selection |
| 14 | PB0 | Unused |
| 15 | PB1 / SCK | ISP SCK |
| 16 | PB2 / MOSI | ISP MOSI |
| 17 | PB3 / MISO | ISP MISO |
| 24 | PC1 / RESET | Reset and ISP reset |
| 27 | UCAP | 1 uF capacitor to UGND as specified by datasheet |
| 28 | UGND | USB ground |
| 29 | D+ | USB D+ |
| 30 | D- | USB D- |
| 31 | UVCC | USB regulator supply per datasheet reference circuit |
| 32 | AVCC | Analog supply; connect/filter per datasheet |

PD0/PD1/PD2 are pins 6/7/8 respectively. ISP is PB1=SCK (15), PB2=MOSI (16), PB3=MISO (17), plus RESET (24), VCC, and GND.

**USB-C note:** for a USB 2.0 device receptacle, CC1 and CC2 each require their own nominal 5.1 kOhm Rd pull-down to ground. D+/D- routing, series resistors, VBUS/UVCC/VCC/AVCC arrangement, UCAP capacitor, and decoupling must follow the Microchip datasheet/reference design and USB-C requirements. Do not infer all component values from this abbreviated pin table.

Source: Microchip ATmega8U2/16U2/32U2 datasheet: https://ww1.microchip.com/downloads/en/DeviceDoc/doc7799.pdf
