import unittest
import json
from pathlib import Path
from power_path_audit import add, path, resistance, audit

class PowerPathTests(unittest.TestCase):
    def test_resistance(self):
        self.assertAlmostEqual(resistance(10,.25),.01970285714285714)
    def test_invalid_width(self):
        with self.assertRaises(ValueError):resistance(10,0)
    def test_minimum_resistance_not_length(self):
        g={};add(g,'a','b',1,2);add(g,'a','c',3,.1);add(g,'c','b',3,.1)
        self.assertEqual(path(g,['a'],['b'])['planar_mm'],6)
        self.assertAlmostEqual(path(g,['a'],['b'])['drop_mV_at_100mA'],20)
    def test_disconnection(self):
        with self.assertRaises(ValueError):path({},['a'],['b'])
    def test_project_and_filled_match(self):
        root=Path(__file__).resolve().parents[1]
        a=json.loads((root/'validation/v0.87/power-path-audit.json').read_text())
        b=audit(root/'validation/v0.85/filled/SNEStoUSB.kicad_pcb',root/'firmware')
        self.assertNotEqual(a.pop('board_sha256'),b.pop('board_sha256'))
        self.assertEqual(a,b)
        self.assertEqual(a['descriptor_max_mA'],100)
        self.assertEqual(a['power_pad_nets']['U1.32'],'5V')
        self.assertAlmostEqual(a['decoupling_supply_paths']['U1.27->C1.1']['planar_mm'],3.8375)
    def test_v089_active_board(self):
        root=Path(__file__).resolve().parents[1]
        a=audit(root/'design-candidates/rollback-v0.89/SNEStoUSB.kicad_pcb',root/'firmware')
        self.assertEqual(a,json.loads((root/'validation/v0.89/power-path-audit.json').read_text()))
        self.assertEqual(a['duplicate_power_segment_records'],0)
        self.assertAlmostEqual(a['decoupling_supply_paths']['U1.32->C4.1']['planar_mm'],1.5464172302454526)
        self.assertEqual(a['power_pad_nets']['U1.32'],'5V')
if __name__=='__main__':unittest.main()
