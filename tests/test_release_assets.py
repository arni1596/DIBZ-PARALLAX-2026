import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from release.verify_assets import verify_assets


class ReleaseAssetsTest(unittest.TestCase):
    def test_valid_then_modified(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            data = b"original"
            (root / "plane.bin").write_bytes(data)
            record = {"path": "plane.bin", "bytes": len(data),
                      "sha256": hashlib.sha256(data).hexdigest(),
                      "distribution_decision": "CLEARED"}
            manifest = {"files": [record], "notCleared": []}
            with patch("release.verify_assets.EXPECTED_ASSETS", 1):
                self.assertEqual(verify_assets(root, manifest), (1, len(data)))
                (root / "plane.bin").write_bytes(b"modified")
                with self.assertRaisesRegex(ValueError, "integrity mismatch"):
                    verify_assets(root, manifest)

    def test_duplicate_entries_cannot_satisfy_expected_count(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "plane.bin").write_bytes(b"")
            record = {"path": "plane.bin", "bytes": 0,
                      "sha256": hashlib.sha256(b"").hexdigest(),
                      "distribution_decision": "CLEARED"}
            with patch("release.verify_assets.EXPECTED_ASSETS", 2):
                with self.assertRaisesRegex(ValueError, "Duplicate"):
                    verify_assets(root, {"files": [record, record], "notCleared": []})
