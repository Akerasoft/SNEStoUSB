import unittest
from pathlib import Path
from connector_library_audit import load,kids,ref
from ground_fill_audit import get
from net_aliases import canonical_net,net_names
from usb_routing_audit import audit as usb
from combined_power_audit import audit as power
class NetSyncTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        p=Path(__file__).resolve().parents[1]/'design-candidates';cls.a=p/'combined-v0.96/SNEStoUSB.kicad_pcb';cls.b=p/'combined-v0.97/SNEStoUSB.kicad_pcb';cls.old=load(cls.a);cls.new=load(cls.b)
    def test_aliases(self):
        self.assertEqual(canonical_net('/GND'),'GND');self.assertEqual(canonical_net('/sub/GND'),'/sub/GND');self.assertEqual(canonical_net('/other'),'/other')
        with self.assertRaises(ValueError):net_names(['kicad_pcb',['net','1','GND'],['net','2','/GND']])
    def test_geometry(self):
        def strip(x):return [strip(v) for v in x if not(isinstance(v,list) and v[0] in ('net','net_name'))] if isinstance(x,list) else x
        self.assertEqual(strip(self.old),strip(self.new))
    def test_net_ids(self):
        a=net_names(self.old);b=net_names(self.new);self.assertEqual({i:b[i] for i in a},a);self.assertEqual(len(b),38)
        nc={i for i,n in b.items() if n.startswith('unconnected-(')};self.assertEqual(len(nc),18)
        pads=[get(p,'net',[]) for f in kids(self.new,'footprint') for p in kids(f,'pad') if p[2]!='np_thru_hole'];self.assertEqual(sum(p[0] in nc for p in pads),18)
        self.assertFalse(any(get(x,'net',[])[0] in nc for k in ('segment','via','zone') for x in kids(self.new,k)))
    def test_usb(self):self.assertEqual(usb(self.a),usb(self.b))
    def test_power(self):
        a,b=power(self.a),power(self.b);a.pop('board_sha256');b.pop('board_sha256');self.assertEqual(a,b)
    def test_rules(self):self.assertEqual(self.a.with_suffix('.kicad_dru').read_text().replace("A.NetName == 'GND'","A.NetName == '/GND'"),self.b.with_suffix('.kicad_dru').read_text())
