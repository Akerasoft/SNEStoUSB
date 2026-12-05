/* Copyright (c) Akerasoft 2026 */
/* Licensed under the LUFA-style modified MIT terms; see firmware/LICENSE.txt. */
#include "snes.h"
#include <avr/io.h>
#include <util/delay.h>

/* Proposed wiring: PD0=clock, PD1=latch, PD2=serial data. */
#define SNES_CLOCK_BIT  PD0
#define SNES_LATCH_BIT  PD1
#define SNES_DATA_BIT   PD2

#define SNES_CLOCK_HIGH() (PORTD |=  (1u << SNES_CLOCK_BIT))
#define SNES_CLOCK_LOW()  (PORTD &= (uint8_t)~(1u << SNES_CLOCK_BIT))
#define SNES_LATCH_HIGH() (PORTD |=  (1u << SNES_LATCH_BIT))
#define SNES_LATCH_LOW()  (PORTD &= (uint8_t)~(1u << SNES_LATCH_BIT))

void snes_init(void)
{
    /* Clock and latch are outputs; data is input with pull-up enabled. */
    DDRD |= (1u << SNES_CLOCK_BIT) | (1u << SNES_LATCH_BIT);
    DDRD &= (uint8_t)~(1u << SNES_DATA_BIT);
    PORTD |= (1u << SNES_DATA_BIT);
    SNES_CLOCK_HIGH();
    SNES_LATCH_LOW();
}

uint16_t snes_read_buttons(void)
{
    uint16_t result = 0;

    /* Latch controller button states into its shift register. */
    SNES_LATCH_HIGH();
    _delay_us(12);
    SNES_LATCH_LOW();

    /* SNES serial data is active-low; bit 1 means pressed in this API. */
    for (uint8_t bit = 0; bit < 16; ++bit) {
        if ((PIND & (1u << SNES_DATA_BIT)) == 0 && bit < 12) {
            result |= (uint16_t)(1u << bit);
        }

        SNES_CLOCK_LOW();
        _delay_us(6);
        SNES_CLOCK_HIGH();
        _delay_us(6);
    }

    return result;
}
