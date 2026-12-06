"""Verify the active J2 model association without requiring KiCad or CAD libraries."""
import unittest
from pathlib import Path
from usb_routing_audit import parse, get
MODEL_RECORD = b'  (model "${KIPRJMOD}/3dmodels/SNES_CONN.step"\n    (offset (xyz 0 0 0))\n    (scale (xyz 1 1 1))\n    (rotate (xyz 0 0 0))\n  )\n'
NEW_MODEL_RECORDS = [b' (model "${KIPRJMOD}/3dmodels/R_0603.step" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))\n', b' (model "${KIPRJMOD}/3dmodels/C_0603.step" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))\n', b' (model "${KIPRJMOD}/3dmodels/Crystal_Abracon_ABM3B_5032.step" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))\n', b' (model "${KIPRJMOD}/3dmodels/ISP_2x3_2.54mm.step" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))\n']
COURTYARD_OLD = b'(fp_rect (start -8.5 -1.65) (end 35.5 5) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'
COURTYARD_NEW = b'(fp_rect (start -8.5 -1.65) (end 37.25 14.5) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))\n  (fp_rect (start -7.25 1.6) (end 36.75 14) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab"))'
COURTYARD_V107 = b'(fp_line (start -8.5 -1.65) (end 35.5 -1.65) (stroke (width 0.05) (type solid)) (layer "F.CrtYd"))\n  (fp_line (start 35.5 -1.65) (end 35.5 12.25) (stroke (width 0.05) (type solid)) (layer "F.CrtYd"))\n  (fp_line (start 35.5 12.25) (end 37.25 12.25) (stroke (width 0.05) (type solid)) (layer "F.CrtYd"))\n  (fp_line (start 37.25 12.25) (end 37.25 14.5) (stroke (width 0.05) (type solid)) (layer "F.CrtYd"))\n  (fp_line (start 37.25 14.5) (end -8.5 14.5) (stroke (width 0.05) (type solid)) (layer "F.CrtYd"))\n  (fp_line (start -8.5 14.5) (end -8.5 -1.65) (stroke (width 0.05) (type solid)) (layer "F.CrtYd"))'
COURTYARD_V106 = b'(fp_rect (start -8.5 -1.65) (end 37.25 14.5) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'
V108_ROUTE_CHANGES = {b'(at 116.75 139)': b'(at 116.75 143.5)', b'(end 116.75000 139.00000)': b'(end 116.75000 143.50000)', b'(end 128.75 139.0)': b'(end 128.75 143.5)', b'(end 120.75 139.0)': b'(end 120.75 143.5)', b'(end 130.365 136.885)': b'(end 130.365 141.385)', b'(start 130.365 136.885)': b'(start 130.365 141.385)', b'(end 130.365 141.115)': b'(end 130.365 145.615)', b'(start 130.365 141.115)': b'(start 130.365 145.615)', b'(end 127.135 141.115)': b'(end 127.135 145.615)', b'(start 127.135 141.115)': b'(start 127.135 145.615)', b'(end 124.75 139.0)': b'(end 124.75 143.5)'}
def strip_v102(data):
    for a,b in V108_ROUTE_CHANGES.items(): data=data.replace(b,a)
    data=data.replace(COURTYARD_V107,COURTYARD_V106).replace(b"(at 156 145)",b"(at 156 151)")
    for rec in NEW_MODEL_RECORDS: data=data.replace(rec,b'')
    return data.replace(COURTYARD_NEW,COURTYARD_OLD)

class ConnectorSTEP(unittest.TestCase):
    def setUp(self):
        self.root=Path(__file__).resolve().parents[1]
        self.hw=self.root/'hardware'
    def test_model_paths_and_geometry(self):
        board=(self.hw/'SNEStoUSB.kicad_pcb').read_bytes()
        old=(self.root/'design-candidates/combined-v0.97/SNEStoUSB.kicad_pcb').read_bytes()
        self.assertEqual(board.count(MODEL_RECORD),1)
        self.assertEqual(strip_v102(board.replace(MODEL_RECORD,b'',1)),old)
        j2=next(f for f in parse(board.decode()) if isinstance(f,list) and f[0]=='footprint' and f[1]=='Akerasoft_SNES:SNES_CONN')
        self.assertEqual(get(j2,'at'),['116.75','143.5'])
        self.assertEqual(get(j2,'layer'),['F.Cu'])
        self.assertEqual(get(j2,'model')[0],'${KIPRJMOD}/3dmodels/SNES_CONN.step')
        fp=(self.hw/'Akerasoft_SNES.pretty/SNES_CONN.kicad_mod').read_bytes()
        self.assertEqual(fp.count(MODEL_RECORD),1)
        self.assertEqual(strip_v102(fp.replace(MODEL_RECORD,b'',1)),(self.root/'design-candidates/combined-v0.97/Akerasoft_SNES.pretty/SNES_CONN.kicad_mod').read_bytes())
        self.assertTrue((self.hw/'3dmodels/SNES_CONN.step').read_text().startswith('ISO-10303-21;'))
