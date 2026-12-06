import unittest
from pathlib import Path
from connector_mirror_audit import mirror_audit
class MirrorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.a=mirror_audit(Path(__file__).resolve().parents[1])
    def test_orientation(self):self.assertEqual((self.a['layer'],self.a['rotation_deg']),('F.Cu',0))
    def test_pin_centers(self):self.assertEqual([p['mirrored_local_mm'][0] for p in self.a['pad_mapping']],[0,4,8,12,18.5,22.5,26.5])
    def test_net_order(self):self.assertEqual([p['active_net'] for p in self.a['pad_mapping']],['5V','SNES_CLK','SNES_LATCH','SNES_DATA','NC','NC','GND'])
