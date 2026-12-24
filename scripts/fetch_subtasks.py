"""
Fetch the Jira subtasks of our bugs for the bug boards, and write them to subtasks.json:
{parent key: [{k, t, s, cat, a, due}, ...]}, in key order.

Why a separate fetch: the main export (filter 12399) lists the bugs but not their
subtasks, and Jira's own "subtasks" field on a bug carries no assignee.

Parents are the Bug rows of jira_export.csv. Called from fetch_nr1lb.py's workflow step
(after fetch_jira.py, before gen_dashboard.py); also runs on its own. Needs the same JIRA_* environment variables.
"""
import csv
import json
import os
import sys

csv.field_size_limit(sys.maxsize)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch_jira  # noqa: E402  (shares the auth headers and _post)

SRC = os.environ.get("SUBTASK_PARENTS_CSV", "jira_export.csv")
OUT = os.environ.get("OUT_SUBTASKS", "subtasks.json")


def parent_keys():
    with open(SRC, encoding="utf-8-sig") as f:
        return sorted({r["Issue key"] for r in csv.DictReader(f)
                       if r.get("Issue Type") == "Bug" and r.get("Issue key")})


def main():
    keys = parent_keys()
    out = {}
    url = f"https://{fetch_jira.JIRA_SITE}/rest/api/3/search/jql"
    fields = ["summary", "status", "assignee", "duedate", "parent"]
    for i in range(0, len(keys), 80):
        token = None
        while True:
            body = {"jql": f"parent in ({', '.join(keys[i:i + 80])})", "maxResults": 100, "fields": fields}
            if token:
                body["nextPageToken"] = token
            data = fetch_jira._post(url, body)
            for issue in data.get("issues", []):
                f = issue.get("fields") or {}
                parent = (f.get("parent") or {}).get("key", "")
                if not parent:
                    continue
                st = f.get("status") or {}
                out.setdefault(parent, []).append({
                    "k": issue["key"],
                    "t": (f.get("summary") or "")[:200],
                    "s": st.get("name", ""),
                    "cat": (st.get("statusCategory") or {}).get("key", ""),   # new / indeterminate / done
                    "a": (f.get("assignee") or {}).get("displayName", ""),
                    "due": f.get("duedate") or "",
                })
            token = data.get("nextPageToken")
            if not token or not data.get("issues"):
                break
    for subs in out.values():
        subs.sort(key=lambda x: int(x["k"].rsplit("-", 1)[1]))
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)
    print(f"Subtasks: {sum(map(len, out.values()))} under {len(out)} of {len(keys)} bugs -> {OUT}")


if __name__ == "__main__":
    main()
