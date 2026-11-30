import tempfile
import unittest
from pathlib import Path
from model import PARAMS, ROOT, build, implied_margin, quarter, read_csv, valuation, volume_signals
from score import score


class ResearchChecks(unittest.TestCase):
    def setUp(self):
        self.signals = volume_signals()
        self.base = quarter("base", self.signals[-1]["forecast"])

    def test_vintages_and_holdout(self):
        periods = read_csv(ROOT/"data/periods.csv")
        for p in periods[:-1]:
            self.assertLess(p["cutoff"], p["earnings_date"])
        self.assertIsNone(self.signals[-1]["actual"])

    def test_release_consistency(self):
        for r in read_csv(ROOT/"research/forecast-of-record.csv"):
            for case in ("bear","base","bull"):
                self.assertAlmostEqual(quarter(case,self.signals[-1]["forecast"])[r["metric"]],float(r[case]))

    def test_bridges(self):
        self.assertAlmostEqual(self.base["materials_ebitda"],705+sum(self.base["contributions"].values()))
        v = valuation(self.base)
        self.assertAlmostEqual(v["years"][0]["ebitda"],2253+self.base["materials_ebitda"]+self.base["envelope_ebitda"]-56)
        self.assertAlmostEqual(valuation(self.base,materials_terminal_margin=implied_margin(self.base))["value"],PARAMS["market"]["share_price"])

    def test_sensitivity(self):
        self.assertLess(valuation(self.base,wacc=.09)["value"],valuation(self.base,wacc=.08)["value"])
        with self.assertRaises(ValueError):
            valuation(self.base,wacc=.025)

    def test_exports_and_score(self):
        with tempfile.TemporaryDirectory() as d:
            build(Path(d))
            self.assertEqual(len(read_csv(Path(d)/"sensitivity.csv")),25)
        frozen = read_csv(ROOT/"research/forecast-of-record.csv")
        for row in score({r["metric"]:float(r["base"]) for r in frozen}):
            self.assertEqual(row["error_pct"],0)
            self.assertTrue(row["within_scenarios"])


    def test_market_conditions_reprice_the_close(self):
        from model import capital_cost, market_wacc
        close = PARAMS["market"]["share_price"]
        self.assertAlmostEqual(capital_cost(), .085, places=4)
        self.assertAlmostEqual(valuation(self.base, wacc=market_wacc(self.base))["value"], close)
        for w in (.075,.08,.085,.09,.095):
            margin = implied_margin(self.base,wacc=w)
            self.assertAlmostEqual(valuation(self.base,wacc=w,materials_terminal_margin=margin)["value"],close)

    def test_district_sample(self):
        from model import signal_checks
        checks = signal_checks(self.signals)
        self.assertEqual(len({r["excluded"] for r in checks}),10)
        self.assertAlmostEqual(checks[0]["q4_tons_m"],self.signals[-1]["forecast"])
        self.assertLess(min(r["q4_tons_m"] for r in checks[1:]), checks[0]["q4_tons_m"])
        self.assertGreater(max(r["q4_tons_m"] for r in checks[1:]), checks[0]["q4_tons_m"])
