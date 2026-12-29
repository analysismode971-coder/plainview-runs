"""Share a run result and print the link (standard library only).

    python share_run.py --name "nightly e2e" --status passed --passed 48 --failed 0 --result results.json
"""
import argparse, json, urllib.request

BASE = "https://plainview-agent.dev/_gh1-py"

def share_run(name=None, status=None, duration_s=None, passed=None, failed=None, skipped=None, result=None):
    body = {k: v for k, v in dict(name=name, status=status, duration_s=duration_s, passed=passed,
                                  failed=failed, skipped=skipped, result=result).items() if v is not None}
    req = urllib.request.Request(BASE + "/v1/runs", json.dumps(body).encode(), {"content-type": "application/json", "user-agent": "plainview-runs/1.0"})
    r = json.load(urllib.request.urlopen(req, timeout=15))
    r["link"] = "https://plainview-agent.dev" + r["url"]
    return r

if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--name"); a.add_argument("--status")
    a.add_argument("--duration-s", type=float); a.add_argument("--passed", type=int)
    a.add_argument("--failed", type=int); a.add_argument("--skipped", type=int)
    a.add_argument("--result", help="file with the full result (kept private)")
    o = a.parse_args()
    res = open(o.result, encoding="utf-8", errors="replace").read() if o.result else None
    r = share_run(o.name, o.status, o.duration_s, o.passed, o.failed, o.skipped, res)
    print(r["link"], r["receipt"]["sha256"])
