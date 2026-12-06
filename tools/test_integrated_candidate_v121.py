"""Check exact composition, baseline preservation, clean staging and build flags."""
import hashlib, json, subprocess, tempfile, unittest
from pathlib import Path
from prepare_integrated_candidate_v121 import ROOT, CANDIDATE, prepare

class IntegratedTests(unittest.TestCase):
    def test_exact_composition(self):
        clock=ROOT/'design-candidates/clock-v0.114'
        hid=ROOT/'design-candidates/hid-v0.119'
        line='_Static_assert(sizeof(GamepadReport) == 2, "Input-only HID report must be two bytes");\n'
        for n in ('Makefile','baseline-sha256.json'):
            self.assertEqual((CANDIDATE/n).read_bytes(),(clock/n).read_bytes())
        self.assertEqual((CANDIDATE/'baseline-sha256.json').read_bytes(),(hid/'baseline-sha256.json').read_bytes())
        self.assertEqual((CANDIDATE/'HIDClassDevice.c').read_bytes(),(hid/'HIDClassDevice.c').read_bytes())
        m=(CANDIDATE/'main.c').read_text()
        self.assertEqual(m.replace(line,''),(clock/'main.c').read_text())
        guards=m[m.index('#if !defined(F_CPU)'):m.index(line)]
        self.assertEqual(m.replace(guards,'').replace('clock_div_2','clock_div_1'),(hid/'main.c').read_text())
    def test_clean_workspace(self):
        manifest=json.loads((CANDIDATE/'baseline-sha256.json').read_text())
        overlays={'Makefile':'Makefile','src/main.c':'main.c','LUFA/LUFA/Drivers/USB/Class/Device/HIDClassDevice.c':'HIDClassDevice.c'}
        with tempfile.TemporaryDirectory() as d:
            p=prepare(Path(d)/'candidate')
            self.assertEqual(set(manifest),{f.relative_to(p).as_posix() for f in p.rglob('*') if f.is_file()})
            for n,h in manifest.items():
                self.assertEqual(hashlib.sha256((ROOT/'firmware'/n).read_bytes()).hexdigest(),h,n)
                expected=hashlib.sha256((CANDIDATE/overlays[n]).read_bytes()).hexdigest() if n in overlays else h
                self.assertEqual(hashlib.sha256((p/n).read_bytes()).hexdigest(),expected,n)
            for n in ('obj','snestousb.elf','snestousb.hex','snestousb.map','snestousb.lss','snestousb.bin'):
                self.assertFalse((p/n).exists(),n)
            with self.assertRaises(ValueError): prepare(p)
            with self.assertRaises(ValueError): prepare(ROOT/'firmware'/'not-created')
    def test_clock_and_report_guards(self):
        m=(CANDIDATE/'main.c').read_text()
        self.assertIn('F_CPU != 8000000UL',m)
        self.assertIn('F_USB != 16000000UL',m)
        self.assertIn('sizeof(GamepadReport) == 2',m)
        self.assertLess(m.index('clock_prescale_set(clock_div_2)'),m.index('snes_init();'))
        self.assertLess(m.index('snes_init();'),m.index('USB_Init('))
        self.assertNotIn('suspend_idle',m)
        self.assertNotIn('sleep_cpu',m)
    def test_dry_run(self):
        with tempfile.TemporaryDirectory() as d:
            p=prepare(Path(d)/'candidate')
            r=subprocess.run(['make','-n','all'],cwd=p,check=True,capture_output=True,text=True)
            cc=[l for l in r.stdout.splitlines() if l.startswith('avr-gcc -c ')]
            self.assertEqual(len(cc),14)
            for l in cc:
                for flag in ('-DF_CPU=8000000UL','-DF_USB=16000000UL','-mmcu=atmega16u2','-Werror'):
                    self.assertIn(flag,l.split())
            self.assertTrue(any('HIDClassDevice.c' in l for l in cc))
            self.assertIn('-Wl,--fatal-warnings',r.stdout)

if __name__=='__main__': unittest.main()
