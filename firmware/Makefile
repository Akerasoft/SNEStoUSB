# Copyright (c) Akerasoft 2026
# Licensed under the LUFA-style modified MIT terms; see firmware/LICENSE.txt.
.DEFAULT_GOAL := all
MCU = atmega16u2
ARCH = AVR8
BOARD = NONE
F_CPU = 16000000
F_USB = $(F_CPU)
OPTIMIZATION = s
TARGET = snestousb
LUFA_PATH ?= LUFA/LUFA
SRC = src/main.c src/snes.c src/gamepad.c src/descriptors.c $(LUFA_SRC_USB) $(LUFA_SRC_USBCLASS)
USB_VID ?= 0x03EB
USB_PID ?= 0x2043
CC_FLAGS = -DUSE_FLASH_DESCRIPTORS -DFIXED_CONTROL_ENDPOINT_SIZE=8 -DFIXED_NUM_CONFIGURATIONS=1 -DUSB_DEVICE_ONLY -DUSB_VID=$(USB_VID) -DUSB_PID=$(USB_PID)
LD_FLAGS =

include $(LUFA_PATH)/Build/lufa_core.mk
include $(LUFA_PATH)/Build/lufa_sources.mk
include $(LUFA_PATH)/Build/lufa_build.mk
