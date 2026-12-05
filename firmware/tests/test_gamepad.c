/* Copyright (c) Akerasoft 2026 */
/* Licensed under the LUFA-style modified MIT terms; see firmware/LICENSE.txt. */
#include <stdio.h>
#include <stdint.h>
#include "gamepad.h"
#include "snes.h"

_Static_assert(sizeof(GamepadReport) == 2, "HID report must be two bytes");
_Static_assert(SNES_B == 0 && SNES_Y == 1 && SNES_SELECT == 2 && SNES_START == 3 && SNES_UP == 4 && SNES_DOWN == 5 && SNES_LEFT == 6 && SNES_RIGHT == 7 && SNES_A == 8 && SNES_X == 9 && SNES_L == 10 && SNES_R == 11, "SNES serial order");
int main(void) {
    /* Independent truth table indexed by raw direction nibble U,D,L,R. */
    static const uint8_t hats[16] = {8,0,4,8,6,7,5,6,2,1,3,2,8,0,4,8};
    for (uint32_t p = 0; p < 65536u; ++p) {
        const uint8_t buttons = (uint8_t)((p & 1u) | ((p >> 7) & 2u) | ((p << 1) & 4u) | ((p >> 6) & 8u) | ((p >> 6) & 16u) | ((p >> 6) & 32u) | ((p << 4) & 192u));
        const uint8_t hat = hats[(p >> 4) & 15u];
        GamepadReport r = gamepad_map((uint16_t)p);
        if (r.buttons != buttons || r.hat != hat) {
            fprintf(stderr, "FAIL input=%04lx buttons=%u expected=%u hat=%u expected=%u\n", (unsigned long)p, r.buttons, buttons, r.hat, hat);
            return 1;
        }
    }
    puts("PASS: 65536 input patterns; button mapping, hat mapping, reserved bits; 2-byte report");
    return 0;
}
