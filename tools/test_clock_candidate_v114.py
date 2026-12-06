import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from prepare_clock_candidate_v114 import ROOT, CANDIDATE, prepare


class ClockCandidateTests(unittest.TestCase):
    def test_manifest(self):
        manifest = json.loads((CANDIDATE/'baseline-sha256.json').read_text())
        for name, digest in manifest.items():
            self.assertEqual(hashlib.sha256((ROOT/'firmware'/name).read_bytes()).hexdigest(), digest, name)

    def test_makefile_only_clock_difference(self):
        base = (ROOT/'firmware/Makefile').read_text()
        expected = base.replace('F_CPU = 16000000\nF_USB = $(F_CPU)', '# CPU prescaled /2; USB PLL uses the undivided 16 MHz crystal.\nF_CPU = 8000000\nF_USB = 16000000')
        self.assertEqual((CANDIDATE/'Makefile').read_text(), expected)

    def test_main_only_clock_difference(self):
        base = (ROOT/'firmware/src/main.c').read_text()
        actual = (CANDIDATE/'main.c').read_text()
        self.assertIn('F_CPU != 8000000UL', actual)
        self.assertIn('F_USB != 16000000UL', actual)
        self.assertLess(actual.index('clock_prescale_set(clock_div_2)'), actual.index('snes_init();'))
        self.assertNotIn('suspend_idle', actual)
        expected = base.replace('clock_prescale_set(clock_div_1)', 'clock_prescale_set(clock_div_2)')
        start = actual.index('\n#if !defined(F_CPU)')
        end = actual.index('\nstatic uint8_t previous', start)
        self.assertEqual(actual[:start]+actual[end:], expected)

    def test_lufa_pll_source(self):
        header = (ROOT/'firmware/LUFA/LUFA/Drivers/USB/Core/AVR8/USBController_AVR8.h').read_text()
        block = header.split('#elif (F_USB == 16000000)',1)[1].split('#elif',1)[0]
        self.assertIn('__AVR_ATmega16U2__', block)
        self.assertIn('(1 << PLLP0)', block)
        self.assertIn('PLLCSR = (USB_PLL_PSC | (1 << PLLE));', header)

    def test_materialization(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)/'candidate'
            prepare(path)
            manifest = json.loads((CANDIDATE/'baseline-sha256.json').read_text())
            for name, digest in manifest.items():
                expected = hashlib.sha256((CANDIDATE/Path(name).name).read_bytes()).hexdigest() if name in ('Makefile','src/main.c') else digest
                self.assertEqual(hashlib.sha256((path/name).read_bytes()).hexdigest(), expected, name)
            for name in ('snestousb.hex','snestousb.elf','snestousb.lss','snestousb.map','obj'):
                self.assertFalse((path/name).exists())
            with self.assertRaises(ValueError): prepare(path)
