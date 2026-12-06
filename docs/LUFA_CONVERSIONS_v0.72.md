# LUFA conversion patch

Explicit casts preserve intended low-byte register writes and AVR-GCC signed-byte behavior. Audio header remains included through USB.h; no broad diagnostic suppression. Fresh fetch patch matches source statements. Target validation pending.

- `LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h`: `UDIEN  &= ~(1 << WAKEUPE);` → `UDIEN  &= (uint8_t)~(1 << WAKEUPE);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h`: `UDIEN  &= ~(1 << SUSPE);` → `UDIEN  &= (uint8_t)~(1 << SUSPE);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h`: `UDIEN  &= ~(1 << EORSTE);` → `UDIEN  &= (uint8_t)~(1 << EORSTE);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h`: `UDIEN  &= ~(1 << SOFE);` → `UDIEN  &= (uint8_t)~(1 << SOFE);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h`: `UEIENX &= ~(1 << RXSTPE);` → `UEIENX &= (uint8_t)~(1 << RXSTPE);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h`: `UDINT  &= ~(1 << WAKEUPI);` → `UDINT  &= (uint8_t)~(1 << WAKEUPI);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h`: `UDINT  &= ~(1 << SUSPI);` → `UDINT  &= (uint8_t)~(1 << SUSPI);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h`: `UDINT  &= ~(1 << EORSTI);` → `UDINT  &= (uint8_t)~(1 << EORSTI);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h`: `UDINT  &= ~(1 << SOFI);` → `UDINT  &= (uint8_t)~(1 << SOFI);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/USBInterrupt_AVR8.h`: `UEINTX &= ~(1 << RXSTPI);` → `UEINTX &= (uint8_t)~(1 << RXSTPI);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/Endpoint_AVR8.h`: `UECONX &= ~(1 << EPEN);` → `UECONX &= (uint8_t)~(1 << EPEN);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/Endpoint_AVR8.h`: `UEINTX &= ~(1 << RXSTPI);` → `UEINTX &= (uint8_t)~(1 << RXSTPI);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/Endpoint_AVR8.h`: `UEINTX &= ~((1 << TXINI) | (1 << FIFOCON));` → `UEINTX &= (uint8_t)~((1 << TXINI) | (1 << FIFOCON));`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/Endpoint_AVR8.h`: `UEINTX &= ~((1 << RXOUTI) | (1 << FIFOCON));` → `UEINTX &= (uint8_t)~((1 << RXOUTI) | (1 << FIFOCON));`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/Endpoint_AVR8.h`: `UECFG0X = ((UECFG0X & ~(1 << EPDIR)) | (DirectionMask ? (1 << EPDIR) : 0));` → `UECFG0X = (uint8_t)((UECFG0X & ~(1 << EPDIR)) | (DirectionMask ? (1 << EPDIR) : 0));`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/Endpoint_AVR8.h`: `UEDATX = (Data >> 8);` → `UEDATX = (uint8_t)(Data >> 8);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/Endpoint_AVR8.h`: `UEDATX = (Data >> 16);` → `UEDATX = (uint8_t)(Data >> 16);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/Endpoint_AVR8.h`: `UEDATX = (Data >> 24);` → `UEDATX = (uint8_t)(Data >> 24);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/USBController_AVR8.h`: `UDCON  &= ~(1 << DETACH);` → `UDCON  &= (uint8_t)~(1 << DETACH);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/USBController_AVR8.h`: `REGCR  &= ~(1 << REGDIS);` → `REGCR  &= (uint8_t)~(1 << REGDIS);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/USBController_AVR8.h`: `USBCON &= ~(1 << FRZCLK);` → `USBCON &= (uint8_t)~(1 << FRZCLK);`
- `LUFA/LUFA/Drivers/USB/Core/AVR8/USBController_AVR8.h`: `USBCON &= ~(1 << USBE);` → `USBCON &= (uint8_t)~(1 << USBE);`
- `LUFA/LUFA/Drivers/USB/Class/Device/AudioClassDevice.h`: `Sample = Endpoint_Read_8();` → `Sample = (int8_t)Endpoint_Read_8();`
- `LUFA/LUFA/Drivers/USB/Class/Device/AudioClassDevice.h`: `Endpoint_Write_8(Sample);` → `Endpoint_Write_8((uint8_t)Sample);`
- `LUFA/LUFA/Drivers/USB/Class/Device/AudioClassDevice.h`: `Endpoint_Write_16_LE(Sample);` → `Endpoint_Write_16_LE((uint16_t)Sample);`
- `LUFA/LUFA/Drivers/USB/Class/Device/AudioClassDevice.h`: `Endpoint_Write_8(Sample >> 16);` → `Endpoint_Write_8((uint8_t)((uint32_t)Sample >> 16));`