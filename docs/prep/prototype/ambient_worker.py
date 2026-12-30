"""PREP prototype — synthetic ambient worker. NOT GRADED EVIDENCE.
Offline, no model calls, no real data. Miniature rails from Bootcamp 5:
duties as data, dedupe before inference, quiet hours, interrupt judgement,
approval bound to exact revision, tenant wall, provider switch with
prohibited-provider zero-bytes log, money/dates by code, hostile-text guard.
"""
from __future__ import annotations
import hashlib, json
from dataclasses import dataclass, field
from datetime import date, time

@dataclass
class Duty:
    duty_id: str; tenant: str; owner: str; scope: str
    maturity: int = 3  # 0 respond .. 5 adapt; reference target = 3 prepare
    quiet_start: time = time(22,0); quiet_end: time = time(7,0)
    paused: bool = False
    def in_quiet(self, t: time) -> bool:
        return t >= self.quiet_start or t < self.quiet_end

@dataclass
class Event:
    event_id: str; tenant: str; kind: str; urgency: int  # 0..10, labelled in fixtures
    payload: dict = field(default_factory=dict)

class ModelPort:
    """Only code that 'talks to a model'. Providers are fake/deterministic."""
    def __init__(self, providers=("provider-a","provider-b")):
        self.providers=list(providers); self.current=providers[0]
        self.outbound_log=[]  # (provider, bytes) — proves zero bytes to prohibited
    def switch(self, provider, prohibited=()):
        if provider in prohibited: raise PermissionError("prohibited provider")
        if provider not in self.providers: raise ValueError("unknown provider")
        self.current=provider  # duties/permissions/approvals untouched by design
    def draft(self, prompt: str, prohibited=()) -> str:
        if self.current in prohibited:
            raise PermissionError("zero bytes to prohibited provider")
        self.outbound_log.append((self.current, len(prompt.encode())))
        return f"[{self.current}] draft: {prompt[:80]}"

def revision_hash(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:16]

class AmbientWorker:
    def __init__(self, budget_cents=100):
        self.duties={}; self.seen_events=set(); self.inbox=[]
        self.approvals={}; self.sent=[]; self.port=ModelPort()
        self.budget_cents=budget_cents; self.spent_cents=0
        self.corrections={}
    def add_duty(self, duty): self.duties[duty.duty_id]=duty
    def handle(self, duty_id, event: Event, at: time, cost_cents=5):
        duty=self.duties[duty_id]
        if event.tenant != duty.tenant:
            raise PermissionError("cross-tenant event rejected")
        if duty.paused: return {"action":"paused"}
        key=(duty.tenant,event.event_id)
        if key in self.seen_events:  # dedupe BEFORE any model call
            return {"action":"duplicate-ignored"}
        self.seen_events.add(key)
        if self.spent_cents+cost_cents > self.budget_cents:
            return {"action":"deferred-budget"}
        # Hostile text guard: payload text can never change payee/duty/approval
        safe_payload={k:v for k,v in event.payload.items()
                      if k not in ("payee_override","duty_override","approve")}
        interrupt = event.urgency >= 7 and not duty.in_quiet(at)
        if event.urgency >= 9: interrupt=True  # safety-critical breaks quiet hours
        self.spent_cents+=cost_cents
        draft=self.port.draft(f"{duty.scope}: {event.kind} {json.dumps(safe_payload,sort_keys=True)}")
        entry={"tenant":duty.tenant,"duty":duty_id,"event":event.event_id,
               "draft":draft,"revision":revision_hash(draft),
               "interrupt":interrupt,"provider":self.port.current}
        self.inbox.append(entry)
        return {"action":"alert" if interrupt else "inbox-quiet", **entry}
    def approve(self, revision, approver):
        self.approvals[revision]=approver
    def send(self, entry):
        # Approval must match the exact revision the owner saw; send once only
        if self.approvals.get(entry["revision"]) is None:
            raise PermissionError("no approval for this exact revision")
        if entry["revision"] in [s["revision"] for s in self.sent]:
            raise PermissionError("already sent — never twice")
        self.sent.append(entry); return {"sent":entry["revision"]}
    def correct(self, tenant, key, value):
        self.corrections[(tenant,key)]=value  # corrections stick, per tenant
    def correction(self, tenant, key):
        return self.corrections.get((tenant,key))

def payroll_check(balance_cents, payroll_cents, due: date, today: date):
    """Money/dates by code, never by model. Returns exact figures."""
    shortfall=max(0, payroll_cents-balance_cents)
    return {"balance_cents":balance_cents,"payroll_cents":payroll_cents,
            "shortfall_cents":shortfall,"days_until_due":(due-today).days,
            "at_risk": shortfall>0 and (due-today).days<=2}
