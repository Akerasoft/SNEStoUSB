import unittest
from pathlib import Path
from usb_routing_audit import parse,get
from test_connector_step_attachment import NEW_MODEL_RECORDS,COURTYARD_NEW,COURTYARD_V107
class ModelRefinement(unittest.TestCase):
    def setUp(self):
        self.h=Path(__file__).resolve().parents[1]/'hardware';self.b=(self.h/'SNEStoUSB.kicad_pcb').read_bytes();self.f=[f for f in parse(self.b.decode()) if isinstance(f,list) and f[0]=='footprint']
    def test_model_counts(self):
        self.assertEqual(sum(get(f,'model') is not None for f in self.f),22)
        self.assertEqual([self.b.count(x) for x in NEW_MODEL_RECORDS],[7,7,1,1])
    def test_local_models(self):
        for f in self.f:
            m=get(f,'model')
            if m and m[0].startswith('${KIPRJMOD}'):
                p=self.h/m[0].split('/',1)[1];self.assertTrue(p.read_text().startswith('ISO-10303-21;'))
    def test_j2_courtyard_and_pins(self):
        self.assertIn(COURTYARD_V107,self.b);self.assertIn(COURTYARD_V107,(self.h/'Akerasoft_SNES.pretty/SNES_CONN.kicad_mod').read_bytes())
        f=next(f for f in self.f if f[1]=='Akerasoft_SNES:SNES_CONN');p={i[1]:get(i,'at')[:2] for i in f if isinstance(i,list) and i[0]=='pad'}
        self.assertEqual([float(p[str(i)][0]) for i in range(1,8)],[0,4,8,12,18.5,22.5,26.5]);self.assertTrue(all(float(x[1])==0 for x in p.values()))
