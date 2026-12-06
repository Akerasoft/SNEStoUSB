/*
             LUFA Library
     Copyright (C) Dean Camera, 2017.

  dean [at] fourwalledcubicle [dot] com
           www.lufa-lib.org
*/

/*
  Copyright 2017  Dean Camera (dean [at] fourwalledcubicle [dot] com)

  Permission to use, copy, modify, distribute, and sell this
  software and its documentation for any purpose is hereby granted
  without fee, provided that the above copyright notice appear in
  all copies and that both that the copyright notice and this
  permission notice and warranty disclaimer appear in supporting
  documentation, and that the name of the author not be used in
  advertising or publicity pertaining to distribution of the
  software without specific, written prior permission.

  The author disclaims all warranties with regard to this
  software, including all implied warranties of merchantability
  and fitness.  In no event shall the author be liable for any
  special, indirect or consequential damages or any damages
  whatsoever resulting from loss of use, data or profits, whether
  in an action of contract, negligence or other tortious action,
  arising out of or in connection with the use or performance of
  this software.
*/

#define  __INCLUDE_FROM_USB_DRIVER
#include "../../Core/USBMode.h"

#if defined(USB_CAN_BE_DEVICE)

#define  __INCLUDE_FROM_HID_DRIVER
#define  __INCLUDE_FROM_HID_DEVICE_C
#include "HIDClassDevice.h"

/* Akerasoft v0.119: intentionally project-specific, input-only HID driver.
 * Descriptor: one two-byte input report, no report IDs, non-boot interface.
 * Leave unsupported SETUP requests pending for the USB core's STALL path.
 */
#define SNESTOUSB_INPUT_REPORT_BYTES 2u

void HID_Device_ProcessControlRequest(USB_ClassInfo_HID_Device_t* const HIDInterfaceInfo)
{
    if (!Endpoint_IsSETUPReceived() ||
        USB_ControlRequest.wIndex != HIDInterfaceInfo->Config.InterfaceNumber ||
        HIDInterfaceInfo->Config.PrevReportINBufferSize != SNESTOUSB_INPUT_REPORT_BYTES)
      return;

    switch (USB_ControlRequest.bRequest)
    {
        case HID_REQ_GetReport:
            if (USB_ControlRequest.bmRequestType == (REQDIR_DEVICETOHOST | REQTYPE_CLASS | REQREC_INTERFACE) &&
                USB_ControlRequest.wValue == 0x0100u && USB_ControlRequest.wLength != 0u)
            {
                uint8_t ReportData[SNESTOUSB_INPUT_REPORT_BYTES] = {0};
                uint8_t ReportID = 0;
                uint16_t ReportSize = 0;
                CALLBACK_HID_Device_CreateHIDReport(HIDInterfaceInfo, &ReportID, HID_REPORT_ITEM_In, ReportData, &ReportSize);
                if (ReportID != 0u || ReportSize != sizeof(ReportData))
                  return;
                if (HIDInterfaceInfo->Config.PrevReportINBuffer != NULL)
                  memcpy(HIDInterfaceInfo->Config.PrevReportINBuffer, ReportData, sizeof(ReportData));
                Endpoint_SelectEndpoint(ENDPOINT_CONTROLEP);
                Endpoint_ClearSETUP();
                /* LUFA control stream truncates to wLength and handles short packets. */
                if (Endpoint_Write_Control_Stream_LE(ReportData, ReportSize) == ENDPOINT_RWCSTREAM_NoError)
                  Endpoint_ClearOUT();
            }
            break;
        case HID_REQ_SetIdle:
            if (USB_ControlRequest.bmRequestType == (REQDIR_HOSTTODEVICE | REQTYPE_CLASS | REQREC_INTERFACE) &&
                (USB_ControlRequest.wValue & 0xFFu) == 0u && USB_ControlRequest.wLength == 0u)
            {
                Endpoint_ClearSETUP();
                Endpoint_ClearStatusStage();
                HIDInterfaceInfo->State.IdleCount = ((USB_ControlRequest.wValue & 0xFF00u) >> 6);
            }
            break;
        case HID_REQ_GetIdle:
            if (USB_ControlRequest.bmRequestType == (REQDIR_DEVICETOHOST | REQTYPE_CLASS | REQREC_INTERFACE) &&
                USB_ControlRequest.wValue == 0u && USB_ControlRequest.wLength == 1u)
            {
                uint8_t Idle = (uint8_t)(HIDInterfaceInfo->State.IdleCount >> 2);
                Endpoint_ClearSETUP();
                if (Endpoint_Write_Control_Stream_LE(&Idle, sizeof(Idle)) == ENDPOINT_RWCSTREAM_NoError)
                  Endpoint_ClearOUT();
            }
            break;
        /* No Output/Feature reports or boot protocol are declared. */
        case HID_REQ_SetReport:
        case HID_REQ_GetProtocol:
        case HID_REQ_SetProtocol:
        default:
            break;
    }
}

bool HID_Device_ConfigureEndpoints(USB_ClassInfo_HID_Device_t* const HIDInterfaceInfo)
{
	memset(&HIDInterfaceInfo->State, 0x00, sizeof(HIDInterfaceInfo->State));
	HIDInterfaceInfo->State.UsingReportProtocol = true;
	HIDInterfaceInfo->State.IdleCount           = 500;

	HIDInterfaceInfo->Config.ReportINEndpoint.Type = EP_TYPE_INTERRUPT;

	if (!(Endpoint_ConfigureEndpointTable(&HIDInterfaceInfo->Config.ReportINEndpoint, 1)))
	  return false;

	return true;
}

void HID_Device_USBTask(USB_ClassInfo_HID_Device_t* const HIDInterfaceInfo)
{
	if (USB_DeviceState != DEVICE_STATE_Configured ||
	    HIDInterfaceInfo->Config.PrevReportINBufferSize != SNESTOUSB_INPUT_REPORT_BYTES)
	  return;

	if (HIDInterfaceInfo->State.PrevFrameNum == USB_Device_GetFrameNumber())
	{
		#if defined(USB_DEVICE_OPT_LOWSPEED)
		if (!(USB_Options & USB_DEVICE_OPT_LOWSPEED))
		  return;
		#else
		return;
		#endif
	}

	Endpoint_SelectEndpoint(HIDInterfaceInfo->Config.ReportINEndpoint.Address);

	if (Endpoint_IsReadWriteAllowed())
	{
		uint8_t  ReportINData[SNESTOUSB_INPUT_REPORT_BYTES];
		uint8_t  ReportID     = 0;
		uint16_t ReportINSize = 0;

		memset(ReportINData, 0, sizeof(ReportINData));

		bool ForceSend         = CALLBACK_HID_Device_CreateHIDReport(HIDInterfaceInfo, &ReportID, HID_REPORT_ITEM_In,
		                                                             ReportINData, &ReportINSize);
		if (ReportID != 0u || ReportINSize != sizeof(ReportINData))
		  return;
		bool StatesChanged     = false;
		bool IdlePeriodElapsed = (HIDInterfaceInfo->State.IdleCount && !(HIDInterfaceInfo->State.IdleMSRemaining));

		if (HIDInterfaceInfo->Config.PrevReportINBuffer != NULL)
		{
			StatesChanged = (memcmp(ReportINData, HIDInterfaceInfo->Config.PrevReportINBuffer, ReportINSize) != 0);
			memcpy(HIDInterfaceInfo->Config.PrevReportINBuffer, ReportINData, HIDInterfaceInfo->Config.PrevReportINBufferSize);
		}

		if (ReportINSize && (ForceSend || StatesChanged || IdlePeriodElapsed))
		{
			HIDInterfaceInfo->State.IdleMSRemaining = HIDInterfaceInfo->State.IdleCount;

			Endpoint_SelectEndpoint(HIDInterfaceInfo->Config.ReportINEndpoint.Address);

			if (ReportID)
			  Endpoint_Write_8(ReportID);

			Endpoint_Write_Stream_LE(ReportINData, ReportINSize, NULL);

			Endpoint_ClearIN();
		}

		HIDInterfaceInfo->State.PrevFrameNum = USB_Device_GetFrameNumber();
	}
}

#endif

