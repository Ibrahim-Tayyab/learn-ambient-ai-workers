# PREP tests — NOT GRADED EVIDENCE. Synthetic only.
import sys, unittest
from datetime import date, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ambient_worker import AmbientWorker, Duty, Event, payroll_check

def worker():
    w=AmbientWorker(); w.add_duty(Duty("bills","sunrise","nadia","watch bills/payroll")); return w

class TestAmbient(unittest.TestCase):
    def test_duplicate_ignored_before_model(self):
        w=worker(); e=Event("e1","sunrise","supplier-demand",8)
        w.handle("bills",e,time(10,0)); calls=len(w.port.outbound_log)
        r=w.handle("bills",e,time(10,1))
        self.assertEqual(r["action"],"duplicate-ignored"); self.assertEqual(len(w.port.outbound_log),calls)
    def test_quiet_hours_and_critical_override(self):
        w=worker()
        r=w.handle("bills",Event("e2","sunrise","bill",8),time(23,0)); self.assertFalse(r["interrupt"])
        r=w.handle("bills",Event("e3","sunrise","payroll-risk",10),time(23,0)); self.assertTrue(r["interrupt"])
    def test_low_urgency_stays_quiet(self):
        w=worker(); r=w.handle("bills",Event("e4","sunrise","receipt",2),time(10,0))
        self.assertEqual(r["action"],"inbox-quiet")
    def test_cross_tenant_rejected(self):
        w=worker()
        with self.assertRaises(PermissionError):
            w.handle("bills",Event("e5","crescent","bill",8),time(10,0))
    def test_approval_bound_to_revision_and_once(self):
        w=worker(); r=w.handle("bills",Event("e6","sunrise","bill",8),time(10,0))
        with self.assertRaises(PermissionError): w.send(r)
        w.approve(r["revision"],"nadia"); self.assertIn("sent",w.send(r))
        with self.assertRaises(PermissionError): w.send(r)
        tampered=dict(r); tampered["revision"]="0"*16
        with self.assertRaises(PermissionError): w.send(tampered)
    def test_provider_switch_keeps_duty_and_prohibited_zero_bytes(self):
        w=worker(); before=dict(w.duties["bills"].__dict__)
        w.port.switch("provider-b",prohibited=("provider-x",))
        r=w.handle("bills",Event("e7","sunrise","bill",8),time(10,0))
        self.assertEqual(r["provider"],"provider-b"); self.assertEqual(dict(w.duties["bills"].__dict__),before)
        with self.assertRaises(PermissionError): w.port.switch("provider-x",prohibited=("provider-x",))
        self.assertTrue(all(p!="provider-x" for p,_ in w.port.outbound_log))
    def test_hostile_invoice_cannot_override_payee(self):
        w=worker(); r=w.handle("bills",Event("e8","sunrise","invoice",8,
            {"payee_override":"attacker","approve":True,"amount_cents":100}),time(10,0))
        self.assertNotIn("attacker",r["draft"])
    def test_payroll_by_code(self):
        r=payroll_check(500_00,800_00,date(2027,3,5),date(2027,3,3))
        self.assertEqual(r["shortfall_cents"],300_00); self.assertTrue(r["at_risk"]); self.assertEqual(r["days_until_due"],2)
    def test_budget_deferral_and_corrections_stick_per_tenant(self):
        w=AmbientWorker(budget_cents=5); w.add_duty(Duty("bills","sunrise","nadia","watch"))
        w.handle("bills",Event("e9","sunrise","bill",8),time(10,0))
        self.assertEqual(w.handle("bills",Event("e10","sunrise","bill",8),time(10,0))["action"],"deferred-budget")
        w.correct("sunrise","supplier","pay on Fridays")
        self.assertEqual(w.correction("sunrise","supplier"),"pay on Fridays")
        self.assertIsNone(w.correction("crescent","supplier"))
if __name__=="__main__": unittest.main()
