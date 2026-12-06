"""Source composition, staged identity and dry-run checks for v0.123."""
import hashlib, json, subprocess, tempfile, unittest
from pathlib import Path
from prepare_integrated_candidate_v123 import ROOT, CANDIDATE, prepare

class IntegrationTests(unittest.TestCase):
    def test_parents(self):
        i=ROOT/'design-candidates/integrated-v0.121'; s=ROOT/'design-candidates/suspend-v0.112'
        for n in ('Makefile','HIDClassDevice.c','baseline-sha256.json'):
            self.assertEqual((CANDIDATE/n).read_bytes(),(i/n).read_bytes())
        for n in ('suspend_idle.h','test_suspend_idle.c'):
            self.assertEqual((CANDIDATE/n).read_bytes(),(s/n).read_bytes())
        a=json.loads((i/'baseline-sha256.json').read_text()); b=json.loads((s/'baseline-sha256.json').read_text())
        self.assertTrue(all(a[k]==v for k,v in b.items()))
    def test_main_composition(self):
        m=(CANDIDATE/'main.c').read_text()
        # Undo only suspend additions, or undo only clock/HID additions.
        a=m.replace('#include <avr/sleep.h>\n','').replace('#include "suspend_idle.h"\n','').replace(' suspend_select_idle_mode();\n for (;;) {\n  if (suspend_idle_if_safe()) { continue; }\n  HID_Device_USBTask(&HID); USB_USBTask();\n }',' for (;;) { HID_Device_USBTask(&HID); USB_USBTask(); }')
        self.assertEqual(a,(ROOT/'design-candidates/integrated-v0.121/main.c').read_text())
        b=m[:m.index('#if !defined(F_CPU)')]+m[m.index('static uint8_t previous'):]
        self.assertEqual(b.replace('clock_div_2','clock_div_1'),(ROOT/'design-candidates/suspend-v0.112/main.c').read_text())
    def test_stage(self):
        manifest=json.loads((CANDIDATE/'baseline-sha256.json').read_text()); overlays={'Makefile':'Makefile','src/main.c':'main.c','LUFA/LUFA/Drivers/USB/Class/Device/HIDClassDevice.c':'HIDClassDevice.c','src/suspend_idle.h':'suspend_idle.h'}
        with tempfile.TemporaryDirectory() as d:
            p=prepare(Path(d)/'candidate')
            self.assertEqual(set(manifest)|set(overlays),{f.relative_to(p).as_posix() for f in p.rglob('*') if f.is_file()})
            for n in set(manifest)|set(overlays):
                expected=(CANDIDATE/overlays[n]).read_bytes() if n in overlays else (ROOT/'firmware'/n).read_bytes()
                self.assertEqual((p/n).read_bytes(),expected,n)
                if n in manifest: self.assertEqual(hashlib.sha256((ROOT/'firmware'/n).read_bytes()).hexdigest(),manifest[n],n)
            for n in ('obj','snestousb.elf','snestousb.hex','snestousb.map','snestousb.lss','snestousb.bin'): self.assertFalse((p/n).exists())
            with self.assertRaises(ValueError): prepare(p)
            with self.assertRaises(ValueError): prepare(ROOT/'firmware'/'not-created')
    def test_dry_run(self):
        with tempfile.TemporaryDirectory() as d:
            p=prepare(Path(d)/'candidate')
            r=subprocess.run(['make','-n','all'],cwd=p,check=True,capture_output=True,text=True)
            cc=[l for l in r.stdout.splitlines() if l.startswith('avr-gcc -c ')]
            self.assertEqual(len(cc),14)
            for l in cc:
                for flag in ('-DF_CPU=8000000UL','-DF_USB=16000000UL','-mmcu=atmega16u2','-Werror'): self.assertIn(flag,l.split())
            self.assertIn('-Wl,--fatal-warnings',r.stdout)
    def test_suspend_host(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'test'; subprocess.run(['gcc','-std=c11','-Wall','-Wextra','-Wconversion','-Wsign-conversion','-Werror',str(CANDIDATE/'test_suspend_idle.c'),'-o',str(p)],check=True)
            subprocess.run([str(p)],check=True)
    def test_gamepad_host(self):
        with tempfile.TemporaryDirectory() as d:
            p=prepare(Path(d)/'candidate'); exe=Path(d)/'test'
            subprocess.run(['gcc','-std=c11','-Wall','-Wextra','-Werror','-I'+str(p/'src'),str(p/'tests/test_gamepad.c'),str(p/'src/gamepad.c'),'-o',str(exe)],check=True)
            subprocess.run([str(exe)],check=True)
if __name__=='__main__': unittest.main()
