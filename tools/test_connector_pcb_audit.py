import unittest
from pathlib import Path
from connector_pcb_audit import audit
class ConnectorPCBTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.a=audit(Path(__file__).resolve().parents[1])
    def test_pins(self):self.assertEqual([x['net'] for x in self.a['pad_mapping']],['5V','SNES_CLK','SNES_LATCH','SNES_DATA','NC','NC','GND'])
    def test_track_count(self):self.assertEqual(self.a['unchanged_tracks'],154)
    def test_via_count(self):self.assertEqual(self.a['unchanged_vias'],30)
    def test_usb(self):self.assertTrue(self.a['usb_routing_identical'])
