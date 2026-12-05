/* Copyright (c) Akerasoft 2026 */
/* Licensed under the LUFA-style modified MIT terms; see firmware/LICENSE.txt. */
#ifndef SNES_H
#define SNES_H

#include <stdint.h>

/* Button bit positions in the 12-bit result, in SNES serial order. */
enum {
    SNES_B = 0, SNES_Y, SNES_SELECT, SNES_START,
    SNES_UP, SNES_DOWN, SNES_LEFT, SNES_RIGHT,
    SNES_A, SNES_X, SNES_L, SNES_R
};

void snes_init(void);
uint16_t snes_read_buttons(void);

#endif
