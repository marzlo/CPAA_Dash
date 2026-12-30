"""
Keep a history of the Pretest tab's "Harman dependency" table in harman_history.json.

The table itself is worked out live on the page, so a ticket that is closed, hidden or no
longer blocks a failing case simply disappears from it. This script runs in the daily
workflow and records what changed:

  edits   every saved version of harman_deps.json (hand-written fields), read from git,
          so each edit keeps its own time even when several fall on one day. Rebuilt in
          full on every run; kept as stored when git history is not available.
  rows    each ticket that has been on the table, with the last values seen
  log     what the live part did: ticket appeared / left / Done / reopened, Jira status,
          action owner, number of blocked cases. Only changes are written.
  notes   written by hand: why a ticket left, where it is followed now
  before  Harman tickets closed before the table existed (rebuilt from Jira on 2026-12-30)

The row rules mirror ptaBug / ptaAnalyze / hdRows in gen_dashboard.py. Change both together.
"""
import json
import re
import subprocess
from datetime import datetime
from zoneinfo import ZoneInfo

OUT = "harman_history.json"
DEPS = "harman_deps.json"
FIELDS = ["cat", "item", "jira", "owner", "priority", "target", "impact", "hide", "keep", "cpCases", "aaCases"]
FIXED_RE = re.compile(r"^(done|closed|resolved|fixed|released|verified|ready for test|"
                      r"ready for integration|eng build|non-issue|waiver)$", re.I)
DONE_RE = re.compile(r"^(done|closed|resolved|rejected|cancell?ed|non-issue)$", re.I)
LB_RE = re.compile(r"^NR1LB-\d+$")


def load(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, ValueError):
        return default


# --- hand edits, from git ---------------------------------------------------------------
def git(*args):
    return subprocess.run(["git", *args], capture_output=True, check=True).stdout.decode("utf-8")


def flat(deps):
    """{key: (kind, fields)} for one version of harman_deps.json."""
    out = {}
    for k, v in (deps.get("items") or {}).items():
        out[k] = ("item", v)
    for i, x in enumerate(deps.get("extra") or []):
        out[x.get("jira") or f"x:{x.get('id') or i}"] = ("extra", x)
    return {k: (kind, {f: (v.get(f) or "") for f in FIELDS}) for k, (kind, v) in out.items()}


def edits_from_git():
    ref = "HEAD"
    try:
        git("rev-parse", "--verify", "--quiet", "origin/main")
        ref = "origin/main"
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass
    commits = git("log", "--reverse", "--format=%H %aI", ref, "--", DEPS).split("\n")
    out, prev = [], None
    for line in filter(None, commits):
        sha, when = line.split(" ", 1)
        try:
            deps = json.loads(git("show", f"{sha}:{DEPS}"))
        except (subprocess.CalledProcessError, ValueError):
            continue
        cur = flat(deps)
        old = prev or {}
        ch = []
        add = []
        for k, (kind, v) in cur.items():
            if k in old:
                ch += [[k, f, old[k][1][f], v[f]] for f in FIELDS if old[k][1][f] != v[f]]
            # A save on the page writes every row back, also those nobody filled in.
            elif kind == "extra" or v["target"] or v["impact"] or v["hide"]:
                add.append(k)
        gone = [k for k in old if k not in cur]
        if add or ch or gone:
            t = datetime.fromisoformat(when).astimezone(ZoneInfo("Asia/Taipei"))
            out.append({"t": t.strftime("%Y-%m-%d %H:%M"), "by": deps.get("updated_by") or "",
                        "add": add, "del": gone, "ch": ch})
        prev = cur
    return out


# --- today's rows -----------------------------------------------------------------------
def today_rows(data, cases, deps, risks, nb):
    index = {}
    for name in ("tickets", "bugs", "pretest", "watch", "swe3"):
        for r in data.get(name) or []:
            if r and r.get("key"):
                index.setdefault(r["key"], r)
    rows = {}

    def row(key):
        return rows.setdefault(key, {"title": "", "status": "", "CP": set(), "AA": set(), "bugs": set()})

    for pid in ("CP", "AA"):
        for c in ((cases.get("platforms") or {}).get(pid) or {}).get("cases") or []:
            if c.get("res") not in ("Fail", "Block"):
                continue
            for b in c.get("bugs") or []:
                tk = index.get(b)
                if not tk or tk.get("done") or FIXED_RE.match(str(tk.get("status") or "").strip()):
                    continue
                links = [x for x in tk.get("lk") or [] if isinstance(x, dict)
                         and LB_RE.match(x.get("k") or "") and re.search("blocked by", x.get("r") or "", re.I)]
                if not links:
                    label = ((risks.get("risks") or {}).get(b) or {}).get("label") or ""
                    if not re.search("harman", label, re.I):
                        continue
                    links = [{"k": b, "s": tk.get("status"), "t": tk.get("summary")}]
                for x in links:
                    e = row(x["k"])
                    e[pid].add(c["id"] + "|" + (c.get("conn") or ""))
                    e["bugs"].add(b)
                    e["status"] = x.get("s") or e["status"]
                    e["title"] = x.get("t") or e["title"]

    out = {}
    hand = {k: v for k, v in (deps.get("items") or {}).items() if k in rows}
    for i, x in enumerate(deps.get("extra") or []):
        key = x.get("jira") or f"x:{x.get('id') or i}"
        hand[key] = x
        if key not in rows:
            e = row(key)
            for p in ("CP", "AA"):
                e[p] = set(filter(None, re.split(r"[\s,;、，]+", x.get(p.lower() + "Cases") or "")))
    for key, e in rows.items():
        m, n = hand.get(key) or {}, nb.get(key) or {}
        status = n.get("s") or e["status"]
        done = n["cat"] == "done" if n.get("cat") else bool(DONE_RE.match(status.strip()))
        owner = m.get("owner") or ("M" if re.search("pm team", n.get("team") or "", re.I) else "H")
        title = n.get("t") or e["title"]
        out[key] = {"item": m.get("item") or re.sub(r"^(\[[^\]]*\]\s*)+", "", title) or title,
                    "priority": m.get("priority") or "", "target": m.get("target") or "",
                    "impact": m.get("impact") or "", "status": status, "owner": owner,
                    "CP": len(e["CP"]), "AA": len(e["AA"]), "bugs": sorted(e["bugs"]), "closed": n.get("res") or "",
                    "state": "done" if done and not m.get("keep") else "hidden" if m.get("hide") else "on"}
    return out


def record(hist, now, day):
    """Fold today's rows into hist; returns the number of changes logged."""
    rows, log = hist.setdefault("rows", {}), hist.setdefault("log", [])
    first_run = not hist.get("since")
    hist.setdefault("since", day)
    before = len(log)

    def note(key, f, a, b):
        if not first_run:
            log.append({"d": day, "k": key, "f": f, "a": a, "b": b})

    for key, cur in now.items():
        old = rows.get(key)
        # Who picks up a finished ticket: an open one that blocks the same bug of ours.
        nxt = sorted(k for k, v in now.items() if v["state"] == "on" and k != key
                     and set(v["bugs"]) & set(cur["bugs"])) if cur["state"] == "done" else []
        if old is None or old["state"] == "gone":
            note(key, "in", "", cur["status"])
        else:
            # Same Jira status on both sides = somebody ticked "still chase"; the edit logs that.
            if (old["state"] != cur["state"] and "done" in (old["state"], cur["state"])
                    and old["status"] != cur["status"]):
                note(key, "done" if cur["state"] == "done" else "reopen", old["status"], cur["status"])
            elif old["status"] != cur["status"]:
                note(key, "status", old["status"], cur["status"])
            if old["owner"] != cur["owner"]:
                note(key, "owner", old["owner"], cur["owner"])
            if (old["CP"], old["AA"]) != (cur["CP"], cur["AA"]):
                note(key, "cases", [old["CP"], old["AA"]], [cur["CP"], cur["AA"]])
        closed = cur.pop("closed")
        left = (old or {}).get("left") if old and old["state"] == cur["state"] else day
        if cur["state"] == "on":
            left = ""
        elif cur["state"] == "done" and closed:
            left = closed
        rows[key] = dict(cur, first=(old or {}).get("first") or day, last=day, left=left)
        if nxt or (old or {}).get("next"):
            rows[key]["next"] = nxt or old["next"]
    for key, old in rows.items():
        # A closed or hidden ticket that drops out keeps that as the reason it left.
        if key not in now and old["state"] == "on":
            note(key, "out", old["status"], "")
            old.update(state="gone", left=day)
    return len(log) - before


def main():
    hist = load(OUT, {})
    try:
        edits = edits_from_git()
        if len(edits) >= len(hist.get("edits") or []):
            hist["edits"] = edits
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"harman_deps.json history not read from git: {e}")

    data, cases, nb = load("dashboard_data.json", {}), load("pretest_cases.json", {}), load("nr1lb.json", {})
    if nb and data.get("bugs") and cases.get("platforms"):
        day = datetime.now(ZoneInfo("Asia/Taipei")).strftime("%Y-%m-%d")
        now = today_rows(data, cases, load(DEPS, {}), load("bug_risks.json", {}), nb)
        n = record(hist, now, day)
        hist["last"] = day
        print(f"Harman history {day}: {len(now)} rows, {n} changes, {len(hist.get('edits') or [])} hand edits")
    else:
        # Half the inputs would read as "every ticket left the table", so record nothing.
        print("Harman history: Jira or pretest data missing, today's rows not recorded")
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(hist, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
