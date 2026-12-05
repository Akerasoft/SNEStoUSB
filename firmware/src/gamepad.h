/* Copyright (c) Akerasoft 2026 */
/* Licensed under the LUFA-style modified MIT terms; see firmware/LICENSE.txt. */
#ifndef GAMEPAD_H
#define GAMEPAD_H
#include <stdint.h>
typedef struct { uint8_t buttons; uint8_t hat; } GamepadReport;
GamepadReport gamepad_map(uint16_t pressed);
#endif
