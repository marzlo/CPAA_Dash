"""
Fetch the Harman (NR1LB) tickets that our bugs link to, for the Pretest tab's
"Harman dependency" view, and write them to nr1lb.json.

Why a separate fetch: the main export (filter 12399) only sees an NR1LB ticket through
the link on one of our bugs, which carries its key, status and summary but not its
fields. The view needs the ticket's Team (customfield_10001): "PM team" there means the
ball is in MD's court, anything else means Harman owns the next step.

Keys come from the "Linked Issues" column of every *_export.csv already fetched in this
run, plus the Jira keys typed into harman_deps.json's extra rows and the tickets kept in
harman_history.json (so a closed one that is reopened still shows its current status). Runs after
fetch_jira.py and before build_data.py; needs the same JIRA_* environment variables.
"""
import csv
import glob
import json
import os
import re
import sys

csv.field_size_limit(sys.maxsize)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch_jira  # noqa: E402  (shares the auth headers and _post)

TEAM_FIELD_ID = "customfield_10001"   # "Team", confirmed on NR1LB-251 (2026-12-16)
OUT = os.environ.get("OUT_NR1LB", "nr1lb.json")
KEY_RE = re.compile(r"^NR1L[A-Z]*-\d+$")


def wanted_keys():
    keys = set()
    for path in glob.glob("*_export.csv"):
        with open(path, encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                try:
                    links = json.loads(row.get("Linked Issues") or "[]")
                except ValueError:
                    continue
                for x in links if isinstance(links, list) else []:
                    k = (x or {}).get("key", "")
                    if k.startswith("NR1LB-"):
                        keys.add(k)
    try:
        with open("harman_deps.json", encoding="utf-8") as f:
            deps = json.load(f)
        for x in deps.get("extra") or []:
            k = (x.get("jira") or "").strip().upper()
            if KEY_RE.match(k):
                keys.add(k)
    except (FileNotFoundError, ValueError):
        pass
    try:
        with open("harman_history.json", encoding="utf-8") as f:
            hist = json.load(f)
        past = list(hist.get("rows") or {}) + [x.get("k", "") for x in hist.get("before") or []]
        past += [k for n in (hist.get("notes") or {}).values() for k in n.get("next") or []]
        keys.update(k for k in past if KEY_RE.match(k))
    except (FileNotFoundError, ValueError):
        pass
    return sorted(keys)


def main():
    keys = wanted_keys()
    out = {}
    url = f"https://{fetch_jira.JIRA_SITE}/rest/api/3/search/jql"
    fields = ["summary", "status", "assignee", "priority", "duedate", "updated", "resolutiondate", TEAM_FIELD_ID]
    for i in range(0, len(keys), 80):
        chunk = keys[i:i + 80]
        token = None
        while True:
            body = {"jql": f"key in ({', '.join(chunk)})", "maxResults": 100, "fields": fields}
            if token:
                body["nextPageToken"] = token
            data = fetch_jira._post(url, body)
            for issue in data.get("issues", []):
                f = issue.get("fields") or {}
                team = f.get(TEAM_FIELD_ID)
                st = f.get("status") or {}
                out[issue["key"]] = {
                    "t": (f.get("summary") or "")[:160],
                    "s": st.get("name", ""),
                    "cat": (st.get("statusCategory") or {}).get("key", ""),
                    "team": (team or {}).get("name", "") if isinstance(team, dict) else (team or ""),
                    "a": (f.get("assignee") or {}).get("displayName", ""),
                    "pri": (f.get("priority") or {}).get("name", ""),
                    "due": f.get("duedate") or "",
                    "upd": (f.get("updated") or "")[:10],
                    "res": (f.get("resolutiondate") or "")[:10],
                }
            token = data.get("nextPageToken")
            if not token or not data.get("issues"):
                break
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)
    pm = sum(1 for v in out.values() if re.search(r"pm team", v["team"], re.I))
    print(f"NR1LB: {len(out)} of {len(keys)} linked tickets fetched ({pm} with Team = PM team) -> {OUT}")


if __name__ == "__main__":
    # The bugs' subtasks for the board cards ride on this workflow step: same moment, same
    # credentials, same best-effort footing. Neither fetch failing stops the other.
    try:
        import fetch_subtasks
        fetch_subtasks.main()
    except Exception as e:  # noqa: BLE001 — the cards then simply show no subtasks
        print(f"Subtasks not fetched: {e}")
    main()
