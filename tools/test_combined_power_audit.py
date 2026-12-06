import unittest
from pathlib import Path
from combined_power_audit import audit
from connector_library_audit import load,kids,ref,padmap,pos
from ground_fill_audit import get
from usb_routing_audit import audit as usb
class CombinedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root=Path(__file__).resolve().parents[1];cls.c=cls.root/'design-candidates/combined-v0.96';cls.b=cls.c/'SNEStoUSB.kicad_pcb';cls.a=audit(cls.b)
    def test_filter_membership(self):self.assertEqual(self.a['expected_pad_nets']['U1.32'],'AVCC_FILTERED');self.assertEqual(self.a['expected_pad_nets']['FB1.1'],'5V');self.assertEqual(self.a['expected_pad_nets']['FB1.2'],'AVCC_FILTERED')
    def test_decoupling(self):self.assertAlmostEqual(self.a['decoupling_supply_paths']['U1.32->C4.1']['planar_mm'],1.5464172302454526);self.assertAlmostEqual(self.a['decoupling_supply_paths']['U1.31->C2.1']['planar_mm'],4.2847123500637405)
    def test_connector(self):
        b=load(self.b); old=load(self.root/'design-candidates/connector-v0.95/SNEStoUSB.kicad_pcb');j,k=[next(x for x in kids(t,'footprint') if ref(x)=='J2') for t in (b,old)];self.assertEqual(padmap(j),padmap(k));self.assertEqual(get(j,'at'),get(k,'at'));self.assertEqual(kids(j,'fp_line'),kids(k,'fp_line'));self.assertEqual(kids(j,'fp_rect'),kids(k,'fp_rect'))
    def test_usb(self):self.assertEqual(usb(self.b),usb(self.root/'hardware/SNEStoUSB.kicad_pcb'))
    def test_linkage(self):
        b=load(self.b);s=load(self.c/'SNEStoUSB.kicad_sch');ss={ref(f):f for f in kids(s,'symbol')};count=0
        for f in kids(b,'footprint'):
            rr=ref(f)
            if rr not in ss:self.assertIn('board_only',get(f,'attr',[]));continue
            count+=1;p={v[1]:v[2] for v in kids(ss[rr],'property')};self.assertEqual(p['Footprint'],f[1]);self.assertEqual(get(f,'path'),['/'+get(s,'uuid')[0]+'/'+get(ss[rr],'uuid')[0]])
        self.assertEqual(count,22)
    def test_no_duplicate_power(self):self.assertEqual(self.a['duplicate_power_segment_records'],0)
