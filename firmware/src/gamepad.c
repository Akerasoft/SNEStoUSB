/* Copyright (c) Akerasoft 2026 */
/* Licensed under the LUFA-style modified MIT terms; see firmware/LICENSE.txt. */
#include "gamepad.h"
#include "snes.h"
GamepadReport gamepad_map(uint16_t p) {
    const uint8_t order[] = {SNES_B,SNES_A,SNES_Y,SNES_X,SNES_L,SNES_R,SNES_SELECT,SNES_START};
    GamepadReport r = {0,8};
    for (uint8_t i=0;i<8;i++) if (p & (1u<<order[i])) r.buttons |= (uint8_t)(1u << i);
    int x = !!(p&(1u<<SNES_RIGHT)) - !!(p&(1u<<SNES_LEFT));
    int y = !!(p&(1u<<SNES_DOWN)) - !!(p&(1u<<SNES_UP));
    static const uint8_t hats[3][3] = {{7,0,1},{6,8,2},{5,4,3}};
    r.hat = hats[y+1][x+1];
    return r;
}
