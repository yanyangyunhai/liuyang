import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "configure_credentials.py"


class ConfigureCredentialsTest(unittest.TestCase):
    def test_cli_stdin_saves_key_without_echoing_it(self):
        secret = "publisher-secret-12345678"
        with tempfile.TemporaryDirectory() as tmp:
            env = os.environ.copy()
            env["LIT_DL_CONFIG_DIR"] = tmp
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "set", "elsevier", "--stdin"],
                cwd=ROOT,
                env=env,
                input=secret + "\n",
                text=True,
                capture_output=True,
            )
            credentials_path = Path(tmp) / "credentials.json"
            saved = json.loads(credentials_path.read_text(encoding="utf-8"))
            mode = stat.S_IMODE(credentials_path.stat().st_mode)
            credentials_file_created = credentials_path.is_file()

        self.assertEqual(result.returncode, 0)
        self.assertNotIn(secret, result.stdout)
        self.assertNotIn(secret, result.stderr)
        self.assertEqual(saved["elsevier"]["api_key"], secret)
        if os.name == "posix":
            self.assertEqual(mode, 0o600)
        else:
            # Windows does not expose its ACL through POSIX mode bits; chmod(0600)
            # can therefore read back as 0666. Keep the strict mode assertion on
            # POSIX and limit this portable test to successful, non-echoing storage.
            self.assertTrue(credentials_file_created)


if __name__ == "__main__":
    unittest.main()
