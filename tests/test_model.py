"""python3 -m unittest discover tests"""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from common import Prices, load_model
from build import losses
from tail import alpha_mle, poisson_ci


def inc(**k):
    r = {"id": "x-2025", "name": "x", "category": "cyber", "cause": "malicious", "unit": "event", "record_type": "loss", "start_date": "2025", "confidence": "low",
         "life_years_per_death": ""}
    for f in ("deaths", "serious_injuries"):
        for q in ("low", "central", "high"): r[f"{f}_{q}"] = ""
    return {**r, **k}


def comp(name, v, year="2025", cur="USD"):
    return {"incident_id": "x-2025", "component": name, "low": v, "central": v, "high": v, "currency": cur, "price_year": year}


class Model(unittest.TestCase):
    def test_price_conversion(self):
        p = Prices(2025)
        self.assertEqual(p.to_target(5.0, "USD", 2025), 5.0)
        self.assertAlmostEqual(p.to_target(10e9, "USD", 2017) / 1e9, 13.13, delta=.05)
        self.assertAlmostEqual(p.usd_nominal(150.0, "JPY", 2023), 1.07, delta=.02)
        with self.assertRaises(KeyError): p.to_target(1.0, "DEM", 2005)

    def test_lives_are_separate(self):
        r = losses([inc(deaths_central="10")], [comp("property_damage", 1e6)])[0]
        self.assertAlmostEqual(r["economic_central"], 1e6)
        self.assertAlmostEqual(r["total_central"], 1e6 + 10 * 33.6 * 150000)

    def test_own_value_replaces_compensation(self):
        r = losses([inc(deaths_central="1")], [comp("property_damage", 1e6), comp("death_injury_compensation", 9e6)])[0]
        self.assertAlmostEqual(r["economic_central"], 10e6)
        self.assertAlmostEqual(r["total_central"], 1e6 + 33.6 * 150000)

    def test_induced_response_is_not_a_loss(self):
        r = losses([inc()], [comp("property_damage", 1e6), comp("induced_response", 5e9)])[0]
        self.assertAlmostEqual(r["economic_central"], 1e6)
        self.assertAlmostEqual(r["induced_response_central"], 5e9)

    def test_no_figure_is_blank_not_zero(self):
        self.assertIsNone(losses([inc()], [])[0]["economic_central"])

    def test_transfers_are_flagged(self):
        r = losses([inc()], [{**comp("victim_financial_loss", 7e6), "nature": "transfer"}, {**comp("response_cleanup", 1e6), "nature": "resource"}])[0]
        self.assertAlmostEqual(r["economic_central"], 8e6)
        self.assertAlmostEqual(r["resource_loss_central"], 1e6)

    def test_central_life_value(self):
        m = load_model()
        self.assertAlmostEqual(m["life"]["healthy_life_years_per_death"] * m["life"]["value_per_life_year"]["central"], 5.04e6, delta=1e4)

    def test_tail(self):
        xs = [(i / 1000) ** (-1 / 1.2) for i in range(1, 1000)]
        self.assertAlmostEqual(alpha_mle(xs, 1.0)["alpha"], 1.2, delta=.03)
        self.assertAlmostEqual(poisson_ci(0)[1], 2.996, delta=.01)


if __name__ == "__main__":
    unittest.main()
