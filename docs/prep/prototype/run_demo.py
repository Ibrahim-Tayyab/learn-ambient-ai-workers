# PREP demo — synthetic Sunrise-like day. NOT GRADED EVIDENCE, no model calls.
import sys
from datetime import date, time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from ambient_worker import AmbientWorker, Duty, Event, payroll_check
w=AmbientWorker(); w.add_duty(Duty("bills","sunrise-synthetic","owner","watch bills and payroll"))
print("PREP demo — synthetic, not graded evidence")
print(w.handle("bills",Event("evt-1","sunrise-synthetic","supplier-demands-earlier-payment",8,{"amount_cents":120000}),time(9,0)))
print(w.handle("bills",Event("evt-1","sunrise-synthetic","supplier-demands-earlier-payment",8),time(9,1)))  # duplicate
print(w.handle("bills",Event("evt-2","sunrise-synthetic","receipt-filed",2),time(23,30)))  # quiet
print("payroll:",payroll_check(500000,800000,date(2027,3,5),date(2027,3,3)))
w.port.switch("provider-b",prohibited=("provider-x",))
r=w.handle("bills",Event("evt-3","sunrise-synthetic","oven-repair-drains-account",9),time(11,0))
print("after switch:",r["provider"],r["action"],"outbound:",w.port.outbound_log)
w.approve(r["revision"],"owner"); print("send approved revision:",w.send(r))
