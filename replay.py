"""Verify the three recorded observations in the guest alert lab."""
import json
from pathlib import Path

rows = json.loads(Path("vm-alert-evidence.json").read_text())["observations"]
def check(condition, message):
    if not condition:
        raise ValueError(message)

check([r["stage"] for r in rows] == ["baseline", "firing", "cleared"], "Missing lab stages")
for section, field in [("vmi", "uid"), ("guest", "boot_id"), ("guest", "http_pid")]:
    check(len({r[section][field] for r in rows}) == 1, field + " changed")
times = [r["guest"]["uptime_seconds"] for r in rows]
check(times[0] < times[1] < times[2], "Unexpected uptime")
for r, probe, state in zip(rows, [1, 0, 1], ["inactive", "firing", "inactive"]):
    check(r["probe_success"] == probe and r["rule"]["state"] == state, "Unexpected alert")
    check(r["running_metric"] == 1 and r["vmi"]["phase"] == "Running", "VM stopped")
    print(f'{r["stage"]:10} probe={probe}   rule={state}')
print("PASS  Same VMI, boot ID and HTTP process across samples")
