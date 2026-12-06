# Copyright (c) Akerasoft 2026
# Licensed under the LUFA-style modified MIT terms; see firmware/LICENSE.txt.
.DEFAULT_GOAL := all
MCU = atmega16u2
ARCH = AVR8
BOARD = NONE
# CPU prescaled /2; USB PLL uses the undivided 16 MHz crystal.
F_CPU = 8000000
F_USB = 16000000
OPTIMIZATION = s
TARGET = snestousb
LUFA_PATH ?= LUFA/LUFA
SRC = src/main.c src/snes.c src/gamepad.c src/descriptors.c $(filter-out %/HIDParser.c,$(LUFA_SRC_USB_DEVICE)) $(LUFA_PATH)/Drivers/USB/Class/Device/HIDClassDevice.c
USB_VID ?= 0x03EB
USB_PID ?= 0x2043
CC_FLAGS = -Werror -DUSE_FLASH_DESCRIPTORS -DFIXED_CONTROL_ENDPOINT_SIZE=8 -DFIXED_NUM_CONFIGURATIONS=1 -DUSB_DEVICE_ONLY -DUSB_VID=$(USB_VID) -DUSB_PID=$(USB_PID)
LD_FLAGS = -Wl,--fatal-warnings

include $(LUFA_PATH)/Build/lufa_core.mk
include $(LUFA_PATH)/Build/lufa_sources.mk
include $(LUFA_PATH)/Build/lufa_build.mk

# Stage 2: additional diagnostics for application translation units only.
$(OBJDIR)/main.o $(OBJDIR)/snes.o $(OBJDIR)/gamepad.o $(OBJDIR)/descriptors.o: C_FLAGS += -Wextra -Wformat=2 -Wshadow -Wundef -Wmissing-prototypes -Wconversion -Wsign-conversion
