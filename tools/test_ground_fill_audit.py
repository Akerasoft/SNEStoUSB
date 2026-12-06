# Copyright (c) Akerasoft 2026
import tempfile
import unittest
from pathlib import Path
from ground_fill_audit import audit, Polygon, area

FIXTURE = '''(kicad_pcb (net 4 "GND") (net 5 "USB_DP")
(zone (net 4) (net_name "GND") (layer "F.Cu") (filled_polygon (layer "F.Cu") (pts (xy 100 100) (xy 130 100) (xy 130 130) (xy 100 130))))
(zone (net 4) (net_name "GND") (layer "B.Cu") (filled_polygon (layer "B.Cu") (pts (xy 100 100) (xy 130 100) (xy 130 130) (xy 100 130))))
(segment (start 125 110) (end 135 110) (width .25) (layer "F.Cu") (net 5))
(via (at 115.2375 120.15) (size .6) (drill .3) (layers "F.Cu" "B.Cu") (net 4))
(via (at 120.8209 112.6163) (size .6) (drill .3) (layers "F.Cu" "B.Cu") (net 4)))'''

class TestAudit(unittest.TestCase):
    def run_fixture(self,s):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'board.kicad_pcb'; p.write_text(s,encoding='utf8'); return audit(p)
    def test_known_lengths(self):
        r=self.run_fixture(FIXTURE); x=r['usb_projection']['USB_DP']['F.Cu']
        self.assertAlmostEqual(x['track_mm'],10)
        self.assertAlmostEqual(x['projected_over_opposite_ground_mm'],5)
        self.assertAlmostEqual(x['projected_not_over_opposite_ground_mm'],5)
        self.assertEqual(r['zones'][0]['sum_polygon_area_mm2'],900)
        self.assertEqual(r['stitching_via_annulus_samples'][0]['samples_inside_saved_ground'],{'F.Cu':32,'B.Cu':32})
    def test_missing_fill(self):
        with self.assertRaisesRegex(ValueError,'no saved filled polygons'):
            self.run_fixture(FIXTURE.replace('(filled_polygon (layer "F.Cu") (pts (xy 100 100) (xy 130 100) (xy 130 130) (xy 100 130)))',''))
    def test_named_nets(self):
        r=self.run_fixture(FIXTURE.replace('(net 4 "GND") (net 5 "USB_DP")','').replace('(net 4)','(net "GND")').replace('(net 5)','(net "USB_DP")'))
        self.assertAlmostEqual(r['usb_projection']['USB_DP']['F.Cu']['track_mm'],10)
    def test_bridged_hole(self):
        pts=[(0,0),(10,0),(10,10),(0,10),(0,0),(3,3),(3,7),(7,7),(7,3),(3,3),(0,0)]
        self.assertEqual(area(pts),84)
        self.assertTrue(Polygon(pts).contains((1,5)))
        self.assertFalse(Polygon(pts).contains((5,5)))

if __name__=='__main__': unittest.main()
