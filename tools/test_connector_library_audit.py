import unittest
from pathlib import Path
from connector_library_audit import audit, load, padmap, pos
ROOT=Path(__file__).resolve().parents[1]
class ConnectorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.a=audit(ROOT)
    def test_reversed_pads(self): self.assertEqual([r['original_fiverr_pad'] for r in self.a['pad_mapping']],list(range(7,0,-1)))
    def test_rotated_centers(self):
        for p in self.a['pad_mapping']: self.assertEqual(p['active_absolute_mm'],p['rotated_absolute_mm'])
    def test_supply_and_signal_nets(self): self.assertEqual([r['active_net'] for r in self.a['pad_mapping']],['5V','SNES_CLK','SNES_LATCH','SNES_DATA','NC','NC','GND'])
    def test_middle_offset(self): self.assertAlmostEqual(self.a['pad_mapping'][3]['unrotated_center_error_mm'],2.5)
    def test_drill_ring(self): self.assertAlmostEqual((self.a['pad_diameter_mm']-self.a['drill_mm'])/2,.5)
