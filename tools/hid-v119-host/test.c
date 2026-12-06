#include "HIDClassDevice.h"
#include "gamepad.h"
#include <assert.h>
#include <stdio.h>
struct Request USB_ControlRequest;
uint8_t USB_DeviceState=DEVICE_STATE_Configured;
static bool setup,ready=true,force; static unsigned callbacks,control,out,in,status,writes,cases; static uint8_t answer[2],id_override,error; static uint16_t n_override=2,frame=1,pressed=0x80;
static uint8_t prev[2]; static USB_ClassInfo_HID_Device_t h={.Config={.InterfaceNumber=0,.PrevReportINBufferSize=2,.PrevReportINBuffer=prev,.ReportINEndpoint={.Address=0x81}}};
bool Endpoint_IsSETUPReceived(void){return setup;} void Endpoint_SelectEndpoint(uint8_t ep){(void)ep;} void Endpoint_ClearSETUP(void){setup=false;} void Endpoint_ClearStatusStage(void){status++;} void Endpoint_ClearOUT(void){out++;} void Endpoint_ClearIN(void){in++;} void Endpoint_Write_8(uint8_t b){(void)b;assert(!"unexpected report ID write");} bool Endpoint_ConfigureEndpointTable(Endpoint_t*ep,uint8_t n){return ep->Type==3&&n==1;} bool Endpoint_IsReadWriteAllowed(void){return ready;} uint16_t USB_Device_GetFrameNumber(void){return frame;}
uint8_t Endpoint_Write_Control_Stream_LE(const void*p,uint16_t n){assert(n<=2);control++;memcpy(answer,p,n<USB_ControlRequest.wLength?n:USB_ControlRequest.wLength);return error;}
void Endpoint_Write_Stream_LE(const void*p,uint16_t n,void*q){(void)q;assert(n==2);writes++;memcpy(answer,p,n);}
bool CALLBACK_HID_Device_CreateHIDReport(USB_ClassInfo_HID_Device_t*i,uint8_t*id,uint8_t t,void*p,uint16_t*n){(void)i;assert(t==0);callbacks++;*id=id_override;*n=n_override;GamepadReport r=gamepad_map(pressed);memcpy(p,&r,2);return force;}
static void reset(void){setup=true;callbacks=control=out=in=status=writes=0;id_override=error=0;n_override=2;memset(answer,0,sizeof(answer));}
static void req(uint8_t t,uint8_t b,uint16_t v,uint16_t i,uint16_t l){reset();USB_ControlRequest=(struct Request){t,b,v,i,l};HID_Device_ProcessControlRequest(&h);cases++;}
static void rejected(void){assert(setup&&!callbacks&&!control&&!out&&!status&&!in&&!writes);}
int main(void){assert(HID_Device_ConfigureEndpoints(&h));assert(h.State.IdleCount==500);
 for(unsigned l=0;l<=65535u;l++){req(0x21,9,0x0200,0,(uint16_t)l);rejected();req(0x21,9,0x0301,0,(uint16_t)l);rejected();}
 for(unsigned t=0;t<256;t++){req((uint8_t)t,1,0x0100,0,2);if(t==0xa1)assert(!setup&&callbacks==1&&control==1&&out==1);else rejected();}
 for(unsigned v=0;v<=65535u;v++){req(0xa1,1,(uint16_t)v,0,2);if(v==0x0100)assert(!setup&&callbacks==1&&control==1);else rejected();}
 for(unsigned l=0;l<=65535u;l++){req(0xa1,1,0x0100,0,(uint16_t)l);if(!l)rejected();else{GamepadReport r=gamepad_map(pressed);assert(!setup&&control==1&&out==1&&answer[0]==r.buttons);if(l>=2)assert(answer[1]==r.hat);}}
 req(0xa1,1,0x0100,1,2);rejected(); req(0xa1,3,0,0,1);rejected();req(0x21,11,1,0,0);rejected();
 for(unsigned v=0;v<256;v++){req(0x21,10,(uint16_t)(v<<8),0,0);assert(!setup&&status==1&&h.State.IdleCount==v*4);req(0xa1,2,0,0,1);assert(!setup&&control==1&&out==1&&answer[0]==v);}
 req(0x21,10,1,0,0);rejected();req(0x21,10,0,0,1);rejected();req(0xa1,2,0,0,2);rejected();req(0xa1,2,1,0,1);rejected();
 reset();USB_ControlRequest=(struct Request){0xa1,1,0x0100,0,2};id_override=1;HID_Device_ProcessControlRequest(&h);assert(setup&&callbacks==1&&!control);cases++;reset();n_override=3;HID_Device_ProcessControlRequest(&h);assert(setup&&callbacks==1&&!control);cases++;reset();error=1;HID_Device_ProcessControlRequest(&h);assert(!setup&&control==1&&!out);cases++;
 reset();h.Config.PrevReportINBufferSize=3;HID_Device_ProcessControlRequest(&h);rejected();HID_Device_USBTask(&h);assert(!callbacks&&!writes);cases++;h.Config.PrevReportINBufferSize=2;
 reset();force=true;HID_Device_USBTask(&h);assert(callbacks==1&&writes==1&&in==1);GamepadReport r=gamepad_map(pressed);assert(answer[0]==r.buttons&&answer[1]==r.hat);cases++;reset();HID_Device_USBTask(&h);assert(!callbacks&&!writes);cases++;frame++;reset();n_override=3;HID_Device_USBTask(&h);assert(callbacks==1&&!writes);cases++;reset();id_override=1;HID_Device_USBTask(&h);assert(callbacks==1&&!writes);cases++;
 reset();USB_DeviceState=0;HID_Device_USBTask(&h);assert(!callbacks&&!writes);cases++;USB_DeviceState=DEVICE_STATE_Configured;ready=false;reset();HID_Device_USBTask(&h);assert(!callbacks&&!writes);cases++;
 printf("PASS: %u host-mock scenarios; fixed-size driver compiled with -Werror -Wvla\n",cases);return 0;}
