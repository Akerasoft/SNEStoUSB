/* Copyright (c) Akerasoft 2026 */
/* Licensed under the LUFA-style modified MIT terms; see firmware/LICENSE.txt. */
#include "descriptors.h"
static const uint8_t PROGMEM Report[] = {
 0x05,0x01,0x09,0x05,0xA1,0x01,
 0x05,0x09,0x19,0x01,0x29,0x08,0x15,0x00,0x25,0x01,0x75,0x01,0x95,0x08,0x81,0x02,
 0x05,0x01,0x09,0x39,0x15,0x00,0x25,0x07,0x35,0x00,0x46,0x3B,0x01,0x65,0x14,
 0x75,0x04,0x95,0x01,0x81,0x42,0x65,0x00,0x75,0x04,0x95,0x01,0x81,0x03,0xC0
};
#ifndef USB_VID
#error Define an authorized USB_VID and USB_PID before building
#endif
#ifndef USB_PID
#error Define an authorized USB_PID before building
#endif
static const USB_Descriptor_Device_t PROGMEM Device = {
 .Header={sizeof(USB_Descriptor_Device_t),DTYPE_Device}, .USBSpecification=VERSION_BCD(2,0,0),
 .Class=0,.SubClass=0,.Protocol=0,.Endpoint0Size=FIXED_CONTROL_ENDPOINT_SIZE,
 .VendorID=USB_VID,.ProductID=USB_PID,.ReleaseNumber=VERSION_BCD(0,5,0),
 .ManufacturerStrIndex=NO_DESCRIPTOR,.ProductStrIndex=NO_DESCRIPTOR,.SerialNumStrIndex=NO_DESCRIPTOR,.NumberOfConfigurations=1
};
static const ConfigurationDescriptor PROGMEM Configuration = {
 .Config={.Header={sizeof(USB_Descriptor_Configuration_Header_t),DTYPE_Configuration},.TotalConfigurationSize=sizeof(ConfigurationDescriptor),.TotalInterfaces=1,.ConfigurationNumber=1,.ConfigurationStrIndex=NO_DESCRIPTOR,.ConfigAttributes=USB_CONFIG_ATTR_RESERVED,.MaxPowerConsumption=USB_CONFIG_POWER_MA(100)},
 .Interface={.Header={sizeof(USB_Descriptor_Interface_t),DTYPE_Interface},.InterfaceNumber=0,.AlternateSetting=0,.TotalEndpoints=1,.Class=HID_CSCP_HIDClass,.SubClass=HID_CSCP_NonBootSubclass,.Protocol=HID_CSCP_NonBootProtocol,.InterfaceStrIndex=NO_DESCRIPTOR},
 .HID={.Header={sizeof(USB_HID_Descriptor_HID_t),HID_DTYPE_HID},.HIDSpec=VERSION_BCD(1,1,1),.CountryCode=0,.TotalReportDescriptors=1,.HIDReportType=HID_DTYPE_Report,.HIDReportLength=sizeof(Report)},
 .Endpoint={.Header={sizeof(USB_Descriptor_Endpoint_t),DTYPE_Endpoint},.EndpointAddress=GAMEPAD_EP,.Attributes=EP_TYPE_INTERRUPT | ENDPOINT_ATTR_NO_SYNC | ENDPOINT_USAGE_DATA,.EndpointSize=GAMEPAD_EPSIZE,.PollingIntervalMS=1}
};
uint16_t CALLBACK_USB_GetDescriptor(const uint16_t wValue,const uint16_t wIndex,const void** const address) {
 (void)wIndex;
 switch(wValue>>8) {
 case DTYPE_Device: *address=&Device; return sizeof(Device);
 case DTYPE_Configuration: *address=&Configuration; return sizeof(Configuration);
 case HID_DTYPE_HID: *address=&Configuration.HID; return sizeof(Configuration.HID);
 case HID_DTYPE_Report: *address=Report; return sizeof(Report);
 default: *address=NULL; return NO_DESCRIPTOR;
 }
}
