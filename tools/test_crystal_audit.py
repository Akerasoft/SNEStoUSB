import unittest
from crystal_audit import shortest, node

class CrystalTests(unittest.TestCase):
    def test_shortest(self):
        g={'a':[('b',3),('c',1)],'c':[('b',1)]}
        self.assertEqual(shortest(g,'a','b'),2)
    def test_disconnected(self):
        with self.assertRaises(ValueError):shortest({'a':[]},'a','b')
    def test_layer_distinction(self):
        self.assertNotEqual(node((1,2),'F.Cu'),node((1,2),'B.Cu'))
    def test_rounding(self):
        self.assertEqual(node((1.00000001,2),'F.Cu'),node((1,2),'F.Cu'))
if __name__=='__main__':unittest.main()
