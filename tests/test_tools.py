"""Black-box CLI tests. No network, device or third-party code required."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1] / "skills"


class Tools(unittest.TestCase):
    def cli(self, name, *args, error=None):
        folder = ROOT / ("chip-" + name)
        script, = (folder / "scripts").glob("*.py")
        p = subprocess.run([sys.executable, str(script), *args], cwd=folder,
                           capture_output=True, text=True, timeout=10)
        if error:
            self.assertEqual(p.returncode, 2, p.stderr)
            self.assertIn(error, p.stderr)
        else:
            self.assertEqual(p.returncode, 0, p.stderr)
            return json.loads(p.stdout)

    def fixture(self, header, rows):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = Path(tmp.name) / "input.csv"
        path.write_text(header + "\n" + rows, encoding="utf-8")
        return path

    def test_passive_window(self):
        def window(cap, tol, voltage="3.3", error=None):
            return self.cli("interface", "--vmax", voltage, "--vol", "0.4", "--iol-ma", "3",
                            "--cap-pf", cap, "--rise-ns", "300", "--tol-pct", tol, error=error)
        a = window("200", "1")
        self.assertTrue(a["feasible"])
        self.assertTrue(976 < a["min_nominal_ohm"] < 977)
        self.assertTrue(1752 < a["max_nominal_ohm"] < 1754)
        self.assertFalse(window("400", "5", "3.6")["feasible"])
        window("0", "1", error="voltage")
        window("200", "100", error="voltage")
        window("nan", "1", error="finite")

    def test_compute_and_transfer(self):
        def roof(size, error=None):
            return self.cli("roofline", "--tops", "120", "--gbps", "600", "--gops", "60",
                            "--gb", size, error=error)
        a = roof("0.5")
        self.assertEqual(a["model_limit"], "bandwidth")
        self.assertAlmostEqual(a["ceiling_tops"], 72)
        self.assertAlmostEqual(a["lower_bound_ms"], 5/6)
        self.assertEqual(roof("0.3")["model_limit"], "balanced")
        self.assertEqual(roof("0.1")["model_limit"], "compute")
        roof("0", "positive")
        roof("inf", "positive")

    def test_fields(self):
        a = self.cli("registers", "assets/fields.csv", "--width", "32")
        self.assertEqual(a["0x0"], dict(defined_mask="0x71", reset_defined="0x30"))
        for rows, error in [("0,A,4,8,3\n0,B,8,11,2", "mask 0x100"),
                            ("2,A,1,2,0", "alignment"), ("0,A,0,1,4", "reset out"),
                            ("0,B,0,32,0", "bit range"), ("0,A,0,1,2\n0,A,2,3,2", "duplicate")]:
            with self.subTest(rows=rows):
                f = self.fixture("offset,field,lsb,msb,reset", rows)
                self.cli("registers", f, "--width", "32", error=error)

    def test_retests(self):
        w, z, final = self.cli("yield", "assets/tests.csv")
        self.assertEqual((w["tested"], w["attempts"], w["first_rate"], w["last_rate"],
                          w["recovered"]), (4, 5, 0.5, 0.75, 1))
        self.assertEqual((z["regressed"], z["retested"], final["stage"]), (1, 1, "FT"))
        header = "stage,lot,wafer,unit,attempt,result"
        row = "CP,L,W,U,1,FAIL\n"
        unordered = self.fixture(header, "CP,L,W,U,2,PASS\n" + row)
        self.assertEqual(self.cli("yield", unordered)[0]["recovered"], 1)
        for rows, error in [(row + row, "duplicate"), ("CP,L,W,U,2,PASS", "missing attempt"),
                            ("CP,L,W,U,1,ABORT", "invalid"), ("CP,L,W,,1,PASS", "missing"),
                            ("", "No records")]:
            with self.subTest(rows=rows):
                self.cli("yield", self.fixture(header, rows), error=error)


if __name__ == "__main__":
    unittest.main()
