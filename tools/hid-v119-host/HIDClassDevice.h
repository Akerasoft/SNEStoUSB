/* Host-only LUFA interface mock. Not target firmware. */
#include <stdbool.h>
#include <stdint.h>
#include <stddef.h>
#include <string.h>
#define REQDIR_DEVICETOHOST 0x80u
#define REQDIR_HOSTTODEVICE 0u
#define REQTYPE_CLASS 0x20u
#define REQREC_INTERFACE 1u
#define HID_REQ_GetReport 1u
#define HID_REQ_GetIdle 2u
#define HID_REQ_GetProtocol 3u
#define HID_REQ_SetReport 9u
#define HID_REQ_SetIdle 10u
#define HID_REQ_SetProtocol 11u
#define HID_REPORT_ITEM_In 0u
#define ENDPOINT_CONTROLEP 0u
#define ENDPOINT_RWCSTREAM_NoError 0u
#define EP_TYPE_INTERRUPT 3u
#define DEVICE_STATE_Configured 4u
typedef struct {uint8_t Address,Type,Size,Banks;} Endpoint_t;
typedef struct {struct {uint8_t InterfaceNumber,PrevReportINBufferSize; void *PrevReportINBuffer; Endpoint_t ReportINEndpoint;} Config; struct {bool UsingReportProtocol; uint16_t IdleCount,IdleMSRemaining,PrevFrameNum;} State;} USB_ClassInfo_HID_Device_t;
extern struct Request {uint8_t bmRequestType,bRequest; uint16_t wValue,wIndex,wLength;} USB_ControlRequest;
extern uint8_t USB_DeviceState;
bool Endpoint_IsSETUPReceived(void); void Endpoint_SelectEndpoint(uint8_t); void Endpoint_ClearSETUP(void); void Endpoint_ClearStatusStage(void); void Endpoint_ClearOUT(void); void Endpoint_ClearIN(void); void Endpoint_Write_8(uint8_t); bool Endpoint_ConfigureEndpointTable(Endpoint_t*,uint8_t); bool Endpoint_IsReadWriteAllowed(void); uint16_t USB_Device_GetFrameNumber(void); uint8_t Endpoint_Write_Control_Stream_LE(const void*,uint16_t); void Endpoint_Write_Stream_LE(const void*,uint16_t,void*);
bool CALLBACK_HID_Device_CreateHIDReport(USB_ClassInfo_HID_Device_t*,uint8_t*,uint8_t,void*,uint16_t*);
void HID_Device_ProcessControlRequest(USB_ClassInfo_HID_Device_t*); bool HID_Device_ConfigureEndpoints(USB_ClassInfo_HID_Device_t*); void HID_Device_USBTask(USB_ClassInfo_HID_Device_t*);
