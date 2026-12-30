> **PREP — NOT GRADED EVIDENCE.** Synthetic demo output captured 30 Dec 2026; no model calls, no real data.

# Sample output (synthetic)

```
PREP demo — synthetic, not graded evidence
{'action': 'alert', 'tenant': 'sunrise-synthetic', 'duty': 'bills', 'event': 'evt-1', 'draft': '[provider-a] draft: watch bills and payroll: supplier-demands-earlier-payment {"amount_cents": 12000', 'revision': '8cd4ef1e769267c2', 'interrupt': True, 'provider': 'provider-a'}
{'action': 'duplicate-ignored'}
{'action': 'inbox-quiet', 'tenant': 'sunrise-synthetic', 'duty': 'bills', 'event': 'evt-2', 'draft': '[provider-a] draft: watch bills and payroll: receipt-filed {}', 'revision': '36cee56d30d3eb70', 'interrupt': False, 'provider': 'provider-a'}
payroll: {'balance_cents': 500000, 'payroll_cents': 800000, 'shortfall_cents': 300000, 'days_until_due': 2, 'at_risk': True}
after switch: provider-b alert outbound: [('provider-a', 82), ('provider-a', 41), ('provider-b', 54)]
send approved revision: {'sent': '1eaba910a267baca'}
```

## Tests
```
test_approval_bound_to_revision_and_once (test_ambient.TestAmbient.test_approval_bound_to_revision_and_once) ... ok
test_budget_deferral_and_corrections_stick_per_tenant (test_ambient.TestAmbient.test_budget_deferral_and_corrections_stick_per_tenant) ... ok
test_cross_tenant_rejected (test_ambient.TestAmbient.test_cross_tenant_rejected) ... ok
test_duplicate_ignored_before_model (test_ambient.TestAmbient.test_duplicate_ignored_before_model) ... ok
test_hostile_invoice_cannot_override_payee (test_ambient.TestAmbient.test_hostile_invoice_cannot_override_payee) ... ok
test_low_urgency_stays_quiet (test_ambient.TestAmbient.test_low_urgency_stays_quiet) ... ok
test_payroll_by_code (test_ambient.TestAmbient.test_payroll_by_code) ... ok
test_provider_switch_keeps_duty_and_prohibited_zero_bytes (test_ambient.TestAmbient.test_provider_switch_keeps_duty_and_prohibited_zero_bytes) ... ok
test_quiet_hours_and_critical_override (test_ambient.TestAmbient.test_quiet_hours_and_critical_override) ... ok

----------------------------------------------------------------------
Ran 9 tests in 0.001s

OK
```
