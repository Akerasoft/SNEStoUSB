import tempfile
import unittest
from pathlib import Path
from clock_fuse_audit import decode, hex_audit, SIGNATURE

class AuditTests(unittest.TestCase):
    def test_isp(self):
        r=decode(255,217,248,255,SIGNATURE,'isp'); self.assertEqual(r['status'],'PROFILE_MATCH_ONLY'); self.assertEqual(r['decoded']['boot_start_byte'],0x3000)
    def test_dfu(self):
        r=decode(255,217,240,255,SIGNATURE,'dfu'); self.assertEqual(r['status'],'PROFILE_MATCH_ONLY'); self.assertTrue(r['decoded']['hwb_enabled'])
    def test_unsafe_fuses(self):
        for l,h,e,k,s in [(0xF7,217,248,255,SIGNATURE),(255,0x99,248,255,SIGNATURE),(255,217,248,252,SIGNATURE),(255,217,248,255,b'bad')]:
            self.assertEqual(decode(l,h,e,k,s,'isp')['status'],'REVIEW_REQUIRED')
    def test_reserved_extended_bits(self):
        self.assertEqual(decode(255,217,8,63,SIGNATURE,'isp')['status'],'PROFILE_MATCH_ONLY')
    def test_hex(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'a.hex'; p.write_text(':0100000000FF\n:00000001FF\n'); self.assertTrue(hex_audit(p)['fits_reserved_boot_region'])
            p.write_text(':0100000000FF\n:0130000000CF\n:00000001FF\n'); self.assertFalse(hex_audit(p)['fits_reserved_boot_region'])
            p.write_text(':010000000000\n:00000001FF\n'); self.assertRaises(ValueError,hex_audit,p)
    def test_missing_eof(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'a.hex'; p.write_text(':0100000000FF\n'); self.assertRaises(ValueError,hex_audit,p)
