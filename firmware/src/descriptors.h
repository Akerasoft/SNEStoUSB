/* Copyright (c) Akerasoft 2026 */
/* Licensed under the LUFA-style modified MIT terms; see firmware/LICENSE.txt. */
#ifndef DESCRIPTORS_H
#define DESCRIPTORS_H
#include <LUFA/Drivers/USB/USB.h>
#define GAMEPAD_EP (ENDPOINT_DIR_IN | 1)
#define GAMEPAD_EPSIZE 8
typedef struct {
 USB_Descriptor_Configuration_Header_t Config;
 USB_Descriptor_Interface_t Interface;
 USB_HID_Descriptor_HID_t HID;
 USB_Descriptor_Endpoint_t Endpoint;
} ConfigurationDescriptor;
#endif
