import unittest
from pathlib import Path
from ground_fill_audit import parse,get,children,pt

class ViaCleanupTests(unittest.TestCase):
    def test_orphan_removed_and_other_geometry_preserved(self):
        root=Path(__file__).resolve().parents[1]
        active=parse((root/'hardware/SNEStoUSB.kicad_pcb').read_text(encoding='utf-8-sig'))
        vias=children(active,'via')
        self.assertFalse(any(pt(get(v,'at'))==(124.7,109.) for v in vias))
        for xy in [(115.2375,120.15),(120.8209,112.6163),(113.2,112.8),(115.,111.6)]:
            self.assertEqual(sum(pt(get(v,'at'))==xy and get(v,'net')==['4'] for v in vias),1)
