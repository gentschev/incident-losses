"""python3 -m unittest discover tests"""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from common import DATA, Prices, load_model, read_csv
from ai_losses import check as check_ai, counted
from analyze import counted as in_window, scope_tests
from build import losses
from tail import alpha_mle, poisson_ci
from workings import TOLERANCE, Workings, evaluate, functions, load, standards

AI_TABLES = [read_csv(DATA / "ai" / f) for f in ("ai_losses.csv", "ai_loss_amounts.csv", "aiid_screen.csv")]


def inc(**k):
    r = {"id": "x-2025", "name": "x", "category": "cyber", "cause": "malicious", "unit": "event", "record_type": "loss", "start_date": "2025", "confidence": "low",
         "life_years_per_death": ""}
    for f in ("deaths", "serious_injuries"):
        for q in ("low", "central", "high"): r[f"{f}_{q}"] = ""
    return {**r, **k}


def comp(name, v, year="2025", cur="USD", share="1", nature="resource"):
    return {"incident_id": "x-2025", "component": name, "nature": nature, "society_share": share, "low": v, "central": v, "high": v, "currency": cur, "price_year": year}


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

    def test_payment_for_deaths_is_never_in_the_loss(self):
        r = losses([inc(deaths_central="1")], [comp("property_damage", 1e6), comp("death_injury_compensation", 9e6)])[0]
        self.assertAlmostEqual(r["economic_central"], 1e6)
        self.assertAlmostEqual(r["death_injury_compensation_central"], 9e6)
        self.assertAlmostEqual(r["total_central"], 1e6 + 33.6 * 150000)

    def test_only_a_payment_for_deaths_means_loss_unknown(self):
        self.assertIsNone(losses([inc(deaths_central="1")], [comp("death_injury_compensation", 9e6)])[0]["economic_central"])

    def test_induced_response_is_not_a_loss(self):
        r = losses([inc()], [comp("property_damage", 1e6), comp("induced_response", 5e9), comp("time_loss", 3e6)])[0]
        self.assertAlmostEqual(r["economic_central"], 1e6)
        self.assertAlmostEqual(r["induced_response_central"], 5e9)
        self.assertAlmostEqual(r["time_loss_central"], 3e6)

    def test_no_figure_is_blank_not_zero(self):
        self.assertIsNone(losses([inc()], [])[0]["economic_central"])

    def test_loss_to_society_leaves_out_what_others_gained(self):
        r = losses([inc()], [comp("victim_financial_loss", 7e6, share="0", nature="taken"), comp("business_interruption", 4e6, share="0.25"), comp("response_cleanup", 1e6),
                             comp("victim_financial_loss", 2e6, share="0", nature="moved")])[0]
        self.assertAlmostEqual(r["economic_central"], 14e6)
        self.assertAlmostEqual(r["society_central"], 2e6)
        self.assertAlmostEqual(r["welfare_central"], 9e6)

    def test_unmeasured_cost_is_listed(self):
        r = losses([inc()], [comp("property_damage", 1e6), comp("health_care", ""), comp("business_interruption", 1e6, share="")])[0]
        self.assertAlmostEqual(r["economic_central"], 2e6)
        self.assertEqual(r["missing_parts"], "health_care; society share of business_interruption")

    def test_only_an_unmeasured_cost_means_loss_unknown(self):
        self.assertIsNone(losses([inc()], [comp("health_care", "")])[0]["economic_central"])

    def test_unknown_deaths_are_not_zero(self):
        r = losses([inc(serious_injuries_central="0")], [comp("property_damage", 1e6)])[0]
        self.assertIsNone(r["deaths_central"]); self.assertEqual(r["lives_complete"], "false")
        self.assertEqual(losses([inc(deaths_central="0", serious_injuries_central="0")], [])[0]["lives_complete"], "true")

    def test_central_life_value(self):
        m = load_model()
        self.assertAlmostEqual(m["life"]["healthy_life_years_per_death"] * m["life"]["value_per_life_year"]["central"], 5.04e6, delta=1e4)

    def test_tail(self):
        xs = [(i / 1000) ** (-1 / 1.2) for i in range(1, 1000)]
        self.assertAlmostEqual(alpha_mle(xs, 1.0)["alpha"], 1.2, delta=.03)
        self.assertAlmostEqual(poisson_ci(0)[1], 2.996, delta=.01)

    def test_scope_tests_change_something(self):
        t = scope_tests()
        self.assertEqual(len({frozenset((r["id"], r["economic_central"]) for r in v) for v in t.values()}), len(t))

    def test_formula_language(self):
        f = functions(Prices(2025))
        self.assertAlmostEqual(evaluate("(a - 2) * waiting(0.05, 16)", {"a": 12}, f)[0], 5.419, places=3)
        self.assertAlmostEqual(evaluate("spread(0.02, 25)", {}, f)[0], 0.7809, places=4)
        self.assertEqual(standards(load_model())["machine_office_pc_central"], 290)
        for bad in ("__import__('os')", "a.b", "missing + 1", "[1][0]"):
            with self.assertRaises(ValueError): evaluate(bad, {"a": 1}, f)

    def test_every_amount_follows_from_its_formula(self):
        self.assertEqual(load()[1].check(), [])

    def test_a_wrong_input_is_noticed(self):
        t, W = load()
        r = next(r for r in t["inputs"] if r["name"] == "decom_total"); r["value"] = str(float(r["value"]) * (1 + 5 * TOLERANCE))
        self.assertTrue(Workings(t["components"], t["inputs"], t["judgements"]).check(["fukushima-daiichi-2011"]))

    def test_an_alternative_changes_every_part_that_moves(self):
        t, W = load()
        find = lambda i, words: next(j for j in W.judg[i] if j["alternative"].startswith(words))
        crowd = "crowdstrike-outage-2024"
        self.assertAlmostEqual(W.effect(crowd, find(crowd, "Take all of it as lost income")), 0, delta=1)      # the same total, divided differently
        self.assertAlmostEqual(W.effect(crowd, find(crowd, "Use the $15 billion")) / 1e9, 15 * 1.0263 - W.loss(crowd) / 1e9, delta=.05)
        self.assertGreater(W.effect("notpetya-2017", find("notpetya-2017", "Count the delayed sales")), 0)     # added, not put in place of the rest
        self.assertGreater(W.effect("southwest-meltdown-2022", next(j for j in W.judg["southwest-meltdown-2022"] if j["alternative_counted"] == "yes")), 0)

    def test_programmes_are_not_in_the_counts(self):
        r = {"record_type": "loss", "unit": "event", "year": 2010, "category": "fraud"}
        self.assertEqual(len(in_window([r, {**r, "unit": "programme"}])), 1)

    def test_unknown_society_share_makes_a_minimum(self):
        r = losses([inc()], [comp("property_damage", 1e6), comp("business_interruption", 1e6, share="")])[0]
        self.assertEqual((r["society_central"], r["society_complete"]), (1e6, "false"))

    def test_ai_table_is_consistent(self):
        self.assertEqual(check_ai(*AI_TABLES), [])

    def test_ai_table_catches_a_missing_quote(self):
        L, A, S = AI_TABLES
        self.assertTrue(check_ai(L, [{**A[0], "quote": ""}] + A[1:], S))

    def test_ai_counts_leave_out_models_ventures_and_rules(self):
        base = {"loss_central_2025usd": 5e6, "unit": "event", "loss_evidence": "counted", "loss_type": "fraud_theft", "ai_role": "tool", "ai_evidence": "reported", "technology": "generative"}
        self.assertTrue(counted({**base, "loss_central_2025usd": 0.0}), "a loss of zero is an amount")
        self.assertTrue(counted(base))
        for k, v in (("loss_evidence", "modelled"), ("loss_type", "venture_closure"), ("technology", "fixed_rules"), ("ai_role", "claimed_only"), ("ai_evidence", "inferred"), ("ai_evidence", "victim_or_press"), ("unit", "annual_aggregate"), ("loss_central_2025usd", None)):
            self.assertFalse(counted({**base, k: v}), k)


if __name__ == "__main__":
    unittest.main()
