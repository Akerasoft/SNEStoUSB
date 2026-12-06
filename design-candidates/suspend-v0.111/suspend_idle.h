/* Copyright (c) Akerasoft 2026. Modified MIT; see firmware/LICENSE.txt. */
#ifndef SNESTOUSB_SUSPEND_IDLE_H
#define SNESTOUSB_SUSPEND_IDLE_H

/* Main-loop context only; entered with interrupts enabled. LUFA Series 2
 * maps suspend to Unattached without NO_LIMITED_CONTROLLER_CONNECT.
 * Do not infer suspend from Unattached alone. No remote wake or PLL changes.
 */
static inline bool suspend_idle_if_safe(void)
{
    cli();
    if (USB_DeviceState == DEVICE_STATE_Unattached &&
        (USBCON & (1u << FRZCLK)) != 0u &&
        USB_INT_IsEnabled(USB_INT_WAKEUPI)) {
        sleep_enable();
        /* AVR executes the instruction after SEI before servicing pending
         * interrupts. Keep sleep_cpu immediately adjacent to sei. */
        sei();
        sleep_cpu();
        sleep_disable();
        return true;
    }
    sei();
    return false;
}
#endif
