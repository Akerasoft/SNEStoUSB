import unittest
from pathlib import Path
from verify_suspend_disassembly import audit

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / 'validation/v0.113'

class DisassemblyAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        def read(name):
            data = (EVIDENCE / name).read_bytes()
            return data.decode('utf-16' if data.startswith((b'\xff\xfe', b'\xfe\xff')) else 'utf-8-sig')
        cls.log = read('suspend-candidate-v0.112-build.log')
        cls.lss = read('snestousb.lss')
        cls.linkmap = read('snestousb.map')

    def test_archived_build(self):
        result = audit(self.log, self.lss, self.linkmap)
        self.assertEqual(result['status'], 'PASS_STATIC_SCREEN')
        self.assertEqual(len(result['checks']), 20)
        self.assertEqual(result['memory_bytes'], {'flash':4354,'static_sram':50})

    def mutate_instruction(self, address, old, new, check):
        import re
        pattern = r'(?m)^(\s*'+address+r':\s+)'+old
        modified, count = re.subn(pattern, lambda m:m[1]+new, self.lss)
        self.assertEqual(count, 1)
        result = audit(self.log, modified, self.linkmap)
        self.assertEqual(result['status'], 'FAIL_REVIEW_REQUIRED')
        self.assertFalse(result['checks'][check])

    def test_sleep_removed(self):
        self.mutate_instruction('172','88 95','00 00','arm_sleep_adjacent_sei_sleep_and_disarm')

    def test_interrupt_enable_removed(self):
        self.mutate_instruction('170','78 94','00 00','arm_sleep_adjacent_sei_sleep_and_disarm')

    def test_guard_branch_changed(self):
        self.mutate_instruction('158','10 c0','11 c0','interrupt_mask_and_three_guards')

    def test_pll_restart_changed(self):
        self.mutate_instruction('b64','89 bd','00 00','wake_guards_pll_lock_clock_restore')

    def test_interrupt_return_changed(self):
        self.mutate_instruction('c14','18 95','08 95','interrupt_return')

    def test_compiler_warning(self):
        result = audit(self.log+'\nmain.c: warning: negative control\n', self.lss, self.linkmap)
        self.assertFalse(result['checks']['successful_build_no_diagnostics'])
        self.assertEqual(result['status'],'FAIL_REVIEW_REQUIRED')

    def test_map_size_mismatch(self):
        modified=self.linkmap.replace('0x00000000     0x10e0','0x00000000     0x10e2',1)
        self.assertNotEqual(modified,self.linkmap)
        self.assertFalse(audit(self.log,self.lss,modified)['checks']['map_sizes'])
