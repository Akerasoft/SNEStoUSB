import unittest
from pathlib import Path
from combined_power_audit import audit
class ActivePromotion(unittest.TestCase):
    def test_exact_assets(self):
        root=Path(__file__).resolve().parents[1]; a=root/'hardware'; b=root/'design-candidates/combined-v0.97'
        for n in ('SNEStoUSB.kicad_pcb','SNEStoUSB.kicad_sch','SNEStoUSB.kicad_pro','SNEStoUSB.kicad_dru','fp-lib-table','sym-lib-table','Akerasoft_SNES.kicad_sym','AVCC_Proposal.kicad_sym'):
            actual=(a/n).read_bytes()
            if n=='SNEStoUSB.kicad_pcb':
                from test_connector_step_attachment import MODEL_RECORD, strip_v102
                self.assertEqual(actual.count(MODEL_RECORD),1)
                actual=strip_v102(actual.replace(MODEL_RECORD,b'',1))
            self.assertEqual(actual,(b/n).read_bytes())
        self.assertEqual((a/'BOM_v0.98.csv').read_bytes(),(b/'BOM_v0.96.csv').read_bytes())
    def test_active_power(self):
        root=Path(__file__).resolve().parents[1]; a=audit(root/'hardware/SNEStoUSB.kicad_pcb'); self.assertEqual(a['expected_pad_nets']['U1.32'],'AVCC_FILTERED')
    def test_no_nintendo_registration(self):
        root=Path(__file__).resolve().parents[1]/'hardware'
        for n in ('SNEStoUSB.kicad_pcb','SNEStoUSB.kicad_sch','fp-lib-table','sym-lib-table'):
            self.assertNotIn('Nintendo:',(root/n).read_text()); self.assertNotIn('(name "Nintendo")',(root/n).read_text())
