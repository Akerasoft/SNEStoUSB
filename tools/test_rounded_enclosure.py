import unittest, json, hashlib, ast
from pathlib import Path
class RoundedEnclosure(unittest.TestCase):
    def test_geometry_evidence(self):
        root=Path(__file__).resolve().parents[1];g=root/'enclosure/generated-v0.110';v=root/'validation/v0.110';a=json.loads((v/'rounded-opening-audit.json').read_text());self.assertEqual(a['opening']['width_mm'],45);self.assertEqual(a['opening']['round_end_radius_mm'],7.5);self.assertEqual(a['opening']['clearance_mm'],0.5);self.assertEqual(a['base_removed_mm3'],0);self.assertTrue(all(n<1e-6 for n in a['interference_checks'].values()));self.assertGreater(a['oversize_D_gauge_collision_mm3'],0);self.assertEqual(a['step_solid_counts']['SNEStoUSB_Enclosure_reference.step'],111);self.assertTrue(all(m['watertight'] for m in a['meshes'].values()))
        for n,h in a['generated_sha256'].items():self.assertEqual(hashlib.sha256((g/n).read_bytes()).hexdigest(),h)
        self.assertEqual(hashlib.sha256((v/'source-enclosure.FCStd').read_bytes()).hexdigest(),a['source_FreeCAD_sha256']);self.assertEqual(hashlib.sha256((v/'source-screenshot.bmp').read_bytes()).hexdigest(),a['source_screenshot_sha256'])
    def test_macros(self):
        root=Path(__file__).resolve().parents[1]/'enclosure';s=(root/'SNEStoUSB_Enclosure.FCMacro').read_text();ast.parse(s);self.assertIn('base=base.cut(snes_profile',s);self.assertIn('snes_clearance = 0.5',s);ast.parse((root/'Patch_Rounded_Opening_v0.110.FCMacro').read_text())
