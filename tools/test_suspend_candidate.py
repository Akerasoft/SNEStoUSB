import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from prepare_suspend_candidate import ROOT, CANDIDATE, prepare

class SuspendCandidateTests(unittest.TestCase):
    def test_baseline_hashes(self):
        for name, expected in json.loads((CANDIDATE / 'baseline-sha256.json').read_text()).items():
            self.assertEqual(hashlib.sha256((ROOT/'firmware'/name).read_bytes()).hexdigest(), expected)
    def test_candidate_materialization(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/'candidate'
            prepare(path)
            self.assertEqual((path/'src/main.c').read_bytes(), (CANDIDATE/'main.c').read_bytes())
            self.assertEqual((path/'src/suspend_idle.h').read_bytes(), (CANDIDATE/'suspend_idle.h').read_bytes())
            self.assertFalse((path/'snestousb.hex').exists())
            with self.assertRaises(ValueError): prepare(path)
    def test_user_enclosure_evidence(self):
        folder=ROOT/'validation/v0.111'
        audit=json.loads((folder/'enclosure-verification.json').read_text())
        self.assertEqual(audit['archive_integrity'],'PASS')
        self.assertTrue(audit['all_shapes_valid'])
        self.assertEqual(audit['solid_counts']['PCB_reference'],109)
        for name in ('Base','Lid'): self.assertLess(audit['comparison'][name]['symmetric_difference_mm3'],1e-6)
        for name, key in [('verified-enclosure.FCStd','FCStd_sha256'),('verified-enclosure-screenshot.bmp','screenshot_sha256')]:
            self.assertEqual(hashlib.sha256((folder/name).read_bytes()).hexdigest(),audit[key])
