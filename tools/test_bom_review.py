import copy
import unittest
from bom_review import review, SCOPES
from extended_catalog import catalogs

def fixture():
    nodes=[dict(id=f"n{i}",server_id="INF-0008",server_sku="DEMO-SERVER",
                adapter_id="INF-0007",adapter_sku="DEMO-NIC",adapter_count=1)
           for i in range(4)]
    switches=[dict(id=s,catalog_id="INF-0003",sku="DEMO-SWITCH",failure_domain=s)
              for s in ("fabric-a","fabric-b")]
    links=[dict(id=n["id"]+"-"+s["id"],node=n["id"],switch=s["id"],
                switch_connector="QSFP-DD",switch_native_gbps=400,rate_gbps=400,
                media_kind="dac",media_sku="DEMO-DAC",compatibility_ref="synthetic assertion")
           for n in nodes for s in switches]
    plan=dict(version=1,scenario="synthetic",as_of="2026-12-10",currency="CNY",tax_basis="tax-exclusive",
              budget_minor=100000,min_link_gbps=400,min_surviving_links=1,nodes=nodes,
              switches=switches,links=links,extras=[dict(category="power",sku="DEMO-PDU",quantity=2)],
              scope_reviews={k:dict(status="addressed",evidence="synthetic assertion") for k in SCOPES},
              prices={})
    for key in ("server:INF-0008:DEMO-SERVER","adapter:INF-0007:DEMO-NIC",
                "switch:INF-0003:DEMO-SWITCH","media:dac:DEMO-DAC","extra:power:DEMO-PDU"):
        plan["prices"][key]=dict(currency="CNY",tax_basis="tax-exclusive",unit_minor=100,
                                 valid_through="2026-12-31",evidence="synthetic price, not quotation")
    return plan

class BomTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.hardware,_=catalogs()
    def setUp(self):
        self.p=fixture()
    def run_review(self):
        return review(self.p,self.hardware)
    def test_four_nodes_dual_fabric(self):
        result=self.run_review()
        self.assertEqual(result["status"],"candidate-review")
        self.assertFalse(result["approved"])
        self.assertEqual(result["total_minor"],2000)
        self.assertEqual(result["node_links"]["n0"]["surviving_single_switch_domain_loss"],1)
    def test_media_quantity(self):
        self.assertEqual(next(i for i in self.run_review()["bom"] if i["kind"]=="media")["quantity"],8)
    def test_two_native_400g_ports_not_four(self):
        self.p["switches"][0]["catalog_id"]="INF-0001"
        for l in self.p["links"]:
            if l["switch"]=="fabric-a": l["switch_connector"]="QSFP56-DD"
        del self.p["prices"]["switch:INF-0003:DEMO-SWITCH"]
        result=self.run_review()
        self.assertEqual(result["status"],"rejected")
        self.assertTrue(any("physical switch ports exhausted" in e for e in result["errors"]))
    def test_no_inferred_breakout(self):
        self.p["links"][0]["switch_native_gbps"]=200
        self.assertEqual(self.run_review()["status"],"rejected")
    def test_adapter_rate(self):
        self.p["nodes"][0]["adapter_id"]="INF-0006"
        self.p["prices"]={}
        self.assertTrue(any("link exceeds endpoint" in e for e in self.run_review()["errors"]))
    def test_adapter_ports(self):
        self.p["nodes"][0]["adapter_id"]="INF-0005"
        self.p["prices"]={}
        self.assertTrue(any("adapter ports exhausted" in e for e in self.run_review()["errors"]))
    def test_shared_switch_domain(self):
        self.p["switches"][1]["failure_domain"]="fabric-a"
        self.assertEqual(self.run_review()["status"],"rejected")
    def test_unconnected_node(self):
        self.p["links"]=[l for l in self.p["links"] if l["node"]!="n0"]
        self.assertTrue(any("unconnected" in e for e in self.run_review()["errors"]))
    def test_missing_quote(self):
        self.p["prices"].pop("media:dac:DEMO-DAC")
        result=self.run_review()
        self.assertIsNone(result["total_minor"])
        self.assertEqual(result["known_subtotal_minor"],1200)
        self.assertEqual(result["status"],"pending")
    def test_expired_quote(self):
        self.p["prices"]["media:dac:DEMO-DAC"]["valid_through"]="2026-12-09"
        self.assertIsNone(self.run_review()["total_minor"])
    def test_mixed_currency(self):
        self.p["prices"]["media:dac:DEMO-DAC"]["currency"]="USD"
        with self.assertRaisesRegex(ValueError,"mixed currency"):
            self.run_review()
    def test_mixed_tax(self):
        self.p["prices"]["media:dac:DEMO-DAC"]["tax_basis"]="tax-inclusive"
        with self.assertRaisesRegex(ValueError,"tax basis"):
            self.run_review()
    def test_budget_exceeded(self):
        self.p["budget_minor"]=100
        self.assertEqual(self.run_review()["status"],"rejected")
    def test_unknown_sku(self):
        self.p["nodes"][0]["server_sku"]=None
        result=self.run_review()
        self.assertEqual(result["status"],"pending")
        self.assertIsNone(result["total_minor"])
    def test_missing_compatibility(self):
        self.p["links"][0]["compatibility_ref"]=None
        self.assertEqual(self.run_review()["status"],"pending")
    def test_scope_pending(self):
        self.p["scope_reviews"]["power_cooling"]["status"]="pending"
        self.assertEqual(self.run_review()["status"],"pending")
    def test_bool_quantity_rejected(self):
        self.p["nodes"][0]["adapter_count"]=True
        with self.assertRaises(ValueError):
            self.run_review()
    def test_duplicate_link_rejected(self):
        self.p["links"].append(copy.deepcopy(self.p["links"][0]))
        with self.assertRaises(ValueError):
            self.run_review()
    def test_unknown_catalog_rejected(self):
        self.p["switches"][0]["catalog_id"]="INF-9999"
        with self.assertRaises(ValueError):
            self.run_review()
    def test_missing_scope_rejected(self):
        del self.p["scope_reviews"]["rack_space"]
        with self.assertRaises(ValueError):
            self.run_review()
    def test_price_for_unknown_item_rejected(self):
        self.p["prices"]["unknown"]=next(iter(self.p["prices"].values()))
        with self.assertRaises(ValueError):
            self.run_review()

if __name__=="__main__":
    unittest.main()
