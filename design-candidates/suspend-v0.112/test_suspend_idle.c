/* Host mock: tests the real helper's logic/call order, not AVR timing. */
#include <assert.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
enum { DEVICE_STATE_Unattached, DEVICE_STATE_Powered, DEVICE_STATE_Default, DEVICE_STATE_Addressed, DEVICE_STATE_Configured, DEVICE_STATE_Suspended };
enum { FRZCLK=5, USB_INT_WAKEUPI=2 };
enum { SM0=1, SM1=2, SM2=3 };
static volatile uint8_t SMCR;
static uint8_t USB_DeviceState,USBCON;
static bool wake_enabled,interrupts,sleep_armed,wake_on_sleep;
static char calls[16]; static unsigned pos;
static void mark(char c) { assert(pos<sizeof(calls)-1);calls[pos++]=c;calls[pos]='\0'; }
static void cli(void) {assert(interrupts);interrupts=false;mark('C');}
static void sei(void) {assert(!interrupts);interrupts=true;mark('I');}
static bool USB_INT_IsEnabled(uint8_t interrupt) {assert(interrupt==USB_INT_WAKEUPI);assert(!interrupts);return wake_enabled;}
static void sleep_enable(void) {assert(!interrupts);sleep_armed=true;mark('E');}
static void sleep_cpu(void) {assert(interrupts&&sleep_armed);mark('S');if(wake_on_sleep){USB_DeviceState=DEVICE_STATE_Configured;USBCON=0;wake_enabled=false;}}
static void sleep_disable(void) {assert(interrupts&&sleep_armed);sleep_armed=false;mark('D');}
#include "suspend_idle.h"
static void reset(uint8_t state,bool frozen,bool wake) {USB_DeviceState=state;USBCON=frozen?(uint8_t)(1u<<FRZCLK):0u;wake_enabled=wake;interrupts=true;sleep_armed=false;pos=0;calls[0]='\0';wake_on_sleep=false;}
int main(void) {
 for (unsigned value=0; value<256u; ++value) {
  SMCR=(uint8_t)value; suspend_select_idle_mode();
  assert(SMCR==(uint8_t)(value & 0xf1u));
 }
 puts("PASS: all 256 SMCR starting values; Idle selected, other bits preserved");
 unsigned tested=0;
 for(uint8_t state=0;state<=DEVICE_STATE_Suspended;++state)for(unsigned freeze=0;freeze<2;++freeze)for(unsigned wake=0;wake<2;++wake){
  reset(state,freeze!=0,wake!=0);bool expected=state==DEVICE_STATE_Unattached&&freeze!=0&&wake!=0;
  assert(suspend_idle_if_safe()==expected);assert(strcmp(calls,expected?"CEISD":"CI")==0);assert(interrupts&&!sleep_armed);++tested;
 }
 reset(DEVICE_STATE_Unattached,true,true);wake_on_sleep=true;assert(suspend_idle_if_safe());assert(USB_DeviceState==DEVICE_STATE_Configured);pos=0;calls[0]='\0';assert(!suspend_idle_if_safe());assert(strcmp(calls,"CI")==0);
 printf("PASS: %u state/clock/wake combinations plus simulated wake and re-entry\n",tested);return 0;
}
