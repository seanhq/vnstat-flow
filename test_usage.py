"""Exercise the sampler without touching the host network or system state."""
import json
import pathlib
import runpy
import tempfile
import unittest
from unittest.mock import patch

class UsageTest(unittest.TestCase):
    def test_sampling(self):
        path = pathlib.Path
        config = path("config.example.json").read_text()
        with tempfile.TemporaryDirectory() as tmp:
            state = path(tmp) / "state.json"
            cfg = path(tmp) / "config.json"
            cfg.write_text(config)
            def redirect(p):
                return {"/etc/vnstat-flow.json":cfg, "/var/lib/vnstat-flow/state.json":state}.get(p,path(p))
            def sample(value):
                counters = [{"counter":{"name":n+"_"+d,"bytes":value}}
                            for n in ("peer1","peer2","local") for d in ("tx","rx")]
                with patch("pathlib.Path",side_effect=redirect), patch("subprocess.run") as run, patch("subprocess.check_output",return_value=json.dumps({"nftables":counters})):
                    run.return_value.returncode = 0
                    runpy.run_path("usage.py")
                return json.loads(state.read_text())["interfaces"]
            sample(10)
            rows = sample(25)
            self.assertEqual(len(rows),3)
            self.assertNotIn("192.0.2.",json.dumps(rows))
            self.assertEqual(rows[0]["traffic"]["total"]["rx"],25)
            self.assertEqual(sample(3)[2]["traffic"]["total"]["tx"],28)
            cfg.write_text(config.replace("192.0.2.10","invalid"))
            with self.assertRaises(ValueError):
                sample(1)
