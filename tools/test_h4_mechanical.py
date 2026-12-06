import unittest
from pathlib import Path
from usb_routing_audit import parse,get
class H4Mechanical(unittest.TestCase):
    def test_h4_shift(self):
        root=Path(__file__).resolve().parents[1]; b=parse((root/'hardware/SNEStoUSB.kicad_pcb').read_text()); f=next(f for f in b if isinstance(f,list) and f[0]=='footprint' and any(isinstance(x,list) and x[:3]==['property','Reference','H4'] for x in f));self.assertEqual(get(f,'at'),['156','145']);self.assertIn('(56,45)',(root/'enclosure/SNEStoUSB_Enclosure.FCMacro').read_text())
