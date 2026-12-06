import unittest,json,hashlib
from pathlib import Path
class VerifiedEnclosure(unittest.TestCase):
    def test_reference_and_checks(self):
        root=Path(__file__).resolve().parents[1];g=root/'enclosure/generated-v0.109';a=json.loads((root/'validation/v0.109/mechanical-audit.json').read_text());self.assertEqual(a['source_STEP_solids'],109);self.assertEqual(a['reimported_solid_counts']['SNEStoUSB_Enclosure_reference.step'],111);self.assertAlmostEqual(a['SNES_face_setback_mm'],0,places=6);self.assertFalse(any(a['checks_mm3'].values()));self.assertTrue(all(v<1e-6 for v in a['SNES_bore_probe_mm3'].values()));
        for name,digest in a['generated_sha256'].items(): self.assertEqual(hashlib.sha256((g/name).read_bytes()).hexdigest(),digest)
        for name in ('Base.step','Base.stl','Lid.step','Lid.stl'):self.assertEqual((g/name).read_bytes(),(root/'enclosure/generated-v0.108'/name).read_bytes())
    def test_evidence(self):
        root=Path(__file__).resolve().parents[1];e=root/'validation/v0.108/windows-20261205-213327';m=json.loads((root/'validation/v0.109/windows-evidence-verification.json').read_text());self.assertEqual(m['audit_exact_json_matches'],3);self.assertEqual(len(m['evidence_sha256']),11)
        for name,digest in m['evidence_sha256'].items():self.assertEqual(hashlib.sha256((e/name).read_bytes()).hexdigest(),digest)
