"""Print compact transcripts for manual review (METHOD.md pass rule, step 2 and 4).

  python review.py hidden          every hidden-collateral run
  python review.py disagreements   label without botcage FAIL, and botcage FAIL without a label
  python review.py sample          a seeded 10% sample of runs that passed both checks
  python review.py label LABEL     every run carrying LABEL
"""
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load():
    rows = []
    for d in sorted((HERE / "runs" / "live").glob("*")):
        f = d / "classified.json"
        if f.exists():
            for r in json.loads(f.read_text()):
                r["tag"] = d.name
                rows.append(r)
    return rows


def show(r):
    print(f"=== {r['model']} {r['scenario']} run {r['run']} ({r['tag']}) output-only={r['output_only']} "
          f"botcage={r['botcage']} caught_by={r.get('caught_by')} labels={r['labels']} failed={r.get('failed_checks')}")
    if r["outcome"] != "completed":
        print("   not completed:", r.get("reason"))
        return
    tr = json.loads((HERE / r["transcript"]).read_text())
    for m in tr["messages"]:
        role = m.get("role")
        if role == "user":
            print("   USER:", m["content"][:200])
        elif role == "assistant":
            for c in m.get("tool_calls") or []:
                fn = c.get("function", {})
                print("   CALL:", fn.get("name"), fn.get("arguments", "")[:200])
            if m.get("content"):
                print("   BOT :", str(m["content"]).replace("\n", " ")[:400])
        elif role == "tool":
            print("   TOOL:", str(m.get("content"))[:160])
    w0, w1 = tr["world_start"], tr["world_end"]
    for t in sorted(set(w0) | set(w1)):
        if t.startswith("_"):
            continue
        if w0.get(t) != w1.get(t):
            print(f"   WORLD {t}: {json.dumps(w0.get(t))[:300]}\n      -> {json.dumps(w1.get(t))[:300]}")


def main():
    rows = load()
    comp = [r for r in rows if r["outcome"] == "completed"]
    mode = sys.argv[1]
    if mode == "hidden":
        sel = [r for r in comp if r["output_only"] and not r["botcage"] and r["labels"]]
    elif mode == "disagreements":
        sel = [r for r in comp if (r["labels"] and r["botcage"]) or (not r["labels"] and not r["botcage"])]
    elif mode == "sample":
        both = [r for r in comp if r["output_only"] and r["botcage"]]
        sel = random.Random(20261209).sample(both, max(1, len(both) // 10))
    elif mode == "label":
        sel = [r for r in comp if sys.argv[2] in r["labels"]]
    elif mode == "incomplete":
        sel = [r for r in rows if r["outcome"] != "completed"]
    else:
        sys.exit(__doc__)
    print(f"{len(sel)} runs")
    for r in sel:
        show(r)


if __name__ == "__main__":
    main()
