import math
import unittest
from esd_return_audit import capsule_samples, transform

class GeometryTests(unittest.TestCase):
    def test_circle(self):
        pts=list(capsule_samples(.65,.65));self.assertEqual(len(pts),64)
        for p in pts:self.assertAlmostEqual(math.hypot(*p),.325)
    def test_vertical_capsule(self):
        for x,y in capsule_samples(.9,2.4):self.assertAlmostEqual(math.hypot(x,max(abs(y)-.75,0)),.45)
    def test_horizontal_capsule(self):
        for x,y in capsule_samples(2.4,.9):self.assertAlmostEqual(math.hypot(y,max(abs(x)-.75,0)),.45)
    def test_rotation(self):
        x,y=transform((1.35,0),(106.1,117.025),-90);self.assertAlmostEqual(x,106.1);self.assertAlmostEqual(y,118.375)
if __name__=='__main__':unittest.main()
