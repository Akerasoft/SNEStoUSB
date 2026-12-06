import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from prepare_suspend_candidate_v112 import ROOT, CANDIDATE, prepare

class SuspendCandidateV112Tests(unittest.TestCase):
    def test_baseline_hashes(self):
        for name, expected in json.loads((CANDIDATE / 'baseline-sha256.json').read_text()).items():
            self.assertEqual(hashlib.sha256((ROOT/'firmware'/name).read_bytes()).hexdigest(), expected)
    def test_candidate_materialization(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/'candidate'
            prepare(path)
            for name in ('main.c','suspend_idle.h'):
                self.assertEqual((path/'src'/name).read_bytes(), (CANDIDATE/name).read_bytes())
            self.assertFalse((path/'snestousb.hex').exists())
            with self.assertRaises(ValueError): prepare(path)
    def test_helper_sequence_preserved(self):
        old=(ROOT/'design-candidates/suspend-v0.111/suspend_idle.h').read_text()
        new=(CANDIDATE/'suspend_idle.h').read_text()
        marker='/* Main-loop context only;'
        self.assertEqual(old[old.index(marker):],new[new.index(marker):])
        self.assertIn('suspend_select_idle_mode();', (CANDIDATE/'main.c').read_text())
        self.assertNotIn('set_sleep_mode(SLEEP_MODE_IDLE);', (CANDIDATE/'main.c').read_text())
