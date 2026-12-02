import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import policylane

class PolicyLaneTests(unittest.TestCase):
    def test_matching_lane_sends(self):
        self.assertTrue(policylane.send("local-only", "local-only"))
        self.assertTrue(policylane.send("cloud-ok", "cloud-ok"))

    def test_mismatch_rejected(self):
        with self.assertRaises(PermissionError):
            policylane.send("local-only", "cloud-ok")

    def test_cloud_payload_cannot_use_local_lane(self):
        with self.assertRaises(PermissionError):
            policylane.send("cloud-ok", "local-only")

    def test_unknown_tag_rejected(self):
        with self.assertRaises(ValueError):
            policylane.send("public", "cloud-ok")

if __name__ == "__main__":
    unittest.main()
