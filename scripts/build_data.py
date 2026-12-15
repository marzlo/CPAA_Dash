import openpyxl, re, json, csv, os, datetime as _dt

# In the GitHub Actions pipeline, fetch_jira.py writes this CSV (same column shape as a
# manual Jira CSV export) right before this script runs. Override with JIRA_CSV_PATH if needed.
SRC = os.environ.get("JIRA_CSV_PATH", "jira_export.csv")

# Support both the .xlsx export (openpyxl) and the raw Jira .csv export (csv module),
# normalising both into the same header/data shape so the rest of the script is unchanged.
if SRC.lower().endswith(".csv"):
    with open(SRC, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    header = rows[0]
    data = [tuple((cell if cell != "" else None) for cell in row) for row in rows[1:]]
else:
    wb = openpyxl.load_workbook(SRC, data_only=True)
    sheet_name = next((s for s in wb.sheetnames if s.startswith("CPAA_general_ticket")), wb.sheetnames[0])
    ws = wb[sheet_name]
    rows = list(ws.iter_rows(values_only=True))
    header = rows[0]
    data = rows[1:]

def read_jira_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    if not rows:
        return None, []
    return rows[0], [tuple((cell if cell != "" else None) for cell in row) for row in rows[1:]]


def align_to_main(hdr, rows_):
    """Re-orders another export's rows onto the main header's columns.

    Every IDX_* below is resolved against the main export's header, so a second CSV has
    to be laid out the same way before those indices mean anything on it. Columns the
    other export does not have come through as None rather than shifting everything
    along. Repeated names (Jira writes Labels, Labels_1, ... and sometimes several bare
    "Labels") are matched occurrence by occurrence, not collapsed to the last one.
    """
    seen, idx = {}, []
    for h in header:
        n = seen.get(h, 0)
        seen[h] = n + 1
        hits = [i for i, x in enumerate(hdr) if x == h]
        idx.append(hits[n] if n < len(hits) else None)
    return [tuple(r[i] if i is not None and i < len(r) else None for i in idx) for r in rows_]


# Resolve column positions by header name (Jira's export column order/count shifts
# between exports as fields get added, so never hardcode positional indices).
IDX_TYPE = header.index("Issue Type")
IDX_KEY = header.index("Issue key")
IDX_SUMMARY = header.index("Summary")
IDX_STATUS = header.index("Status")
IDX_ASSIGNEE = header.index("Assignee") if "Assignee" in header else None
IDX_SEVERITY = header.index("Custom field (Severity)") if "Custom field (Severity)" in header else None
IDX_PRIORITY = header.index("Priority") if "Priority" in header else None
IDX_CREATED = header.index("Created") if "Created" in header else None
# Root Cause Analysis is a free-text field, so the only thing that can be read off it
# reliably is whether somebody wrote in it. Absent from older CSV exports, hence the
# None guard — a build from a pre-2026-10 export simply reports "unknown" rather than
# claiming every bug is missing its analysis.
IDX_RCA = (header.index("Custom field (Root Cause Analysis)")
           if "Custom field (Root Cause Analysis)" in header else None)
# Jira's Due date (YYYY-MM-DD). Absent from exports made before 2026-11-26 and from
# manual CSV exports without the column, hence the None guard: no column means no
# deadline shown, never a guessed one.
IDX_DUE = header.index("Due date") if "Due date" in header else None
# Jira issue links, as fetch_jira.py writes them (a JSON list in one cell). Only the
# linked keys and their status are kept on bug records — the Pretest summary looks for NR1LB tickets
# (Harman's board) a bug is tied to.
IDX_LINKS = header.index("Linked Issues") if "Linked Issues" in header else None


def linked_keys(row):
    if IDX_LINKS is None or IDX_LINKS >= len(row) or not row[IDX_LINKS]:
        return []
    try:
        parsed = json.loads(row[IDX_LINKS])
    except (ValueError, TypeError):
        return []
    if not isinstance(parsed, list):
        return []
    # "r" is the relation as seen from this ticket ("is blocked by", "relates to", ...);
    # the Bug board groups Blocked cards by the NR1LB ticket they are blocked by.
    return [{"k": x["key"], "s": x.get("status") or "", "r": x.get("rel") or "",
             "t": (x.get("summary") or "")[:90]}
            for x in parsed if isinstance(x, dict) and x.get("key")]
LABEL_COLS = [i for i, h in enumerate(header) if h == "Labels" or (isinstance(h, str) and h.startswith("Labels_"))]

# Normalise the "Created" cell to an ISO date string regardless of source: the CSV path
# (fetch_jira.py, live pipeline) gives an ISO datetime string straight from the Jira API;
# the manual .xlsx export path gives an openpyxl-parsed datetime/date object.
def created_iso(v):
    if isinstance(v, (_dt.datetime, _dt.date)):
        return v.isoformat()
    return v or None


def due_iso(v):
    """Due date as YYYY-MM-DD, or None. Accepts the API's string or an openpyxl date."""
    if v is None or v == "":
        return None
    if isinstance(v, (_dt.datetime, _dt.date)):
        return v.strftime("%Y-%m-%d")
    s = str(v).strip()[:10]
    return s if len(s) == 10 and s[4] == "-" and s[7] == "-" else None

# Assignee -> team/org mapping, sourced from the cpaa-dashboard skill's TEAM_MAP
# (build_all_swe.py). Anyone not in here falls under "Unknown" and should be
# flagged to the user rather than silently guessed.
TEAM_MAP = {
    '孙文奇': 'TS_FW', '孙琦': 'TS_CPAA', 'zhaoyuchen': 'TS_FW', 'Unassigned': 'Unassigned',
    'JesseCHHuang(黃昭華)': 'MDT_System', 'KVVD Subrahmanyam': 'MDI_System',
    'FrankYHYang(楊宇翔)': 'MDT_System', 'LeyoYYLin(林沅佑)': 'MDT_PM',
    'SHANE YEH': 'MDT_App', 'Sudha M': 'MDI_System', 'Santoshkumar Hiremath': 'MDI_System',
    'VincentWang(王志玄)': 'MDT_App', 'CCCJHuang(黃清俊)': 'MDT_System',
    'BrianYang': 'MDT_App', 'DeanDYJiang(江定遠)': 'MDT_System',
    'StanleyKCWu(吳冠麒)': 'MDT_App', 'yitong.xu_b': 'TS_CPAA',
    'Sithala Kalyan Kumar': 'MDI_System', '姜馨雨': 'TS_CPAA',
    'RayYCHsieh(謝逸群)': 'MDT_App', 'Justin Chen': 'MDT_App',
    'Weili Chou(周洧立)': 'MDT_System',
    'jinzhe.wang': 'TS_FW', 'ShawnHHLee(李湘豪)': 'MDT_System', 'JohnnyHJ Lin': 'MDT_App',
    'yu_yong': 'TS_CPAA', '于泳': 'TS_CPAA',
    # Added per user confirmation (2026-08-21)
    'HuanYangLin(林奐揚)': 'MDT_System', 'Samarsinh': 'MDI_System',
    'StevenSCChang(張舜喬)': 'MDT_App', '何明轩': 'TS_CPAA', '刘显鹤': 'TS_FW',
    '唐竞远': 'TS_CPAA', '孟庆奎': 'TS_CPAA', '张立双(ZhangLishuang)': 'TS_CPAA',
    '杜鸿运': 'TS_CPAA', '王锦喆': 'TS_FW', '辛颖': 'TS_CPAA',
    'Subramanya N S': 'MDI_System', 'StevenSFYang': 'MDT_PM',
    'NikKMLiu': 'MDT_App', 'EricYou(游超雲)': 'MDT_System',
    'StevenJSHsu(許智舜)': 'MDT_System', '商玉函': 'TS_CPAA',
    'TS-赵洪': 'TS_FW',
    'JerryCCChen(陳璟錞)': 'MDT_PM',
    '杨百全': 'TS_CPAA',
    # Added per user confirmation (2026-09-01)
    'Shaik Mohammed Arif': 'MDI_System',
    # Added per user confirmation (2026-09-07) — aliases for people already
    # in TEAM_MAP under a different display-name format (e.g. 'SHANE YEH' vs
    # 'ShanehhYeh', 'Justin Chen' vs 'JustinCCChen')
    'ShanehhYeh': 'MDT_App',
    'BrianZYYang': 'MDT_App',
    'Anis Parveen Mohammed': 'MDI_System',
    'JustinCCChen': 'MDT_App',
    # Added per user confirmation (2026-09-17). MDT_Sys_QA is a new team code;
    # it also has to exist in gen_dashboard.py's TEAM_ORDER / TEAM_COLORS or the
    # dashboard silently drops the column.
    'GavinSYChou': 'MDT_App',
    'RebeccaYFChang(張語棻)': 'MDT_Sys_QA',

    # Added per user confirmation (2026-10-01). 'VincentWang(王志玄)' above is an older
    # spelling of this same person that no ticket uses any more; it was corrected to
    # MDT_App too, so whichever spelling an export carries lands in the same team.
    'VincentCHWang(王志玄)': 'MDT_App',
    'WennyWYLi': 'MDT_App',

    # Same people as two entries above, under the spelling Jira exports (the existing
    # ones carry a space / the Chinese name, so they never matched and the tickets fell
    # into Unknown). Team unchanged — this only fixes the string.
    'JohnnyHJLin': 'MDT_App',       # cf. 'JohnnyHJ Lin'
    'StanleyKCWu': 'MDT_App',       # cf. 'StanleyKCWu(吳冠麒)'

    # Added per user confirmation (2026-10-01), clearing the rest of the Unknown bucket.
    # Kai was given as "MDT_QA"; confirmed with the user as the existing MDT_Sys_QA
    # rather than a second QA team, so the chart keeps one QA column.
    'JeffCYTsai(蔡震諺)': 'MDT_App',
    'AKSHAY HEGDE': 'MDI_System',
    '王杨阳': 'TS_CPAA',
    'JosephWDLee': 'MDT_PM',
    'KaiYKHuang(黃鈺凱)': 'MDT_Sys_QA',
    'sivaramkrishna': 'MDI_System',

    # Added per user confirmation (2026-10-13). The bare-ASCII spelling is listed
    # alongside it up front, because several people in this map had to be added twice
    # after an export turned up without the Chinese name and dropped them into Unknown.
    'AndreaHuang(黃麗蓉)': 'MDT_System',
    'AndreaHuang': 'MDT_System',

    # Added per user confirmation (2026-10-29).
    'Srikant Lal Khatri': 'MDI_System',

    # Corrected per user confirmation (2026-11-09): filed as MDT_App since 2026-10-01,
    # actually MDI_System. Listed here rather than up in the 10-01 block so the change
    # of team is visible as a change.
    'K M MOHAMMED HUSSAIN': 'MDI_System',

    # Added per user confirmation (2026-11-13): both had been falling into Unknown.
    # Jira writes the first in traditional characters, unlike the TS_CPAA names around
    # it, which is why no earlier spelling matched.
    '林嘉漳': 'TS_CPAA',
    'Hemalatha': 'MDI_System',
    'CraigJXFu(傅嘉祥)': 'MDT_System',
    # Added per user confirmation (2026-11-26): shown as Unknown on the Pretest tab's
    # grouped bug view.
    'Afzal Amanullah': 'MDI_System',
    'Hemanth Rag S': 'MDI_System',
    # Added per user confirmation (2026-12-01).
    '陈璐瑶': 'TS_CPAA',
    # Added per user confirmation (2026-12-09).
    '孙久峰': 'TS_CPAA',
}

# Per-assignee team corrections made from the dashboard itself and committed back to
# team_overrides.json, so a mis-filed assignee can be fixed without editing this file.
# Applied on top of TEAM_MAP, which stays the baked-in default.
try:
    with open("team_overrides.json", encoding="utf-8") as f:
        TEAM_OVERRIDES = json.load(f)
except FileNotFoundError:
    TEAM_OVERRIDES = {"updated_at": None, "updated_by": None, "teams": {}}

_TEAM_OVERRIDE_MAP = {k: v for k, v in (TEAM_OVERRIDES.get("teams") or {}).items() if v}
if _TEAM_OVERRIDE_MAP:
    print("Team overrides in effect:", len(_TEAM_OVERRIDE_MAP))

def team_of(assignee):
    return _TEAM_OVERRIDE_MAP.get(assignee) or TEAM_MAP.get(assignee, "Unknown")

DONE_STATUSES = {"Done"}  # statusCategory 'done'
# Jira statusCategory mapping (approx from status names seen)
NEW_STATUSES = {"To Do", "Blocked", "Reopen", "Need info"}
INDET_STATUSES = {"In Progress", "Ready for review", "Ready for integration"}
# "Non-issue" -> treat as done-ish (closed, won't fix) -> count as done for completion purposes? We'll bucket separately.

# Per user request: for Bug tickets only, "Ready for test", "Eng build" and
# "Monitoring" also count as completed — the fix exists by then, so the ticket is no
# longer work owed.
#
# "Ready for integration" was in this set until 2026-11-13 and is not any more (user
# request): the fix is written but not yet in a build anyone can test, so it is still
# work owed. It stays in INDET_STATUSES, where it now takes effect for bugs too, which
# means a bug sitting there counts as open everywhere — the Bug tab, the Stats tiles and
# the Pretest trend alike. The Pretest trend also paints it yellow next to "In Progress";
# that bucketing lives in gen_dashboard.py.
BUG_EXTRA_DONE_STATUSES = {"Ready for test", "Eng build", "Monitoring"}

def status_category(status, extra_done=None):
    if status in DONE_STATUSES:
        return "done"
    if status == "Non-issue":
        return "done"  # closed/resolved, excluded from "not completed"
    if extra_done and status in extra_done:
        return "done"
    if status in NEW_STATUSES:
        return "new"
    if status in INDET_STATUSES:
        return "indeterminate"
    return "new"

def labels_of(r):
    return sorted(set(r[i] for i in LABEL_COLS if r[i]))

def classify_feature(summary):
    s = (summary or "").strip()
    if re.match(r'^ipod', s, re.I):
        return "iPod"
    if re.match(r'^cp\b', s, re.I) or s.upper().startswith("CP["):
        return "CarPlay"
    if re.match(r'^aa\b', s, re.I) or s.upper().startswith("AA["):
        return "Android Auto"
    return "Other"

def classify_feature_bug(summary):
    s = summary or ""
    if re.search(r'ipod', s, re.I):
        return "iPod"
    if re.search(r'android[\s\-]?auto', s, re.I) or re.search(r'\bAA\b', s):
        return "Android Auto"
    if re.search(r'carplay', s, re.I) or re.search(r'\bCP\b', s):
        return "CarPlay"
    return "Other"

def label_bucket(has_r2, has_r3, has_cpaa0830):
    if has_r2:
        return "ASW-R2"
    if has_cpaa0830:
        return "CPAA0830"
    if has_r3:
        return "ASW-R3 (不含CPAA 0830)"
    return "三者皆無"

# --- CarPlay / Android Auto / iPod sub-feature taxonomy (per cpaa-feature-taxonomy skill) ---
# Best-effort keyword classification against the fixed sub-feature list. Tickets that don't
# clearly match any sub-feature are left as None ("未分類") rather than force-guessed.
_GROUP_PREFIX = {"CarPlay": "CarPlay", "Android Auto": "Android Auto", "iPod": "IPod"}

def classify_subfeature(feature, summary):
    g = _GROUP_PREFIX.get(feature)
    if g is None:
        return None
    sl = (summary or "").lower()

    def has(*words):
        return any(w in sl for w in words)

    # --- Manually confirmed classifications (user-specified, 2026-08-21) ---
    if has("keymasterwrapper"):
        return f"{g}_Pre-certification"
    if has("dr algorithm", "gnss requirement"):
        return f"{g}_Navigation"
    if has("pascd location"):
        return f"{g}_Interaction with Local Reverse Gear"
    if has("power interaction", "power shutdown", "power str"):
        return f"{g}_Power"
    if has("hardware and software version api"):
        return f"{g}_Other"
    if has("reconnection logic architecture"):
        return f"{g}_Wireless Disconnect/Reconnect"
    if has("pre-certification"):
        return f"{g}_Pre-certification"

    if has("reverse gear", "avm reverse"):
        return f"{g}_Interaction with Local Reverse Gear"
    if has("instrument cluster"):
        return f"{g}_Instrument Cluster Display"
    if has("local media display", "launcher display", "widget"):
        return f"{g}_Local Media Display"
    if has("device switching", "device management", "favorite device"):
        return f"{g}_Device Switching"
    if has("siri", "esiri"):
        return f"{g}_Enhance Siri" if "enhance" in sl else f"{g}_Classic Siri"
    if has("hardkey", "hard key", "rotary knob", "steering wheel", "screen-off button"):
        return f"{g}_Hardkey"
    if feature == "Android Auto" and has(" vr ", "vr)", "(vr", "voice recognition"):
        return f"{g}_VR"
    if has("navigation metadata", "navigation"):
        return f"{g}_Navigation"
    if has("phone", "call", "facetime") and "audio" not in sl:
        if has("facetime"):
            return f"{g}_FaceTime"
        return f"{g}_Phone"
    if has("music") and "audio" not in sl:
        return f"{g}_Music"
    if has("wireless", "wifi", "wi-fi", "oob", "bluetooth", "hci", "pairing"):
        if has("disconnect", "reconnect", "reconnection"):
            return f"{g}_Wireless Disconnect/Reconnect"
        return f"{g}_Wireless Connection"
    if has("wired"):
        if has("disconnect", "reconnect"):
            return f"{g}_Wired Disconnect/Reconnect"
        return f"{g}_Wired Connection"
    if has("video", "display", "screensaver"):
        return f"{g}_Display"
    if has("audio", "ecnr", "aaudio", "】-【fm】"):
        return f"{g}_Interaction with Local Audio Source"
    if feature == "iPod":
        if has("media library", "jump list", "media display", "media function"):
            return f"{g}_Media Display"
        if has("playback"):
            return f"{g}_Playback Control"
    return None

records = []
for r in data:
    summary = r[IDX_SUMMARY] or ""
    swe = None
    if "SWE2" in summary:
        swe = "SWE2"
    elif "SWE3" in summary:
        swe = "SWE3"
    elif "SWE5" in summary:
        swe = "SWE5"
    else:
        continue
    labels = labels_of(r)
    status = r[IDX_STATUS]
    cat = status_category(status)
    assignee = (r[IDX_ASSIGNEE] if IDX_ASSIGNEE is not None else None) or "Unassigned"
    rec = {
        "key": r[IDX_KEY],
        "summary": summary,
        "status": status,
        "statusCategory": cat,
        "labels": labels,
        "swe": swe,
        "feature": classify_feature(summary),
        "done": cat == "done",
        "hasR2": "ASW-R2" in labels,
        "hasR3": "ASW-R3" in labels,
        "hasCPAA0830": "CPAA_0830" in labels,
        "assignee": assignee,
        "team": team_of(assignee),
        "created": created_iso(r[IDX_CREATED]) if IDX_CREATED is not None else None,
        "due": due_iso(r[IDX_DUE]) if IDX_DUE is not None else None,
    }
    rec["labelBucket"] = label_bucket(rec["hasR2"], rec["hasR3"], rec["hasCPAA0830"])
    rec["subFeature"] = classify_subfeature(rec["feature"], summary) or "未分類"
    records.append(rec)

print("Total SWE2+SWE3+SWE5:", len(records))
swe2 = [r for r in records if r["swe"] == "SWE2"]
swe3 = [r for r in records if r["swe"] == "SWE3"]
swe5 = [r for r in records if r["swe"] == "SWE5"]
print("SWE2:", len(swe2), "done:", sum(r["done"] for r in swe2))
print("SWE3:", len(swe3), "done:", sum(r["done"] for r in swe3))
print("SWE5:", len(swe5), "done:", sum(r["done"] for r in swe5))
print("ASW-R2:", sum(r["hasR2"] for r in records))
print("ASW-R3:", sum(r["hasR3"] for r in records))
not_done_no_labels = [r for r in records if not r["done"] and not r["hasR2"] and not r["hasR3"]]
print("Not done & missing both labels:", len(not_done_no_labels))

not_done = [r for r in records if not r["done"]]
bucket_counts = {}
for r in not_done:
    bucket_counts[r["labelBucket"]] = bucket_counts.get(r["labelBucket"], 0) + 1
print("Not-done label buckets:", bucket_counts)

subfeature_counts = {}
for r in not_done:
    subfeature_counts[r["subFeature"]] = subfeature_counts.get(r["subFeature"], 0) + 1
print("Not-done sub-feature counts:", dict(sorted(subfeature_counts.items(), key=lambda x: -x[1])))
uncat = [r for r in not_done if r["subFeature"] == "未分類"]
print(f"Not-done 未分類 (no sub-feature match, {len(uncat)} tickets):")
for r in uncat:
    print("  ", r["key"], "|", r["swe"], "|", r["feature"], "|", r["summary"][:90])

feat_counts = {}
for r in records:
    feat_counts[r["feature"]] = feat_counts.get(r["feature"], 0) + 1
print("Feature counts:", feat_counts)

team_counts = {}
for r in not_done:
    team_counts[r["team"]] = team_counts.get(r["team"], 0) + 1
print("Not-done team counts:", dict(sorted(team_counts.items(), key=lambda x: -x[1])))
unknown_assignees = sorted(set(r["assignee"] for r in not_done if r["team"] == "Unknown"))
if unknown_assignees:
    print(f"Assignees with NO team mapping ({len(unknown_assignees)}), flagged as 'Unknown':")
    for a in unknown_assignees:
        print("  ", a)

# --- Bug tickets (Issue Type = Bug) ---
bug_records = []
for r in data:
    if r[IDX_TYPE] != "Bug":
        continue
    summary = r[IDX_SUMMARY] or ""
    labels = labels_of(r)
    status = r[IDX_STATUS]
    cat = status_category(status, extra_done=BUG_EXTRA_DONE_STATUSES)
    assignee = (r[IDX_ASSIGNEE] if IDX_ASSIGNEE is not None else None) or "Unassigned"
    severity = (r[IDX_SEVERITY] if IDX_SEVERITY is not None else None) or "未標示"
    priority = (r[IDX_PRIORITY] if IDX_PRIORITY is not None else None) or "未標示"
    rec = {
        "key": r[IDX_KEY],
        "summary": summary,
        "status": status,
        "statusCategory": cat,
        "labels": labels,
        "feature": classify_feature_bug(summary),
        "done": cat == "done",
        "hasR2": "ASW-R2" in labels,
        "hasR3": "ASW-R3" in labels,
        "hasCPAA0830": "CPAA_0830" in labels,
        "assignee": assignee,
        "team": team_of(assignee),
        "severity": severity,
        "priority": priority,
        "created": created_iso(r[IDX_CREATED]) if IDX_CREATED is not None else None,
        "due": due_iso(r[IDX_DUE]) if IDX_DUE is not None else None,
        # True / False when the column exists, None when the export predates it.
        "hasRca": (bool((r[IDX_RCA] or "").strip()) if IDX_RCA is not None else None),
        "lk": linked_keys(r),
    }
    rec["labelBucket"] = label_bucket(rec["hasR2"], rec["hasR3"], rec["hasCPAA0830"])
    rec["subFeature"] = classify_subfeature(rec["feature"], summary) or "未分類"
    bug_records.append(rec)

print("\nTotal Bug tickets:", len(bug_records))
print("Bug done:", sum(r["done"] for r in bug_records))
bug_priority_counts = {}
for r in bug_records:
    bug_priority_counts[r["priority"]] = bug_priority_counts.get(r["priority"], 0) + 1
print("Bug priority counts (all):", bug_priority_counts)
bug_not_done = [r for r in bug_records if not r["done"]]
bug_bucket_counts = {}
for r in bug_not_done:
    bug_bucket_counts[r["labelBucket"]] = bug_bucket_counts.get(r["labelBucket"], 0) + 1
print("Bug not-done label buckets:", bug_bucket_counts)
bug_feat_counts = {}
for r in bug_records:
    bug_feat_counts[r["feature"]] = bug_feat_counts.get(r["feature"], 0) + 1
print("Bug feature counts:", bug_feat_counts)

bug_team_counts = {}
for r in bug_not_done:
    bug_team_counts[r["team"]] = bug_team_counts.get(r["team"], 0) + 1
print("Bug not-done team counts:", dict(sorted(bug_team_counts.items(), key=lambda x: -x[1])))

bug_severity_counts = {}
for r in bug_records:
    bug_severity_counts[r["severity"]] = bug_severity_counts.get(r["severity"], 0) + 1
print("Bug severity counts (all):", dict(sorted(bug_severity_counts.items(), key=lambda x: -x[1])))
bug_unknown_assignees = sorted(set(r["assignee"] for r in bug_not_done if r["team"] == "Unknown"))
if bug_unknown_assignees:
    print(f"Bug assignees with NO team mapping ({len(bug_unknown_assignees)}), flagged as 'Unknown':")
    for a in bug_unknown_assignees:
        print("  ", a)


# --- Audio tickets (summary mentions "audio", any Issue Type) ---
def audio_group(summary, issue_type):
    if issue_type == "Bug":
        return "Bug"
    for tag in ("SWE2", "SWE3", "SWE5"):
        if tag in summary:
            return tag
    if "SWE1" in summary:
        return "SWE1"  # excluded below; not part of the tracked Audio breakdown
    return "Other"

# Assignees who work exclusively on audio -- include ALL of their tickets in the
# Audio tab even when the summary text itself doesn't contain "audio".
AUDIO_ASSIGNEES = {"KVVD Subrahmanyam", "Subramanya N S"}

# Tickets manually confirmed by the user as audio-related even though the summary
# text doesn't contain "audio" and the assignee isn't an audio-only assignee.
AUDIO_EXTRA_KEYS = {"NR1LT-3385"}

# A ticket that has been given an audio category is one somebody has already called an
# audio issue, so it stays in the Audio set whoever it is assigned to. Without this the
# set is quietly defined by the assignee: NR1LT-6842 ("[CPAA][BT][APQM]Overall
# Transmission Latency") has no "audio" in its summary and vanished from the tab — and
# from its own category on the Stats card — the moment it moved off an audio-only
# assignee, which looks like data loss rather than a rule doing its job.
AUDIO_CATS_SRC = os.environ.get("AUDIO_CATS_PATH", "audio_categories.json")
try:
    with open(AUDIO_CATS_SRC, encoding="utf-8") as f:
        _classified = {k for k, v in ((json.load(f) or {}).get("cats") or {}).items() if v}
    AUDIO_EXTRA_KEYS |= _classified
    print(f"\nAudio: {len(_classified)} classified ticket(s) pinned into the Audio set from {AUDIO_CATS_SRC}")
except (OSError, ValueError) as exc:
    print(f"\nAudio: could not read {AUDIO_CATS_SRC} ({exc}); classified tickets are NOT pinned this run")

# Audio bugs that live outside the dashboard's main Jira filter altogether — a different
# project (NR1LB). fetch_jira.py writes them to their own CSV, and they join the Audio tab
# WITHOUT joining bug_records: the Bug tab's counts, the trend and history.json are a
# continuous series over filter 12399, and they must not step because two tickets were
# adopted from another board.
AUDIO_EXTRA_SRC = os.environ.get("AUDIO_EXTRA_CSV_PATH", "audio_extra_export.csv")
# Their team cannot be read off the assignee map: these are Harman's as a party, whoever
# the NR1LB board happens to have assigned. A key with no entry here falls back to the
# assignee map and is reported below, so a silent "Unknown" is not how you find out.
AUDIO_EXTRA_TEAM = {"NR1LB-139": "Harman", "NR1LB-195": "Harman", "NR1LB-215": "Harman"}

try:
    x_header, x_rows = read_jira_csv(AUDIO_EXTRA_SRC)
    audio_extra_data = align_to_main(x_header, x_rows) if x_header else []
except FileNotFoundError:
    audio_extra_data = []
    print(f"\nNo {AUDIO_EXTRA_SRC} — no adopted Audio tickets this run")
if audio_extra_data:
    print(f"\nAdopted Audio tickets from {AUDIO_EXTRA_SRC}: {len(audio_extra_data)}")
    for r in audio_extra_data:
        tm = AUDIO_EXTRA_TEAM.get(r[IDX_KEY])
        print(f"   {r[IDX_KEY]}  {r[IDX_STATUS]}  team={tm or '(from assignee map)'}")
        if not tm:
            print(f"   WARNING: no team for {r[IDX_KEY]} in AUDIO_EXTRA_TEAM")

audio_records = []
for r, adopted in [(x, False) for x in data] + [(x, True) for x in audio_extra_data]:
    summary = r[IDX_SUMMARY] or ""
    assignee_name = (r[IDX_ASSIGNEE] if IDX_ASSIGNEE is not None else None) or "Unassigned"
    is_audio_summary = bool(re.search(r'audio', summary, re.I))
    is_audio_assignee = assignee_name in AUDIO_ASSIGNEES
    is_audio_extra = adopted or r[IDX_KEY] in AUDIO_EXTRA_KEYS
    if not is_audio_summary and not is_audio_assignee and not is_audio_extra:
        continue
    labels = labels_of(r)
    group = audio_group(summary, r[IDX_TYPE])
    if group == "SWE1":
        continue
    has_high_pri_dep = any("HighPriDep" in l for l in labels)
    # HighPriDep restriction applies only to the SWE2 group; SWE3/SWE5/Bug/others are unrestricted.
    if group == "SWE2" and not has_high_pri_dep:
        continue
    status = r[IDX_STATUS]
    cat = status_category(status)
    rec = {
        "key": r[IDX_KEY],
        "summary": summary,
        "issueType": r[IDX_TYPE],
        "status": status,
        "statusCategory": cat,
        "labels": labels,
        "group": group,
        "assignee": assignee_name,
        # Carried here rather than looked up in bug_records at render time: an adopted
        # ticket is not in bug_records at all, and for everything else these are the same
        # two values that loop computes, from the same assignee and the same column.
        "team": AUDIO_EXTRA_TEAM.get(r[IDX_KEY]) or team_of(assignee_name),
        "priority": (r[IDX_PRIORITY] if IDX_PRIORITY is not None else None) or "未標示",
        "created": created_iso(r[IDX_CREATED]) if IDX_CREATED is not None else None,
        "adopted": adopted,
        "done": cat == "done",
        "hasR2": "ASW-R2" in labels,
        "hasR3": "ASW-R3" in labels,
        "hasCPAA0830": "CPAA_0830" in labels,
    }
    rec["labelBucket"] = label_bucket(rec["hasR2"], rec["hasR3"], rec["hasCPAA0830"])
    audio_records.append(rec)

print("\nTotal Audio tickets:", len(audio_records))
print("Audio done:", sum(r["done"] for r in audio_records))
audio_group_counts = {}
for r in audio_records:
    audio_group_counts[r["group"]] = audio_group_counts.get(r["group"], 0) + 1
print("Audio group counts:", audio_group_counts)

# --- Pretest tickets (Bug tickets whose title mentions PCTS or Facet) ---
pretest_records = []
for r in bug_records:
    s_lower = r["summary"].lower()
    has_facet = "facet" in s_lower
    has_pcts = "pcts" in s_lower
    if not has_facet and not has_pcts:
        continue
    rec = dict(r)
    rec["pretestGroup"] = "CP (Facet)" if has_facet else "AA (PCTS)"
    pretest_records.append(rec)

print("\nTotal Pretest tickets:", len(pretest_records))
pretest_group_counts = {}
for r in pretest_records:
    pretest_group_counts[r["pretestGroup"]] = pretest_group_counts.get(r["pretestGroup"], 0) + 1
print("Pretest group counts:", pretest_group_counts)

# --- Watchlist (a second Jira filter, compared against the Bug list in the browser) ---
# These are the STLA / customer-facing tickets we own, kept in their own saved filter.
# They are NOT part of the Bug list: the point is to ask "has ThunderSoft already got a
# ticket for this?", so both sides have to stay separate and be matched, not merged.
# The file is optional — without it the Compare tab simply says there is nothing to
# compare, and every other tab is unaffected.
WATCH_SRC = os.environ.get("WATCH_CSV_PATH", "watch_export.csv")

watch_records = []
try:
    w_header, w_data = read_jira_csv(WATCH_SRC)
except FileNotFoundError:
    w_header, w_data = None, []
    print(f"\nNo {WATCH_SRC} — skipping the watchlist (Compare tab will be empty)")

if w_header:
    W_KEY = w_header.index("Issue key")
    W_SUMMARY = w_header.index("Summary")
    W_STATUS = w_header.index("Status")
    W_TYPE = w_header.index("Issue Type")
    W_ASSIGNEE = w_header.index("Assignee") if "Assignee" in w_header else None
    W_PRIORITY = w_header.index("Priority") if "Priority" in w_header else None
    W_SEVERITY = w_header.index("Custom field (Severity)") if "Custom field (Severity)" in w_header else None
    W_CREATED = w_header.index("Created") if "Created" in w_header else None
    W_LINKS = w_header.index("Linked Issues") if "Linked Issues" in w_header else None
    W_LABEL_COLS = [i for i, h in enumerate(w_header) if h == "Labels" or (isinstance(h, str) and h.startswith("Labels_"))]

    def links_of(row):
        # Absent for a CSV produced before fetch_jira.py learned to export links, and
        # for a hand-made export — treat both as "no links recorded" rather than failing
        # the whole build.
        if W_LINKS is None or W_LINKS >= len(row) or not row[W_LINKS]:
            return []
        try:
            parsed = json.loads(row[W_LINKS])
        except (ValueError, TypeError):
            return []
        return parsed if isinstance(parsed, list) else []

    for r in w_data:
        summary = r[W_SUMMARY] or ""
        labels = [r[i] for i in W_LABEL_COLS if i < len(r) and r[i]]
        status = r[W_STATUS]
        # Scored against the Bug list, so it is classified by exactly the same rules —
        # otherwise a CarPlay ticket on one side could never match a CarPlay ticket on
        # the other.
        cat = status_category(status, extra_done=BUG_EXTRA_DONE_STATUSES)
        feature = classify_feature_bug(summary)
        watch_records.append({
            "key": r[W_KEY],
            "summary": summary,
            "issueType": r[W_TYPE],
            "status": status,
            "statusCategory": cat,
            "done": cat == "done",
            "labels": labels,
            "feature": feature,
            "subFeature": classify_subfeature(feature, summary) or "未分類",
            "assignee": (r[W_ASSIGNEE] if W_ASSIGNEE is not None else None) or "Unassigned",
            "priority": (r[W_PRIORITY] if W_PRIORITY is not None else None) or "未標示",
            "severity": (r[W_SEVERITY] if W_SEVERITY is not None else None) or "未標示",
            "created": created_iso(r[W_CREATED]) if W_CREATED is not None else None,
            "links": links_of(r),
        })
    print("\nTotal watchlist tickets:", len(watch_records))
    print("Watchlist with linked work items:", sum(1 for r in watch_records if r["links"]))
    w_feat = {}
    for r in watch_records:
        w_feat[r["feature"]] = w_feat.get(r["feature"], 0) + 1
    print("Watchlist feature counts:", w_feat)

# --- SWE3 candidate pool -----------------------------------------------------------
# Searched in the browser when a SWE2 ticket on the Traceability tab has no SWE3 linked
# to it. Only the four fields the search and the suggestion row need are carried: this
# pool is ~2000 rows and every byte is baked into dashboard.html for every visitor.
SWE3_SRC = os.environ.get("SWE3_CSV_PATH", "swe3_export.csv")

swe3_pool = []
try:
    s_header, s_data = read_jira_csv(SWE3_SRC)
except FileNotFoundError:
    s_header, s_data = None, []
    print(f"\nNo {SWE3_SRC} — the Traceability tab will show no SWE3 suggestions")

if s_header:
    S_KEY = s_header.index("Issue key")
    S_SUMMARY = s_header.index("Summary")
    S_STATUS = s_header.index("Status")
    S_ASSIGNEE = s_header.index("Assignee") if "Assignee" in s_header else None
    for r in s_data:
        status = r[S_STATUS]
        swe3_pool.append({
            "k": r[S_KEY],
            "t": r[S_SUMMARY] or "",
            "st": status,
            "c": status_category(status),
            "a": (r[S_ASSIGNEE] if S_ASSIGNEE is not None else None) or "",
        })
    print("\nSWE3 candidate pool:", len(swe3_pool))

# --- Q&A clarification tickets (a fourth saved filter) ------------------------------
# ThunderSoft raises these to ask us to clarify a requirement, so they are questions
# waiting on an answer rather than defects: what matters is which source document the
# question came from and how long it has been sitting. Their Jira status barely moves
# (almost everything stays "To Do" until the whole batch is closed), so the dashboard
# carries the dates and lets the browser compute the waiting time live — a figure baked
# in at build time would be wrong by the time anybody looked at it.
QNA_SRC = os.environ.get("QNA_CSV_PATH", "qna_export.csv")

# "[Q&A][CFTS044]Clarify ..." -> source "CFTS044", question "Clarify ...". The spacing
# around the tags is inconsistent across reporters, hence the tolerant pattern; anything
# that does not match keeps its full summary and lands under "Other" rather than being
# dropped.
QNA_TITLE_RE = re.compile(r"^\s*\[\s*Q\s*&\s*A\s*\]\s*\[([^\]]+)\]\s*(.*)$", re.I)

qna_records = []
try:
    q_header, q_data = read_jira_csv(QNA_SRC)
except FileNotFoundError:
    q_header, q_data = None, []
    print(f"\nNo {QNA_SRC} — skipping the Q&A tab")

if q_header:
    Q_KEY = q_header.index("Issue key")
    Q_SUMMARY = q_header.index("Summary")
    Q_STATUS = q_header.index("Status")
    Q_TYPE = q_header.index("Issue Type")
    Q_ASSIGNEE = q_header.index("Assignee") if "Assignee" in q_header else None
    Q_REPORTER = q_header.index("Reporter") if "Reporter" in q_header else None
    Q_CREATED = q_header.index("Created") if "Created" in q_header else None
    Q_UPDATED = q_header.index("Updated") if "Updated" in q_header else None

    def _cell(row, idx):
        return (row[idx] if idx is not None and idx < len(row) else None) or ""

    for r in q_data:
        summary = r[Q_SUMMARY] or ""
        m = QNA_TITLE_RE.match(summary)
        source = (m.group(1).strip() if m else "") or "Other"
        question = (m.group(2).strip() if m else summary).strip() or summary
        status = r[Q_STATUS]
        qna_records.append({
            "key": r[Q_KEY],
            "summary": summary,
            "question": question,
            "source": source,
            "issueType": r[Q_TYPE],
            "status": status,
            "cat": status_category(status),
            "assignee": _cell(r, Q_ASSIGNEE) or "Unassigned",
            "reporter": _cell(r, Q_REPORTER),
            "created": created_iso(_cell(r, Q_CREATED) or None),
            "updated": created_iso(_cell(r, Q_UPDATED) or None),
        })

    print("\nTotal Q&A questions:", len(qna_records))
    qna_source_counts = {}
    for r in qna_records:
        qna_source_counts[r["source"]] = qna_source_counts.get(r["source"], 0) + 1
    print("Q&A by source document:", dict(sorted(qna_source_counts.items(), key=lambda x: -x[1])))

with open("dashboard_data.json", "w", encoding="utf-8") as f:
    json.dump({"tickets": records, "bugs": bug_records, "audio": audio_records,
               "pretest": pretest_records, "watch": watch_records, "swe3": swe3_pool,
               "qna": qna_records,
               "team_overrides": TEAM_OVERRIDES},
              f, ensure_ascii=False, indent=1)
print("\nWrote dashboard_data.json")
