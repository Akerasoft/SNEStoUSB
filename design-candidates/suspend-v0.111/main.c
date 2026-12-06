/* Copyright (c) Akerasoft 2026 */
/* Licensed under the LUFA-style modified MIT terms; see firmware/LICENSE.txt. */
#include <avr/io.h>
#include <avr/wdt.h>
#include <avr/power.h>
#include <avr/interrupt.h>
#include <avr/sleep.h>
#include "snes.h"
#include "gamepad.h"
#include "descriptors.h"
#include "suspend_idle.h"
static uint8_t previous[sizeof(GamepadReport)];
static USB_ClassInfo_HID_Device_t HID = {.Config={.InterfaceNumber=0,.ReportINEndpoint={.Address=GAMEPAD_EP,.Size=GAMEPAD_EPSIZE,.Banks=1},.PrevReportINBuffer=previous,.PrevReportINBufferSize=sizeof(previous)}};
int main(void) {
 MCUSR &= (uint8_t)~(1u << WDRF); wdt_disable(); clock_prescale_set(clock_div_1);
 snes_init(); USB_Init(USB_OPT_REG_ENABLED | USB_OPT_AUTO_PLL); GlobalInterruptEnable();
 set_sleep_mode(SLEEP_MODE_IDLE);
 for (;;) {
  if (suspend_idle_if_safe()) { continue; }
  HID_Device_USBTask(&HID); USB_USBTask();
 }
}
void EVENT_USB_Device_ConfigurationChanged(void) { HID_Device_ConfigureEndpoints(&HID); USB_Device_EnableSOFEvents(); }
void EVENT_USB_Device_ControlRequest(void) { HID_Device_ProcessControlRequest(&HID); }
void EVENT_USB_Device_StartOfFrame(void) { HID_Device_MillisecondElapsed(&HID); }
bool CALLBACK_HID_Device_CreateHIDReport(USB_ClassInfo_HID_Device_t* const info,uint8_t* const id,const uint8_t type,void* data,uint16_t* const size) {
 (void)info; (void)id; (void)type; *(GamepadReport*)data=gamepad_map(snes_read_buttons()); *size=sizeof(GamepadReport); return false;
}
void CALLBACK_HID_Device_ProcessHIDReport(USB_ClassInfo_HID_Device_t* const info,const uint8_t id,const uint8_t type,const void* data,const uint16_t size) { (void)info;(void)id;(void)type;(void)data;(void)size; }
