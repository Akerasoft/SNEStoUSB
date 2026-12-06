import unittest,json
from pathlib import Path
from usb_routing_audit import parse,get,xy
from connector_library_audit import ref,kids
class FlushSNES(unittest.TestCase):
    def test_moved_connector_and_routes(self):
        root=Path(__file__).resolve().parents[1];b=parse((root/'hardware/SNEStoUSB.kicad_pcb').read_text());j=next(f for f in kids(b,'footprint') if ref(f)=='J2');self.assertEqual(get(j,'at'),['116.75','143.5']);self.assertEqual(len(kids(b,'segment')),161);self.assertEqual(len(kids(b,'via')),32)
        for p in kids(j,'pad'):
            if p[1] in ('1','2','3','4'):
                target=(116.75+float(get(p,'at')[0]),143.5);self.assertTrue(any(get(t,'net')[0]==get(p,'net')[0] and target in [xy(get(t,'start')),xy(get(t,'end'))] for t in kids(b,'segment')))
    def test_cad_report_and_shell(self):
        root=Path(__file__).resolve().parents[1];a=json.loads((root/'validation/v0.108/mechanical-audit.json').read_text());self.assertAlmostEqual(a['J2_face_setback_mm'],0,places=6);self.assertTrue(all(not x for x in a['checks'].values()));self.assertEqual(a['PCB_substrate_bores_relocated'],7)
        for name in ['Base.step','Base.stl','Lid.step','Lid.stl']:
            self.assertEqual((root/'enclosure/generated-v0.108'/name).read_bytes(),(root/'enclosure/generated-v0.107'/name).read_bytes())
