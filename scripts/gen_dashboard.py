import json
from datetime import datetime

with open("dashboard_data.json", encoding="utf-8") as f:
    DATA = json.load(f)

try:
    with open("history.json", encoding="utf-8") as f:
        HISTORY = json.load(f)
except FileNotFoundError:
    HISTORY = {}

DATA["history"] = HISTORY

try:
    with open("overview_notes.json", encoding="utf-8") as f:
        OVERVIEW_NOTES = json.load(f)
except FileNotFoundError:
    OVERVIEW_NOTES = {
        "updated_at": None,
        "updated_by": None,
        "development_status": "",
        "certification_status": "",
        # "risk" holds the external risks (Harman, STLA, suppliers); "risk_internal"
        # was added later for risks owned inside MDT, so an older notes file without
        # it simply renders that column empty.
        "risk": "",
        "risk_internal": "",
    }

DATA["overview_notes"] = OVERVIEW_NOTES

# Free-text notes for the Audio tab, edited in the browser and committed back to
# audio_notes.json by the same token/flow the overview notes use. Optional: without
# the file the tab just shows an empty, still-editable box.
try:
    with open("audio_notes.json", encoding="utf-8") as f:
        AUDIO_NOTES = json.load(f)
except FileNotFoundError:
    AUDIO_NOTES = {"updated_at": None, "updated_by": None, "body": ""}

DATA["audio_notes"] = AUDIO_NOTES

try:
    with open("bug_notes.json", encoding="utf-8") as f:
        BUG_NOTES = json.load(f)
except FileNotFoundError:
    BUG_NOTES = {"updated_at": None, "updated_by": None, "body": ""}

DATA["bug_notes"] = BUG_NOTES

# Free-text overview of the pretest bug situation, shown on the Pretest tab between
# the section breakdown and the lists. Same shape and editor as bug_notes.json.
try:
    with open("pretest_notes.json", encoding="utf-8") as f:
        PRETEST_NOTES = json.load(f)
except FileNotFoundError:
    PRETEST_NOTES = {"updated_at": None, "updated_by": None, "body": ""}

DATA["pretest_notes"] = PRETEST_NOTES

# Harman dependency tab: hand-edited fields (category, item, priority, target, impact) per
# NR1LB ticket, plus extra rows. The blocked-case counts are worked out on the page.
try:
    with open("harman_deps.json", encoding="utf-8") as f:
        DATA["harman_deps"] = json.load(f)
except FileNotFoundError:
    DATA["harman_deps"] = {"updated_at": None, "updated_by": None, "items": {}, "extra": []}

# What happened to that table over time (scripts/harman_history.py, daily workflow).
try:
    with open("harman_history.json", encoding="utf-8") as f:
        DATA["harman_history"] = json.load(f)
except FileNotFoundError:
    DATA["harman_history"] = {}

# The NR1LB tickets our bugs link to (scripts/fetch_nr1lb.py): status, title and Team.
# Team "PM team" means MD owns the next step on that Harman ticket.
try:
    with open("nr1lb.json", encoding="utf-8") as f:
        DATA["nr1lb"] = json.load(f)
except FileNotFoundError:
    DATA["nr1lb"] = {}

# The subtasks under each bug (scripts/fetch_subtasks.py), listed on the bug board cards.
try:
    with open("subtasks.json", encoding="utf-8") as f:
        DATA["subtasks"] = json.load(f)
except FileNotFoundError:
    DATA["subtasks"] = {}

# Flextech dependency tab: which tickets count as Flextech-related (besides bugs whose risk
# tag mentions Flextech), a short description and a free-text note per ticket.
try:
    with open("flextech_deps.json", encoding="utf-8") as f:
        DATA["flextech_deps"] = json.load(f)
except FileNotFoundError:
    DATA["flextech_deps"] = {"updated_at": None, "updated_by": None, "keys": [], "removed": [], "items": {}}

# The MD slide template (master + "Content Page" layout + one title-only slide), shipped
# inside the page so the browser can build a .pptx in the company format with no library.
import base64 as _b64, zipfile as _zf
try:
    _tpl = {}
    with _zf.ZipFile("templates/md_slide_template.pptx") as _z:
        for _n in _z.namelist():
            _d = _z.read(_n)
            if _n.endswith((".xml", ".rels")):
                _tpl[_n] = {"t": _d.decode("utf-8")}
            else:
                _tpl[_n] = {"b": _b64.b64encode(_d).decode("ascii")}
    DATA["md_pptx"] = _tpl
except FileNotFoundError:
    DATA["md_pptx"] = None

# Hand-written recovery plan per platform, shown on the Pretest tab's CP / AA analysis views.
for _pid in ("cp", "aa"):
    try:
        with open(f"pretest_plan_{_pid}.json", encoding="utf-8") as f:
            DATA[f"pretest_plan_{_pid}"] = json.load(f)
    except FileNotFoundError:
        DATA[f"pretest_plan_{_pid}"] = {"updated_at": None, "updated_by": None, "body": ""}

# Per-ticket comment threads for the Bug list, keyed by Jira key. Kept in their own
# file so the nightly rebuild can replace dashboard_data.json without touching
# anything a human wrote. Saved from the browser via the GitHub Contents API.
# A frozen scenario: the plan as it stood on the day somebody pressed "freeze", with
# its per-week numbers written out rather than recomputed. That is what makes it a
# baseline — changing the model later, or the sliders, cannot move it.
try:
    with open("forecast_baseline.json", encoding="utf-8") as f:
        FORECAST_BASELINE = json.load(f)
except FileNotFoundError:
    FORECAST_BASELINE = {"updated_at": None, "updated_by": None, "active": None, "archive": []}

DATA["forecast_baseline"] = FORECAST_BASELINE

try:
    with open("bug_comments.json", encoding="utf-8") as f:
        BUG_COMMENTS = json.load(f)
except FileNotFoundError:
    BUG_COMMENTS = {"updated_at": None, "updated_by": None, "comments": {}}

DATA["bug_comments"] = BUG_COMMENTS

# Hand-picked "look at these first" tickets for the Bug tab: a yellow Priority badge
# beside the Jira key, with the investigation order and reason in its tooltip.
try:
    with open("bug_flags.json", encoding="utf-8") as f:
        BUG_FLAGS = json.load(f)
except FileNotFoundError:
    BUG_FLAGS = {"updated_at": None, "updated_by": None, "flags": {}}

DATA["bug_flags"] = BUG_FLAGS

# Tickets someone marked as a risk from the Pretest bug board. Committed from the
# browser (GitHub Contents API) and re-read there at load; this copy is the first paint.
try:
    with open("bug_risks.json", encoding="utf-8") as f:
        DATA["bug_risks"] = json.load(f)
except FileNotFoundError:
    DATA["bug_risks"] = {"updated_at": None, "updated_by": None, "risks": {}}

# The Q&A tab's own state: a handling status per question plus its comment thread.
# Jira cannot carry the status (these tickets sit in "To Do" until a whole batch is
# closed), so this file is the authority on where each question actually stands.
try:
    with open("qna_notes.json", encoding="utf-8") as f:
        QNA_NOTES = json.load(f)
except FileNotFoundError:
    QNA_NOTES = {"updated_at": None, "updated_by": None, "status": {}, "comments": {}}

DATA["qna_notes"] = QNA_NOTES

# Vehicle Test tab: hand-written status of the AA / CP vehicle tests (summary, ticket
# links, check results), one file with zh + en text. Edit the JSON, push, and the
# rebuild picks it up.
try:
    with open("vehicle_test.json", encoding="utf-8") as f:
        DATA["vehicle_test"] = json.load(f)
except FileNotFoundError:
    DATA["vehicle_test"] = None

# Architecture Design tab: design_topics.json is the hand-written content (topics,
# diagrams as data, checklist, issue / test-case mapping); design_notes.json holds the
# ticks and conclusions saved from the page. The page re-reads both from the repo at load.
for _key, _path in (("design_topics", "design_topics.json"), ("design_notes", "design_notes.json")):
    try:
        with open(_path, encoding="utf-8") as f:
            DATA[_key] = json.load(f)
    except FileNotFoundError:
        DATA[_key] = None

# The Facets / PCTS test-case results, built from the two round workbooks by
# build_pretest.py. Optional: without it the Pretest tab shows only the Jira bug list,
# which is what it showed before this file existed.
try:
    with open("pretest_cases.json", encoding="utf-8") as f:
        PRETEST_CASES = json.load(f)
except FileNotFoundError:
    PRETEST_CASES = None

DATA["pretest_cases"] = PRETEST_CASES

# Jira's own comment threads (newest few per ticket), written by fetch_jira.py beside
# jira_export.csv. Only the Pretest bugs' threads are embedded — they are what the
# Pretest tab's grouped view shows, and every other ticket's would only weigh the page
# down. Optional: an older build without the file shows the view without Jira comments.
try:
    with open("jira_export_comments.json", encoding="utf-8") as f:
        _all_jira_comments = json.load(f)
except FileNotFoundError:
    _all_jira_comments = {}
_pt_keys = {r.get("key") for r in DATA.get("pretest") or []}
for _b in (PRETEST_CASES or {}).get("bugs") or []:
    _pt_keys.add(_b.get("key"))
# The Bug tab's board also lists every Highest-priority bug, so their threads come too.
_pt_keys |= {r.get("key") for r in DATA.get("bugs") or [] if r.get("priority") == "Highest"}
DATA["jira_comments"] = {k: v for k, v in _all_jira_comments.items() if k in _pt_keys}

# The Pretest bug board: date columns the team creates and which column each ticket was
# dragged to. Written from the browser (GitHub Contents API) and re-read there at load,
# so the copy baked in here only has to be a reasonable first paint.
try:
    with open("pretest_deadlines.json", encoding="utf-8") as f:
        DATA["pretest_deadlines"] = json.load(f)
except FileNotFoundError:
    DATA["pretest_deadlines"] = {"updated_at": None, "updated_by": None, "lanes": [], "cards": {}}
print("Jira comment threads embedded for the Pretest tab:", len(DATA["jira_comments"]))

# The weeks before history.json started recording Pretest counts (2026-11-10): open
# bugs at each Monday 00:00, reconstructed once from Jira's status history. Optional:
# without it the Pretest trend card starts at the first daily snapshot.
try:
    with open("pretest_trend_backfill.json", encoding="utf-8") as f:
        DATA["pretest_backfill"] = json.load(f)
except FileNotFoundError:
    DATA["pretest_backfill"] = None

# The certification schedule, built from the Gantt workbook by build_schedule.py.
# Optional: without it the Schedule tab says there is nothing loaded.
try:
    with open("schedule.json", encoding="utf-8") as f:
        SCHEDULE = json.load(f)
except FileNotFoundError:
    SCHEDULE = None

DATA["schedule"] = SCHEDULE

# Which schedule tasks have been confirmed finished, and the comment threads on them.
# Separate from schedule.json so rebuilding from a new workbook never erases what
# anybody has ticked off.
try:
    with open("schedule_notes.json", encoding="utf-8") as f:
        SCHEDULE_NOTES = json.load(f)
except FileNotFoundError:
    SCHEDULE_NOTES = {"updated_at": None, "updated_by": None, "state": {}, "notes": {}, "comments": {}}

DATA["schedule_notes"] = SCHEDULE_NOTES

# The audio-domain classification (SCD / AAudio / Premium Audio / Enhanced Siri / ...)
# that the Audio tab shows and edits. Its own file, keyed by Jira key, so the nightly
# rebuild never touches it and a ticket keeps its category across rebuilds.
try:
    with open("audio_categories.json", encoding="utf-8") as f:
        AUDIO_CATEGORIES = json.load(f)
except FileNotFoundError:
    AUDIO_CATEGORIES = {"updated_at": None, "updated_by": None, "options": [], "cats": {}}

DATA["audio_categories"] = AUDIO_CATEGORIES

# Requirement -> SWE1/SWE2 -> SWE3 traceability, built from the STLA SWRA analysis
# report plus a Jira link lookup. Optional: without the file the Traceability tab
# simply says the data hasn't been generated yet.
try:
    with open("traceability.json", encoding="utf-8") as f:
        TRACEABILITY = json.load(f)
except FileNotFoundError:
    TRACEABILITY = None

DATA["traceability"] = TRACEABILITY

# Confirmation ticks and per-ticket comments live in their own small file so the
# traceability rebuild can overwrite traceability.json every day without touching
# anything a human wrote. Saved from the browser via the GitHub Contents API.
try:
    with open("traceability_notes.json", encoding="utf-8") as f:
        TRACEABILITY_NOTES = json.load(f)
except FileNotFoundError:
    TRACEABILITY_NOTES = {"updated_at": None, "updated_by": None,
                          "confirmed": {}, "comments": {}, "owners": {}, "na": {}}

DATA["traceability_notes"] = TRACEABILITY_NOTES

# "</" is escaped as "<\\/" (a valid JSON escape for "/") so that a "</script>" inside
# any ticket summary or overview note can't close the inline <script> block early.
DATA_JSON = json.dumps(DATA, ensure_ascii=False).replace("</", "<\\/")
UPDATED_AT = datetime.now().strftime("%Y-%m-%d")

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CPAA SWE3 / SWE5 Dashboard</title>
<style>
  :root {
    color-scheme: light;
    --surface-1: #fcfcfb;
    --page: #f9f9f7;
    --text-primary: #0b0b0b;
    --text-secondary: #52514e;
    --muted: #898781;
    --grid: #e1e0d9;
    --baseline: #c3c2b7;
    --border: rgba(11,11,11,0.10);
    --series-cp: #2a78d6;
    --series-aa: #eb6834;
    --series-ipod: #1baf7a;
    --series-yellow: #eda100;
    --series-magenta: #e87ba4;
    --series-green: #008300;
    --series-violet: #4a3aa7;
    /* Reserved for the forecast card's two flow lines — never used by a stack. */
    --flow-arr: #4a3aa7;
    --flow-clo: #0f7a52;
    /* Gantt bar kinds, carried over from the workbook's own colour coding. */
    --gantt-ours: #2a78d6;
    --gantt-supplier: #95551a;
    --gantt-resubmit: #4a3aa7;
    --gantt-final: #d03b3b;
    --series-red: #e34948;
    /* 9th categorical slot, added for the MDT_Sys_QA team line. */
    --series-brown: #8a5a2b;
    --good: #0ca30c;
    --warning: #fab219;
    --serious: #ec835a;
    --critical: #d03b3b;
  }
  @media (prefers-color-scheme: dark) {
    :root:where(:not([data-theme="light"])) {
      color-scheme: dark;
      --surface-1: #1a1a19;
      --page: #0d0d0d;
      --text-primary: #ffffff;
      --text-secondary: #c3c2b7;
      --muted: #898781;
      --grid: #2c2c2a;
      --baseline: #383835;
      --border: rgba(255,255,255,0.10);
      --series-cp: #3987e5;
      --series-aa: #d95926;
      --series-ipod: #199e70;
      --series-yellow: #c98500;
      --series-magenta: #d55181;
      --series-green: #008300;
      --series-violet: #9085e9;
      --flow-arr: #9085e9;
      --flow-clo: #29a876;
      --gantt-ours: #3987e5;
      --gantt-supplier: #bb8640;
      --gantt-resubmit: #9085e9;
      --gantt-final: #e66767;
      --series-red: #e66767;
      --series-brown: #b5834f;
    }
  }
  :root[data-theme="dark"] {
    color-scheme: dark;
    --surface-1: #1a1a19;
    --page: #0d0d0d;
    --text-primary: #ffffff;
    --text-secondary: #c3c2b7;
    --muted: #898781;
    --grid: #2c2c2a;
    --baseline: #383835;
    --border: rgba(255,255,255,0.10);
    --series-cp: #3987e5;
    --series-aa: #d95926;
    --series-ipod: #199e70;
    --series-yellow: #c98500;
    --series-magenta: #d55181;
    --series-green: #008300;
    --series-violet: #9085e9;
    --flow-arr: #9085e9;
    --flow-clo: #29a876;
    --gantt-ours: #3987e5;
    --gantt-supplier: #bb8640;
    --gantt-resubmit: #9085e9;
    --gantt-final: #e66767;
    --series-red: #e66767;
    --series-brown: #b5834f;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
    background: var(--page);
    color: var(--text-primary);
  }
  /* The toolbar used to be absolutely positioned over the header, which meant the
     subtitle ran underneath it whenever it was long — in English, at every width. They
     are one flex row now, so the text can never reach the buttons, and on a narrow
     screen the buttons wrap onto their own line instead of covering the title. */
  .topbar {
    display: flex; align-items: flex-start; justify-content: space-between;
    gap: 12px 16px; flex-wrap: wrap-reverse; padding: 20px 28px 8px;
  }
  header { flex: 1 1 320px; min-width: 0; padding: 0; }
  header h1 { margin: 0 0 4px; font-size: 22px; }
  header p { margin: 0; color: var(--text-secondary); font-size: 13px; }
  /* flex: none would hold the row at its max-content width, so its own wrap never
     fired and the last button hung off the right edge of a phone. */
  .toggle-row {
    display: flex; gap: 8px; flex-wrap: wrap; justify-content: flex-end;
    flex: 0 1 auto; min-width: 0; max-width: 100%;
  }
  @media (max-width: 760px) {
    .topbar { padding: 12px 16px 8px; }
    .toggle-row { justify-content: flex-start; }
    header h1 { font-size: 19px; }
    main { padding: 16px 16px 60px; }
    nav.tabs { padding: 4px 16px 12px; gap: 4px; }
    nav.tabs button { padding: 7px 10px; font-size: 13px; }
    .share-pop { width: min(340px, calc(100vw - 32px)); }
  }
  .theme-toggle, .lang-toggle, .refresh-toggle, .share-toggle {
    background: var(--surface-1); border: 1px solid var(--border);
    border-radius: 8px; padding: 6px 12px; cursor: pointer; color: var(--text-primary);
    font-size: 13px;
  }
  /* Share popover. Anchored to the toggle row rather than to the button, so it cannot
     be pushed off the right edge on a narrow window. */
  .share-wrap { position: relative; }
  .share-pop {
    position: absolute; top: calc(100% + 6px); right: 0; z-index: 40; width: 340px;
    background: var(--surface-1); border: 1px solid var(--border); border-radius: 10px;
    padding: 12px; box-shadow: 0 6px 20px rgba(0,0,0,.16); text-align: left;
  }
  .share-pop[hidden] { display: none; }
  .share-pop h4 { margin: 0 0 8px; font-size: 13px; }
  .share-pop input[type="text"] {
    width: 100%; box-sizing: border-box; font-size: 12px; padding: 6px 8px;
    border: 1px solid var(--border); border-radius: 6px;
    background: var(--page); color: var(--text-primary);
  }
  .share-row { display: flex; align-items: center; gap: 6px; margin: 9px 0 0; font-size: 12.5px; }
  .share-row label { cursor: pointer; }
  .share-actions { display: flex; justify-content: flex-end; margin-top: 10px; }
  .share-note { margin: 9px 0 0; font-size: 11.5px; color: var(--muted); line-height: 1.5; }
  nav.tabs button[hidden] { display: none; }
  /* Pretest: one block per platform, because CP and AA are different denominators and
     a combined rate hides that CP fails three times as often. */
  .pt-platform { margin-bottom: 22px; }
  .pt-upload-bar { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; margin: 0 0 14px;
    font-size: 12px; color: var(--text-secondary); }
  .pt-upload-bar .lbl { font-weight: 600; }
  .pt-up-box { border: 1px solid var(--border); border-radius: 10px; padding: 14px 16px; margin: 0 0 18px;
    background: var(--card, var(--page)); font-size: 13px; }
  .pt-up-box h4 { margin: 0 0 8px; font-size: 14px; }
  .pt-up-box table { border-collapse: collapse; margin: 6px 0 10px; font-size: 12.5px; }
  .pt-up-box td { padding: 3px 14px 3px 0; white-space: nowrap; }
  .pt-up-box td:first-child { color: var(--muted); }
  .pt-up-box .pt-up-row { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; margin: 6px 0; }
  .pt-up-box input[type=number] { width: 64px; }
  .pt-up-box code { font-size: 12px; }
  .pt-up-note { color: var(--text-secondary); font-size: 12px; margin: 4px 0; }
  .pt-up-warn { color: #8a6200; font-size: 12px; margin: 4px 0; }
  .pt-up-err { color: var(--critical); margin: 0 0 8px; }
  .pt-up-actions { display: flex; gap: 8px; margin-top: 10px; }
  .pt-head { display: flex; align-items: baseline; gap: 10px; margin: 0 0 10px; flex-wrap: wrap; }
  .pt-head h3 { font-size: 15px; margin: 0; }
  .ptc-plat { margin: 12px 0 18px; }
  .ptc-plat h3 { margin: 0 0 8px; font-size: 14px; display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
  .ptc-plat .stat-row { margin-bottom: 10px; }
  .ptc-plat .stat-tile { padding: 10px 14px; min-width: 150px; }
  .ptc-plat .stat-tile .value { font-size: 22px; }
  details.ptc-list { border: 1px solid var(--border); border-radius: 8px; margin: 8px 0; background: var(--page); }
  details.ptc-list > summary { cursor: pointer; padding: 8px 12px; font-weight: 600; font-size: 13.5px; }
  details.ptc-list > summary .n { font-weight: 400; color: var(--text-secondary); margin-left: 6px; }
  details.ptc-list .table-wrap { padding: 0 8px 8px; max-height: 460px; overflow: auto; }
  details.ptc-list table { font-size: 12.5px; }
  details.ptc-list td.rm { color: var(--text-secondary); max-width: 420px; }
  details.ptc-list a { color: var(--series-cp); }
  .pt-tag { font-size: 11px; font-weight: 700; letter-spacing: .04em; padding: 2px 9px;
            border-radius: 4px; color: #fff; }
  .pt-cov { font-size: 12px; color: var(--text-secondary); margin-left: auto; }
  .pt-tile .value i { font-style: normal; font-size: 15px; font-weight: 600;
                      color: var(--text-secondary); margin-left: 6px; }
  .pt-split { display: flex; height: 18px; border-radius: 5px; overflow: hidden;
              background: var(--grid); margin-top: 12px; }
  .pt-split span { display: block; }
  .pt-legend { font-size: 12px; color: var(--text-secondary); display: flex; gap: 16px;
               flex-wrap: wrap; margin-top: 8px; }
  .pt-legend i { display: inline-block; width: 8px; height: 8px; border-radius: 2px;
                 margin-right: 4px; }
  .pt-bar { display: flex; height: 9px; width: 140px; border-radius: 3px; overflow: hidden;
            background: var(--grid); }
  .pt-bar span { display: block; }
  .pt-rate { font-weight: 700; }
  .pt-dim td { color: var(--muted); }
  .pt-pill { font-size: 11.5px; padding: 2px 8px; border-radius: 4px;
             background: var(--page); color: var(--text-secondary); white-space: nowrap; }
  .pt-pill.pass { background: color-mix(in srgb, var(--good) 15%, transparent); color: #0a7a0a; }
  .pt-pill.fail { background: color-mix(in srgb, var(--critical) 15%, transparent); color: var(--critical); }
  .pt-pill.block { background: color-mix(in srgb, var(--warning) 22%, transparent); color: #8a6200; }
  /* A bug key on a test-case row carries its current Jira status, so a Fail pointing at a
     Done ticket (or a Pass pointing at an open one) is visible without opening Jira. */
  .pt-bugref { display: inline-block; white-space: nowrap; margin: 1px 8px 1px 0; }
  .pt-bugref .badge { margin-left: 4px; font-size: 10.5px; padding: 1px 6px; font-weight: 600; }
  .badge.unknown { background: var(--panel-2, #eee); color: var(--muted, #777); }
  .pt-mis { font-size: 11.5px; font-weight: 600; padding: 2px 8px; border-radius: 4px; white-space: nowrap; }
  .pt-mis.failDone { background: color-mix(in srgb, var(--critical) 15%, transparent); color: var(--critical); }
  .pt-mis.passOpen { background: color-mix(in srgb, var(--warning) 25%, transparent); color: #8a6200; }
  .pt-src { font-size: 11px; padding: 1px 7px; border-radius: 4px; background: var(--page);
            color: var(--text-secondary); margin-right: 3px; }
  .pt-remark { color: var(--text-secondary); font-size: 12px; }
  /* These used to be floated up with a negative margin, which put them on top of the
     caption as soon as it wrapped to two lines — which is every phone. The heading,
     the caption and the buttons now share one flex row that wraps instead. */
  .pt-head-row {
    display: flex; gap: 12px; align-items: flex-start;
    justify-content: space-between; flex-wrap: wrap;
  }
  .pt-head-row > div:first-child { min-width: 220px; flex: 1 1 320px; }
  .pt-head-row h2 { margin: 0 0 4px; }
  .pt-head-row .caption { margin: 0; }
  .pt-head-row { margin-bottom: 12px; }
  .pt-export { display: flex; gap: 6px; flex: none; }
  @media (max-width: 760px) { .pt-export { width: 100%; } .pt-export .btn { flex: 1; } }
  .pt-tile .sub { font-size: 11.5px; color: var(--muted); margin-top: 5px; }
  .pt-tile:focus-visible { outline: 2px solid var(--series-cp); outline-offset: 2px; }
  .pt-lastcmt { margin-top: 5px; font-size: 12px; color: var(--text-secondary);
                padding-left: 8px; border-left: 2px solid var(--series-cp); }
  .pt-lastcmt .txt { white-space: pre-wrap; overflow-wrap: anywhere; }
  .pt-lastcmt .who, .pt-lastcmt-more { color: var(--muted); margin-left: 6px; font-size: 11.5px; white-space: nowrap; }
  /* Pretest "Overall bug status" card: notes / board switch, and the deadline board.
     Lanes are dates the team creates; a card sits in the lane it was dragged to. */
  .notes-view { margin: 10px 0 4px; }
  .ptg-controls { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin: 10px 0 8px; }
  .ptg-controls .lbl { font-size: 12px; color: var(--text-secondary); }
  .ptg-controls select, .ptg-controls input { font-size: 12px; }
  .ptg-controls .grow { flex: 1 1 160px; min-width: 140px; }
  .save-state { font-size: 12px; color: var(--muted); }
  .ptg-summary { display: flex; flex-wrap: wrap; gap: 6px 14px; font-size: 12.5px;
                 color: var(--text-secondary); margin: 4px 0 10px; }
  .ptg-summary b { color: var(--text-primary); }
  .ptg-summary .warn { color: var(--critical); }
  .ptb-board { display: flex; gap: 10px; overflow-x: auto; padding: 2px 2px 10px; align-items: flex-start; }
  .ptb-lane { flex: 0 0 210px; background: var(--page); border: 1px solid var(--border); border-radius: 8px;
              display: flex; flex-direction: column; max-height: 640px; border-top: 3px solid var(--series-cp); }
  .ptb-lane.unplanned { flex-basis: 230px; border-top-color: var(--muted); }
  .ptb-lane.past { border-top-color: var(--critical); }
  .ptb-lane.soon { border-top-color: var(--warning); }
  .ptb-lane-hd { padding: 7px 10px 6px; border-bottom: 1px solid var(--grid); display: flex; gap: 6px; align-items: flex-start; }
  .ptb-lane-hd .t { flex: 1; min-width: 0; }
  .ptb-lane-hd .d { font-weight: 700; font-size: 13px; }
  .ptb-lane-hd .sub { font-size: 11.5px; color: var(--muted); overflow-wrap: anywhere; }
  .ptb-lane.past .ptb-lane-hd .rel { color: var(--critical); font-weight: 600; }
  .ptb-lane-hd .n { font-size: 12px; color: var(--text-secondary); background: var(--surface-1);
                    border: 1px solid var(--border); border-radius: 999px; padding: 0 7px; line-height: 18px; }
  .ptb-lane-hd .ic { background: none; border: none; cursor: pointer; color: var(--muted); font-size: 13px;
                     padding: 0 2px; line-height: 18px; }
  .ptb-lane-hd .ic:hover { color: var(--critical); }
  .ptb-lane-hd .ic.edit:hover { color: var(--series-cp); }
  .ptb-lane-body { padding: 8px; display: flex; flex-direction: column; gap: 6px; overflow-y: auto; min-height: 90px; flex: 1; }
  .ptb-lane-body.over { background: color-mix(in srgb, var(--series-cp) 10%, transparent);
                        outline: 2px dashed var(--series-cp); outline-offset: -4px; }
  .ptb-hint { font-size: 11.5px; color: var(--muted); text-align: center; padding: 18px 4px; }
  .ptb-card { background: var(--surface-1); border: 1px solid var(--border); border-radius: 6px; padding: 6px 8px;
              cursor: grab; font-size: 12px; display: grid; gap: 3px; user-select: none; }
  .ptb-card:hover { border-color: var(--series-cp); }
  .ptb-card:focus-visible { outline: 2px solid var(--series-cp); outline-offset: 1px; }
  .ptb-card.dragging { opacity: .4; }
  .ptb-card.done { opacity: .6; }
  .ptb-card.risk { border-left: 4px solid var(--critical); }
  .ptb-card .k .badge.risk-flag { margin-left: 4px; font-size: 10px; padding: 0 5px; }
  .ptb-card .note { font-size: 11.5px; color: var(--text-secondary); border-top: 1px dashed var(--grid);
                    padding-top: 4px; margin-top: 1px; display: -webkit-box; -webkit-line-clamp: 3;
                    -webkit-box-orient: vertical; overflow: hidden; overflow-wrap: anywhere; }
  .ptb-card .note .who { color: var(--muted); font-size: 11px; }
  .ptb-card .note.empty { color: var(--muted); font-style: italic; }
  .ptb-card .blk { font-size: 11px; color: var(--text-secondary); }
  .ptb-sub { border-top: 1px dashed var(--grid); padding-top: 4px; margin-top: 1px; display: grid; gap: 4px; min-width: 0; }
  .ptb-sub-tg { background: none; border: none; padding: 0; text-align: left; cursor: pointer; font: inherit;
                font-size: 11.5px; font-weight: 600; color: var(--text-secondary); }
  .ptb-sub-tg:hover { color: var(--series-cp); }
  .ptb-sub-row { font-size: 11px; border-left: 2px solid var(--border); padding-left: 6px; min-width: 0; }
  .ptb-sub-row .l1 { display: flex; gap: 4px; align-items: center; flex-wrap: wrap; }
  .ptb-sub-row a.lb { color: var(--series-cp); font-weight: 600; cursor: pointer; }
  .ptb-sub-row .a { color: var(--text-secondary); }
  .ptb-sub-row .t { color: var(--muted); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .ptb-sub-row.done a.lb { text-decoration: line-through; }
  .ptb-sub-row.done { opacity: .65; }
  .ptb-dialog .ptb-sub-row { font-size: 12.5px; margin-bottom: 4px; }
  .ptb-dialog .ptb-sub-row .t { white-space: normal; }
  .ptb-group { border: 1px solid var(--border); border-radius: 8px; padding: 6px; display: flex; flex-direction: column;
               gap: 6px; cursor: grab; background: color-mix(in srgb, var(--series-cp) 7%, transparent); }
  .ptb-group:hover { border-color: var(--series-cp); }
  .ptb-group.dragging { opacity: .4; }
  .ptb-group-hd { font-size: 11.5px; font-weight: 600; color: var(--text-secondary); display: flex;
                  justify-content: space-between; align-items: center; gap: 6px; padding: 0 2px; overflow-wrap: anywhere; }
  .ptb-group-hd .n { font-weight: 400; color: var(--muted); flex: none; }
  .ptb-group .ptb-card { cursor: pointer; }
  .ptb-group-hd a.lb, .ptb-card .blk a.lb { color: var(--series-cp); text-decoration: underline; cursor: pointer; }
  .ptb-risk-btn.on { border-color: var(--critical); color: var(--critical); }
  .pts-dialog .pts-body { max-height: 66vh; overflow-y: auto; border: 1px solid var(--border); border-radius: 6px;
                          padding: 4px 14px; background: var(--page); font-size: 13px; }
  .pts-dialog .pts-body ul { margin: 2px 0 8px; padding-left: 20px; }
  .pts-dialog .pts-body ul ul { margin: 2px 0 4px; color: var(--text-secondary); font-size: 12.5px; }
  .pts-dialog .pts-body li { margin: 2px 0; overflow-wrap: anywhere; }
  .ptb-risk-row { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
  .ptb-risk-row input[type=text] { font-size: 12.5px; min-width: 220px; padding: 4px 8px; }
  .pt-bugref .badge.risk-flag { margin-left: 3px; font-size: 10px; padding: 0 5px; }
  .ptb-card .k { font-weight: 700; color: var(--series-cp); display: flex; align-items: center; flex-wrap: wrap; }
  .ptb-card .k .badge.prio-flag { margin-left: 4px; font-size: 10px; padding: 0 5px; }
  .ptb-card .who { color: var(--text-secondary); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .ptb-card .badge { justify-self: start; font-size: 10.5px; padding: 1px 7px; }
  .ptb-card .st { display: flex; gap: 4px; flex-wrap: wrap; align-items: center; }
  .badge.pt-chip { background: color-mix(in srgb, var(--series-cp) 14%, transparent); color: var(--series-cp);
                   border: 1px solid color-mix(in srgb, var(--series-cp) 40%, transparent); }
  .ptb-modal { position: fixed; inset: 0; z-index: 1000; background: rgba(0,0,0,.42);
               display: flex; align-items: flex-start; justify-content: center; padding: 5vh 16px; overflow-y: auto; }
  .ptb-dialog { background: var(--surface-1); color: var(--text-primary); border-radius: 10px; width: min(820px, 100%);
                box-shadow: 0 12px 40px rgba(0,0,0,.25); padding: 16px 18px 18px; }
  .ptb-dialog .hd { display: flex; gap: 8px; align-items: center; margin-bottom: 6px; }
  .ptb-dialog .hd a { font-weight: 700; font-size: 15px; }
  .ptb-dialog .hd .close { margin-left: auto; background: none; border: none; font-size: 20px; cursor: pointer; color: var(--muted); }
  .ptb-dialog .sum { font-size: 13.5px; margin-bottom: 10px; overflow-wrap: anywhere; }
  .ptb-facts { display: grid; grid-template-columns: max-content 1fr; gap: 6px 14px; font-size: 12.5px; margin: 0 0 12px; align-items: center; }
  .ptb-facts dt { color: var(--muted); }
  .ptb-facts dd { margin: 0; }
  .ptg-due.over { color: var(--critical); font-weight: 600; }
  .ptg-due.soon { color: #8a6200; font-weight: 600; }
  :root[data-theme="dark"] .ptg-due.soon { color: #f2c75c; }
  .ptg-detail { display: grid; gap: 10px; }
  .ptg-detail h4 { margin: 0 0 4px; font-size: 12px; color: var(--text-secondary); font-weight: 600; }
  .ptg-jira { border: 1px solid var(--border); border-radius: 6px; background: var(--page); padding: 8px 10px;
              display: flex; flex-direction: column; gap: 8px; max-height: 46vh; overflow-y: auto; }
  .ptg-jira .item { font-size: 12px; }
  .ptg-jira .item .hd { color: var(--muted); font-size: 11px; margin-bottom: 2px; }
  .ptg-jira .item .hd b { color: var(--text-primary); font-weight: 600; }
  .ptg-jira .item .body { white-space: pre-wrap; overflow-wrap: anywhere; }
  .ptg-detail .cmt-box { margin: 0; }
  .pt-trend details { margin-top: 12px; font-size: 12.5px; }
  .pt-trend summary { cursor: pointer; color: var(--text-secondary); }
  .pt-trend summary:hover { color: var(--text-primary); }
  .pt-trend .table-wrap { margin-top: 8px; }
  .pt-secrow { cursor: pointer; }
  .pt-secrow:hover td { background: var(--page); }
  #panel-Pretest td.num, #panel-Pretest th.num {
    text-align: right; white-space: nowrap; font-variant-numeric: tabular-nums;
  }
  /* A key is one word. Letting it wrap puts "NR1LT-" over "6888", which reads as two
     different tickets. */
  #panel-Pretest td.key, #panel-Pretest td.key a { white-space: nowrap; }
  nav.tabs {
    display: flex; gap: 8px; padding: 4px 28px 16px; flex-wrap: wrap;
    border-bottom: 1px solid var(--grid);
  }
  nav.tabs button {
    background: transparent; border: none; padding: 8px 16px;
    border-radius: 8px 8px 0 0; cursor: pointer; font-size: 14px;
    color: var(--text-secondary); font-weight: 500;
  }
  nav.tabs button.active {
    background: var(--surface-1); color: var(--text-primary);
    box-shadow: inset 0 -2px 0 var(--series-cp);
  }
  main { padding: 20px 28px 60px; max-width: 1200px; margin: 0 auto; }
  .panel { display: none; }
  .panel.active { display: block; }
  .stat-row { display: flex; gap: 16px; flex-wrap: wrap; margin-bottom: 24px; }
  .stat-tile {
    background: var(--surface-1); border: 1px solid var(--border);
    border-radius: 10px; padding: 16px 20px; flex: 1; min-width: 190px;
  }
  .stat-tile .label { font-size: 12px; color: var(--muted); margin-bottom: 6px; text-transform: uppercase; letter-spacing: .04em; }
  .stat-tile .value { font-size: 30px; font-weight: 700; font-variant-numeric: proportional-nums; }
  .stat-tile .sub { font-size: 12px; color: var(--text-secondary); margin-top: 4px; }
  .meter { height: 8px; border-radius: 4px; background: var(--grid); margin-top: 10px; overflow: hidden; }
  .meter > div { height: 100%; background: var(--good); }
  section.card {
    background: var(--surface-1); border: 1px solid var(--border);
    border-radius: 10px; padding: 20px; margin-bottom: 24px;
  }
  section.card h2 { margin: 0 0 4px; font-size: 16px; }
  section.card .caption { color: var(--text-secondary); font-size: 12px; margin-bottom: 16px; }
  .bar-row { display: flex; align-items: center; gap: 12px; margin-bottom: 10px; }
  .bar-row .name { width: 90px; font-size: 13px; color: var(--text-secondary); flex-shrink: 0; }
  .bar-row .name.wide { width: 230px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .bar-row .name.assignee { width: 130px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .bar-row-pct { justify-content: flex-start; }
  .pct-value { width: 48px; font-size: 14px; font-weight: 700; font-variant-numeric: tabular-nums; text-align: right; }
  .bar-row-clickable { cursor: pointer; border-radius: 6px; padding: 4px 6px; margin-left: -6px; margin-right: -6px; }
  .bar-row-clickable:hover { background: var(--page); }
  .stat-tile-clickable { cursor: pointer; transition: border-color .15s; }
  .stat-tile-clickable:hover { border-color: var(--series-cp); }
  .bar-track { flex: 1; background: var(--grid); border-radius: 4px; height: 22px; position: relative; overflow: hidden; }
  .bar-fill { height: 100%; border-radius: 4px; display: flex; align-items: center; }
  .bar-fill span { font-size: 12px; color: white; padding-left: 8px; font-weight: 600; white-space: nowrap; }
  .bar-count { width: 46px; text-align: right; font-size: 13px; font-variant-numeric: tabular-nums; color: var(--text-primary); }
  /* Wide enough for "N open of M" instead of a bare number. */
  .bar-count.wide { width: 128px; font-size: 12px; color: var(--text-secondary); }
  table { width: 100%; border-collapse: collapse; font-size: 13px; }
  th, td { text-align: left; padding: 8px 10px; border-bottom: 1px solid var(--grid); }
  th { color: var(--muted); font-weight: 600; font-size: 11px; text-transform: uppercase; letter-spacing: .03em; }
  th[data-sort] { cursor: pointer; user-select: none; white-space: nowrap; }
  th[data-sort]:hover { color: var(--text-primary); }
  th[data-sort]::after { content: ''; display: inline-block; width: 10px; }
  th[data-sort].sort-asc::after { content: '▲'; font-size: 9px; }
  th[data-sort].sort-desc::after { content: '▼'; font-size: 9px; }
  td.key a { color: var(--series-cp); text-decoration: none; }
  td.key a:hover { text-decoration: underline; }
  .badge { display: inline-block; padding: 2px 8px; border-radius: 10px; font-size: 11px; font-weight: 600; }
  .badge.done { background: color-mix(in srgb, var(--good) 18%, transparent); color: var(--good); }
  .badge.progress { background: color-mix(in srgb, var(--warning) 22%, transparent); color: #8a6200; }
  .badge.todo { background: color-mix(in srgb, var(--critical) 15%, transparent); color: var(--critical); }
  .badge.new { background: var(--critical); color: #fff; margin-left: 6px; }
  .badge.prio-flag { background: #ffd43b; color: #4a3800; margin-left: 6px; white-space: nowrap; cursor: help; }
  .badge.risk-flag { background: color-mix(in srgb, var(--critical) 14%, transparent); color: var(--critical);
                     border: 1px solid color-mix(in srgb, var(--critical) 45%, transparent);
                     margin-left: 6px; white-space: nowrap; cursor: help; }
  :root[data-theme="dark"] .badge.progress, @media (prefers-color-scheme: dark) { }
  .filters { display: flex; gap: 8px; margin-bottom: 12px; flex-wrap: wrap; }
  .filters select, .filters input {
    background: var(--page); border: 1px solid var(--border); border-radius: 6px;
    padding: 6px 10px; font-size: 13px; color: var(--text-primary);
  }
  .table-wrap { max-height: 480px; overflow: auto; }
  /* A save control that comes to you. The Traceability list is hundreds of rows long,
     so a button that only lives at the top means editing a row near the bottom and then
     scrolling back up — which is exactly the step people forget. */
  .trace-savebar {
    position: fixed; left: 50%; transform: translateX(-50%);
    bottom: 20px; z-index: 50;
    display: flex; align-items: center; gap: 12px;
    background: var(--surface-1); border: 1px solid var(--border); border-radius: 999px;
    padding: 8px 10px 8px 18px; box-shadow: 0 6px 24px rgba(0,0,0,.18);
    font-size: 13px; color: var(--text-primary);
  }
  .trace-savebar[hidden] { display: none; }
  .trace-savebar .dot {
    width: 8px; height: 8px; border-radius: 50%; background: var(--warning, #eda100);
    display: inline-block; flex-shrink: 0;
  }
  .trace-savebar .btn { white-space: nowrap; }
  @media (max-width: 560px) { .trace-savebar { left: 12px; right: 12px; transform: none; justify-content: space-between; } }
  /* Rows carrying an edit that is not in the repo yet. */
  .trace-req.dirty { box-shadow: inset 3px 0 0 0 var(--warning, #eda100); }
  .trace-dirty-tag {
    font-size: 11px; color: #8a6200; background: color-mix(in srgb, var(--warning, #eda100) 20%, transparent);
    border-radius: 4px; padding: 1px 7px; margin-left: 8px; white-space: nowrap;
  }

  /* --- Forecast card ----------------------------------------------------------- */
  .fc-controls { display: flex; gap: 18px; flex-wrap: wrap; align-items: flex-end; margin-bottom: 14px; }
  .fc-ctl { display: flex; flex-direction: column; gap: 5px; }
  .fc-ctl label { font-size: 12px; color: var(--text-secondary); }
  .fc-ctl .chip-row { margin-bottom: 0; }
  .fc-ctl input[type=range] { width: 150px; accent-color: var(--series-cp); }
  .fc-ctl select {
    background: var(--page); color: var(--text-primary); border: 1px solid var(--border);
    border-radius: 6px; padding: 5px 8px; font-size: 13px;
  }
  .fc-val { font-size: 12px; color: var(--muted); }
  /* Its own ink token rather than the #8a6200 the older chips hardcode, so the
     badge keeps its contrast in dark mode instead of going muddy. */
  .fc-anchor-badge {
    --fc-badge-ink: #7a5600;
    margin-left: 10px; vertical-align: middle;
    font: inherit; font-size: 12px; font-weight: 500; line-height: 1.4;
    padding: 2px 9px; border-radius: 999px; cursor: pointer;
    color: var(--fc-badge-ink);
    background: color-mix(in srgb, var(--warning) 20%, transparent);
    border: 1px solid color-mix(in srgb, var(--warning) 55%, transparent);
  }
  .fc-anchor-badge:hover { background: color-mix(in srgb, var(--warning) 32%, transparent); }
  .fc-anchor-badge:focus-visible { outline: 2px solid var(--warning); outline-offset: 2px; }
  .fc-anchor-badge::after { content: ' \2715'; opacity: 0.55; }
  @media (prefers-color-scheme: dark) {
    :root:where(:not([data-theme="light"])) .fc-anchor-badge { --fc-badge-ink: #f2c75c; }
  }
  :root[data-theme="dark"] .fc-anchor-badge { --fc-badge-ink: #f2c75c; }
  .fc-legend { display: flex; gap: 14px; flex-wrap: wrap; align-items: center; font-size: 12px;
               color: var(--text-secondary); margin-bottom: 10px; }
  .fc-legend span { display: inline-flex; gap: 6px; align-items: center; }
  .fc-sw { width: 11px; height: 11px; border-radius: 3px; display: inline-block; flex-shrink: 0; }
  .fc-hatch {
    background: var(--series-aa);
    background-image: repeating-linear-gradient(45deg, var(--surface-1) 0 2px, transparent 2px 5px);
  }
  .fc-divider { width: 1px; height: 14px; background: var(--grid); display: inline-block; }
  .fc-chart-host { overflow-x: auto; }
  .fc-tip {
    position: fixed; pointer-events: none; opacity: 0; transition: opacity .1s;
    background: var(--surface-1); border: 1px solid var(--border); border-radius: 8px;
    padding: 8px 10px; font-size: 12px; color: var(--text-primary); z-index: 60;
    box-shadow: 0 6px 20px rgba(0,0,0,.18); min-width: 150px;
  }
  .fc-tip h4 { margin: 0 0 5px; font-size: 12px; }
  .fc-tip .r { display: flex; justify-content: space-between; gap: 14px; line-height: 1.6; }
  .fc-tip .r span { display: inline-flex; gap: 6px; align-items: center; color: var(--text-secondary); }
  .empty-state { color: var(--muted); font-size: 13px; padding: 20px; text-align: center; }
  .trace-confirm {
    display: inline-flex; align-items: center; gap: 5px; font-size: 12px;
    color: var(--text-secondary); cursor: pointer; user-select: none; margin-left: auto;
  }
  .trace-confirm input { accent-color: var(--good); width: 14px; height: 14px; cursor: pointer; }
  .trace-confirm.on { color: var(--good); font-weight: 600; }
  .trace-confirm-meta { font-size: 11px; color: var(--muted); font-weight: 400; }
  .trace-req.confirmed { background: color-mix(in srgb, var(--good) 5%, transparent); border-radius: 6px; }
  .owner-chip {
    display: inline-flex; align-items: center; gap: 4px; font-size: 11.5px; white-space: nowrap;
  }
  .owner-chip .jira { color: var(--muted); }
  .owner-chip .set {
    color: var(--good); font-weight: 600;
    background: color-mix(in srgb, var(--good) 12%, transparent); border-radius: 9px; padding: 1px 7px;
  }
  .owner-chip .set.diff { color: var(--warning); background: color-mix(in srgb, var(--warning) 18%, transparent); }
  .owner-edit {
    background: none; border: none; cursor: pointer; color: var(--muted); font-size: 11.5px; padding: 0 2px;
  }
  .owner-edit:hover { color: var(--series-cp); }
  .owner-form { display: inline-flex; gap: 4px; align-items: center; }
  .owner-form input {
    font-size: 12px; padding: 1px 6px; width: 140px; border-radius: 5px;
    border: 1px solid var(--series-cp); background: var(--surface-1); color: var(--text-primary);
  }
  /* Q&A tab. The rows are a definition list of questions, not tabular data: each one
     is a sentence plus a few small controls, so they are laid out as cards rather than
     squeezed into table columns that would wrap badly on a phone. */
  /* --- Schedule tab -------------------------------------------------------------
     The Gantt is one scrolling track per task, with the bars positioned by week
     index. A table would need 89 columns; this keeps the markup to one element per
     drawn segment and lets the task names stay pinned while the weeks scroll. */
  .sch-views { display: flex; gap: 6px; margin-bottom: 14px; flex-wrap: wrap; }
  .sch-sec { margin-bottom: 20px; }
  .sch-sec > h3 { margin: 0 0 8px; font-size: 13px; font-weight: 600; display: flex; align-items: baseline; gap: 8px; }
  .sch-sec > h3 .n { font-size: 12px; font-weight: 400; color: var(--muted); }
  .sch-empty { font-size: 12px; color: var(--muted); padding: 6px 2px; }
  .sch-row {
    border: 1px solid var(--border); border-radius: 8px; padding: 9px 12px;
    margin-bottom: 6px; background: var(--surface-1);
  }
  .sch-row.is-late { border-left: 3px solid var(--critical); }
  .sch-row.is-active { border-left: 3px solid var(--gantt-ours); }
  .sch-row.is-done { opacity: .62; }
  .sch-head { display: flex; align-items: baseline; gap: 10px; flex-wrap: wrap; }
  .sch-head .nm { flex: 1; min-width: 200px; font-size: 13px; font-weight: 500; overflow-wrap: anywhere; }
  /* CarPlay and Android Auto keep the same two hues they wear on every other tab,
     so a row is identifiable at a glance and across tabs. */
  .sch-feat { font-size: 11px; font-weight: 600; padding: 1px 7px; border-radius: 999px;
              white-space: nowrap; --f: var(--series-cp);
              background: color-mix(in srgb, var(--f) 16%, transparent); color: var(--f); }
  .sch-feat.aa { --f: var(--series-aa); }
  .gantt-name .gf { font-weight: 600; }
  .gantt-name .gf.cp { color: var(--series-cp); }
  .gantt-name .gf.aa { color: var(--series-aa); }
  .sch-phase { font-size: 11px; color: var(--muted); white-space: nowrap; }
  .sch-meta { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; margin-top: 7px; }
  .sch-when { font-size: 11px; color: var(--text-secondary); font-variant-numeric: tabular-nums; white-space: nowrap; }
  .sch-stat { font-size: 11px; font-weight: 600; white-space: nowrap; }
  .sch-stat.late { color: var(--critical); }
  .sch-stat.active { color: var(--gantt-ours); }
  .sch-stat.done { color: var(--good); }
  .sch-stat.todo { color: var(--muted); }
  /* Blocked is drawn on top of whatever the schedule says, because it is a different
     question: not "when is this due" but "can anyone move it at all". */
  .sch-stat.is-blocked { color: var(--warning); }
  .sch-btn.blocked { border-color: var(--warning); color: var(--warning); }
  .sch-btn {
    font: inherit; font-size: 12px; padding: 3px 10px; border-radius: 6px; cursor: pointer;
    border: 1px solid var(--border); background: var(--surface-1); color: var(--text-primary); white-space: nowrap;
  }
  .sch-btn:hover { border-color: var(--gantt-ours); color: var(--gantt-ours); }
  .sch-btn.on { border-color: var(--good); color: var(--good); font-weight: 600; }
  .sch-btn:disabled { opacity: .5; cursor: default; }
  .sch-marks { font-size: 11px; color: var(--muted); }
  /* A note box that is always on screen, unlike the comment thread behind 💬. It is
     the running state of the task; the thread is a conversation about it. */
  .sch-note { margin-top: 8px; }
  .sch-note textarea {
    width: 100%; min-height: 40px; resize: vertical; font: inherit; font-size: 12px;
    line-height: 1.5; padding: 6px 8px; border-radius: 6px; border: 1px solid var(--border);
    background: var(--page); color: var(--text-primary);
    /* Height is set from the content by schFitNote(); hiding the scrollbar keeps a
       fitted box from reserving space for one it will never use. */
    overflow-y: hidden;
  }
  .sch-note .sch-note-editor {
    width: 100%; min-height: 38px; max-height: 360px; overflow-y: auto; box-sizing: border-box;
    border: 1px solid var(--border); border-radius: 8px; background: var(--page);
    padding: 7px 9px; font: inherit; font-size: 12px; line-height: 1.5; color: var(--text-primary);
  }
  .sch-note .sch-note-editor:focus { outline: none; border-color: var(--gantt-ours); background: var(--surface-1); }
  /* contenteditable has no placeholder attribute, so the hint is drawn from a data
     attribute and removed as soon as there is anything to read. */
  .sch-note .sch-note-editor[data-empty]::before {
    content: attr(data-ph); color: var(--muted); pointer-events: none;
  }
  .sch-note .sch-note-editor ul { margin: 2px 0; padding-left: 20px; }
  .sch-note .sch-note-editor:focus { outline: none; border-color: var(--gantt-ours); background: var(--surface-1); }
  .sch-note.dirty .sch-note-editor { border-color: var(--warning); }
  .sch-note-bar { display: flex; align-items: center; gap: 8px; margin-top: 4px; min-height: 20px; }
  .sch-note-meta { font-size: 11px; color: var(--muted); }
  .sch-note-flag { font-size: 11px; font-weight: 600; color: #7a5600; }
  @media (prefers-color-scheme: dark) {
    :root:where(:not([data-theme="light"])) .sch-note-flag { color: #f2c75c; }
  }
  :root[data-theme="dark"] .sch-note-flag { color: #f2c75c; }
  .sch-marks b { font-weight: 600; color: var(--text-secondary); }

  .gantt-wrap { overflow-x: auto; overflow-y: visible; position: relative; padding-bottom: 6px;
                cursor: grab; }
  .gantt-wrap.dragging { cursor: grabbing; user-select: none; }
  .gantt-row:not(.gantt-group):not(.gantt-head) .gantt-name { cursor: pointer; }
  .gantt-row:not(.gantt-group):not(.gantt-head):hover .gantt-name { color: var(--gantt-ours); }
  .gantt-row.sel .gantt-name { color: var(--gantt-ours); font-weight: 600; }
  .gantt-row.sel .gantt-name::before {
    content: ''; position: absolute; left: 0; top: 2px; bottom: 2px; width: 3px;
    background: var(--gantt-ours); border-radius: 2px;
  }
  .gantt-name { position: sticky; }
  .sch-pick-hint { font-size: 12px; color: var(--muted); padding: 2px; }
  .sch-filters { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; margin-bottom: 10px; }
  .gantt-row { display: flex; align-items: stretch; height: 24px; }
  .gantt-name {
    position: sticky; left: 0; z-index: 2; flex: 0 0 240px; width: 240px;
    background: var(--surface-1); border-right: 1px solid var(--border);
    font-size: 11px; line-height: 24px; padding-right: 8px;
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  }
  .gantt-name.done { color: var(--muted); text-decoration: line-through; }
  /* The hatch is out on the chart and scrolls away with it; this keeps the task
     readable as blocked from the name column, which never scrolls. */
  .gantt-name .gn-block { margin-right: 3px; font-size: 10px; line-height: 1; }
  /* Vehicle-dependent tasks share one 用車計畫 note; the badge says which ones. */
  .pt-replaces { font-size: 11px; color: var(--muted); margin-top: 2px; white-space: nowrap; }
  .pt-replaces a { color: var(--muted); text-decoration: line-through; }
  .gn-veh { display: inline-block; font-size: 9px; font-weight: 700; line-height: 13px;
            padding: 0 4px; margin-right: 4px; border-radius: 3px; vertical-align: 1px;
            color: #0f766e; background: color-mix(in srgb, #14b8a6 14%, transparent);
            box-shadow: inset 0 0 0 1px #14b8a6; }
  .sch-legend-veh { cursor: pointer; border-radius: 4px; padding: 1px 4px; }
  .sch-legend-veh:hover { background: color-mix(in srgb, #14b8a6 12%, transparent); }
  .sch-legend-veh.on { box-shadow: inset 0 0 0 1px #14b8a6; background: color-mix(in srgb, #14b8a6 14%, transparent); }
  .gantt-row.is-veh .gantt-name { box-shadow: inset 3px 0 0 #14b8a6; }
  .sch-note.veh-plan { border: 1px solid #14b8a6; border-radius: 8px; padding: 6px 8px 4px;
                       background: color-mix(in srgb, #14b8a6 6%, transparent); }
  .sch-note.veh-plan .veh-title { font-size: 12px; font-weight: 700; color: #0f766e; margin-bottom: 4px;
                                  display: flex; gap: 8px; align-items: baseline; flex-wrap: wrap; }
  .sch-note.veh-plan .veh-title small { font-weight: 400; color: var(--muted); font-size: 11px; }
  .gantt-track { position: relative; flex: 0 0 auto; height: 24px; }
  .gantt-bar { position: absolute; top: 7px; height: 10px; border-radius: 2px; }
  /* A 2px surface gap so touching segments of different kinds stay two bars. */
  .gantt-bar + .gantt-bar { box-shadow: -2px 0 0 0 var(--surface-1); }
  .gantt-bar.ours { background: var(--gantt-ours); }
  .gantt-bar.supplier { background: var(--gantt-supplier); }
  .gantt-bar.resubmit { background: var(--gantt-resubmit); }
  .gantt-bar.final { background: var(--gantt-final); }
  .gantt-over {
    position: absolute; top: 9px; height: 6px; border-radius: 2px;
    background: repeating-linear-gradient(45deg, var(--critical) 0 3px, transparent 3px 6px);
  }
  .gantt-tick { position: absolute; top: 9px; width: 7px; height: 7px; transform: rotate(45deg);
                background: var(--good); border-radius: 1px; }
  /* Hatched over the bar rather than recoloured: the bar's colour already means the
     workbook's category, and overwriting it would lose that. The hatch runs the other
     way from the overdue one so the two are told apart by direction, not only hue. */
  .gantt-blocked { position: absolute; top: 5px; height: 14px; border-radius: 3px;
                   background: repeating-linear-gradient(135deg, var(--warning) 0 2px, transparent 2px 5px);
                   box-shadow: inset 0 0 0 1px var(--warning); pointer-events: none; }
  /* A week column is 13px, so a day is under 2px: the line being in the right place is
     not the same as the line looking like it is in the right place. The tinted column
     gives it something to be partway across, and the chip says the date outright. */
  .gantt-nowcol { position: absolute; top: 0; bottom: 0; background: var(--critical);
                  opacity: .08; z-index: 0; pointer-events: none; }
  /* The same wash disappears against a near-black surface, so dark mode gets its own. */
  @media (prefers-color-scheme: dark) {
    :root:where(:not([data-theme="light"])) .gantt-nowcol { opacity: .20; }
  }
  :root[data-theme="dark"] .gantt-nowcol { opacity: .20; }
  .gantt-today { position: absolute; top: 0; bottom: 0; width: 2px; background: var(--critical);
                 opacity: .75; z-index: 4; pointer-events: none; }
  .gantt-today .gt-chip {
    /* The line is 2px wide, so its middle is at +1px; translateX(-50%) from there
       centres the chip on the line rather than on its left edge. */
    position: absolute; top: 31px; left: 1px; transform: translateX(-50%);
    font-size: 9px; line-height: 1; font-weight: 700; font-variant-numeric: tabular-nums;
    color: #fff; background: var(--critical); border-radius: 7px; padding: 2px 5px;
    white-space: nowrap; pointer-events: auto;
  }
  /* --- what changed since the previous workbook --------------------------------
     The old position is drawn as a dashed outline behind the bar, never as a second
     filled bar: filled means "the plan", and there is only ever one plan. */
  .gantt-ghost { position: absolute; top: 4px; height: 16px; border-radius: 3px; box-sizing: border-box;
                 border: 1.5px dashed var(--muted); background: color-mix(in srgb, var(--muted) 10%, transparent);
                 pointer-events: none; }
  .gantt-name .gn-chg { display: inline-block; font-size: 9px; font-weight: 700; line-height: 13px;
                        padding: 0 4px; margin-right: 4px; border-radius: 3px; vertical-align: 1px;
                        color: var(--warning); box-shadow: inset 0 0 0 1px var(--warning); }
  .sch-lead-chg { cursor: pointer; color: var(--gantt-ours); text-decoration: underline; text-underline-offset: 2px; }
  .sch-chg-head { font-size: 12px; color: var(--text-secondary); margin-bottom: 10px; line-height: 1.6; }
  .sch-chg-head b { color: var(--text-primary); }
  .sch-chg-sum { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 12px; }
  .sch-chg-pill { font-size: 12px; padding: 3px 10px; border-radius: 999px; border: 1px solid var(--border);
                  background: var(--surface-1); white-space: nowrap; }
  .sch-chg-pill b { font-variant-numeric: tabular-nums; margin-left: 4px; }
  .sch-chg-pill.later b { color: var(--critical); }
  .sch-chg-pill.earlier b { color: var(--good); }
  .sch-chg-pill.reshaped b { color: var(--warning); }
  .sch-chg-tbl { width: 100%; border-collapse: collapse; font-size: 12px; }
  .sch-chg-tbl th { text-align: left; font-weight: 600; font-size: 11px; color: var(--muted);
                    padding: 6px 8px; border-bottom: 1px solid var(--border); white-space: nowrap; }
  .sch-chg-tbl td { padding: 7px 8px; border-bottom: 1px solid var(--border); vertical-align: top; }
  .sch-chg-tbl tr.grp td { font-weight: 600; font-size: 12px; padding-top: 14px; border-bottom: none; }
  .sch-chg-tbl tr.grp .gf.cp { color: var(--series-cp); }
  .sch-chg-tbl tr.grp .gf.aa { color: var(--series-aa); }
  .sch-chg-tbl .nm { font-weight: 500; cursor: pointer; }
  .sch-chg-tbl .nm:hover { color: var(--gantt-ours); }
  .sch-chg-tbl .rng { font-variant-numeric: tabular-nums; white-space: nowrap; color: var(--text-secondary); }
  .sch-chg-tbl .rng.old { color: var(--muted); text-decoration: line-through; text-decoration-color: color-mix(in srgb, var(--muted) 60%, transparent); }
  .sch-chg-tbl .rng div + div { margin-top: 2px; }
  .sch-chg-tags { display: flex; gap: 4px; flex-wrap: wrap; }
  .sch-chg-tag { font-size: 11px; padding: 1px 7px; border-radius: 4px; white-space: nowrap;
                 background: color-mix(in srgb, var(--muted) 14%, transparent); color: var(--text-secondary); }
  .sch-chg-tag.later { background: color-mix(in srgb, var(--critical) 14%, transparent); color: var(--critical); }
  .sch-chg-tag.earlier { background: color-mix(in srgb, var(--good) 16%, transparent); color: var(--good); }
  .sch-chg-tag.reshaped { background: color-mix(in srgb, var(--warning) 16%, transparent); color: var(--warning); }
  .sch-chg-marks { font-size: 11px; color: var(--muted); margin-top: 4px; line-height: 1.6; }
  .sch-chg-marks b { color: var(--text-secondary); font-weight: 600; }
  .sch-chg-tbl .bar { width: 340px; min-width: 340px; }
  .sch-chg-tbl td:first-child { min-width: 230px; }
  .sch-mini { position: relative; height: 26px; min-width: 240px; }
  .sch-mini .mo { position: absolute; top: 2px; height: 9px; border-radius: 2px; box-sizing: border-box;
                  border: 1.5px dashed var(--muted); }
  .sch-mini .mn { position: absolute; top: 14px; height: 9px; border-radius: 2px; }
  .sch-mini .mn.ours { background: var(--gantt-ours); }
  .sch-mini .mn.supplier { background: var(--gantt-supplier); }
  .sch-mini .mn.resubmit { background: var(--gantt-resubmit); }
  .sch-mini .mn.final { background: var(--gantt-final); }
  .sch-mini .mt { position: absolute; top: 0; bottom: 0; width: 1.5px; background: var(--critical); opacity: .7; }
  .sch-mini-axis { position: relative; height: 14px; min-width: 240px; font-size: 9px; color: var(--muted); }
  .sch-mini-axis span { position: absolute; transform: translateX(-50%); white-space: nowrap; font-variant-numeric: tabular-nums; }
  .sch-chg-line { font-size: 11px; color: var(--warning); }
  .gantt-row.gantt-group { height: 22px; }
  .gantt-row.gantt-group .gantt-name {
    font-weight: 600; color: var(--text-primary); line-height: 22px;
    border-top: 1px solid var(--border);
  }
  .gantt-name { padding-left: 10px; }
  .gantt-row:not(.gantt-group):not(.gantt-head) .gantt-name { padding-left: 20px; }
  .gantt-row.gantt-head { height: 48px; }
  .gantt-head { display: flex; position: sticky; top: 0; z-index: 3; background: var(--surface-1);
                border-bottom: 1px solid var(--border); }
  .gantt-head .gantt-name { line-height: 48px; }
  .gantt-head .lbl { position: absolute; top: 2px; white-space: nowrap; line-height: 1.25;
                     font-variant-numeric: tabular-nums; padding-left: 2px;
                     border-left: 1px solid var(--grid); }
  .gantt-head .lbl b { display: block; font-size: 10px; font-weight: 600; color: var(--text-secondary); }
  .gantt-head .lbl i { display: block; font-size: 9px; font-style: normal; color: var(--muted); }
  .gantt-head .lbl.now { border-left-color: var(--critical); }
  .gantt-head .lbl.now b, .gantt-head .lbl.now i { color: var(--critical); }
  .gantt-grid { position: absolute; top: 0; bottom: 0; width: 1px; background: var(--grid); }
  .sch-legend { display: flex; gap: 14px; flex-wrap: wrap; align-items: center; font-size: 11px;
                color: var(--text-secondary); margin-bottom: 10px; }
  .sch-legend i { display: inline-block; width: 14px; height: 8px; border-radius: 2px; margin-right: 5px;
                  vertical-align: middle; font-style: normal; }
  .ac-sel { font: inherit; font-size: 12px; max-width: 150px; padding: 1px 4px; border-radius: 5px;
            border: 1px solid var(--border); background: var(--surface-1); color: var(--text-primary); }
  .ac-cell { white-space: nowrap; }
  /* Priority is an ordered scale, so these are one hue stepped by lightness rather
     than four unrelated colours. Each step is picked for contrast against its own
     mode's surface, so "Highest" is the heaviest mark in both themes. The priority
     is always spelled out next to the swatch too — colour never carries it alone. */
  :root {
    --pri-highest: #0b2f66;
    --pri-high:    #1f62bb;
    --pri-medium:  #4a8ed6;
    --pri-low:     #86b4e2;
    --pri-lowest:  #b8d0e8;
    --pri-ring:    rgba(0, 0, 0, .22);
  }
  @media (prefers-color-scheme: dark) {
    :root:where(:not([data-theme="light"])) {
      --pri-highest: #dceafc;
      --pri-high:    #8dbaea;
      --pri-medium:  #4f8dd0;
      --pri-low:     #36689c;
      --pri-lowest:  #2b4c76;
      --pri-ring:    rgba(255, 255, 255, .26);
    }
  }
  :root[data-theme="dark"] {
    --pri-highest: #dceafc;
    --pri-high:    #8dbaea;
    --pri-medium:  #4f8dd0;
    --pri-low:     #36689c;
    --pri-lowest:  #2b4c76;
    --pri-ring:    rgba(255, 255, 255, .26);
  }
  .acm { border-collapse: separate; border-spacing: 0; font-size: 12px; }
  .acm th, .acm td { border-bottom: 1px solid var(--grid); padding: 6px 8px; text-align: center;
                     vertical-align: top; }
  .acm th.rowh, .acm td.rowh { text-align: left; font-weight: 600; white-space: nowrap;
                               vertical-align: middle; }
  .acm thead th { font-size: 11px; color: var(--muted); font-weight: 600; text-transform: none;
                  letter-spacing: 0; vertical-align: bottom; min-width: 190px; white-space: normal; }
  /* One block per 分類. They flow in newspaper columns rather than a grid, so a block
     with one ticket takes one line instead of padding out to the tallest in its row —
     which is what made the cross-tab mostly empty space. */
  .ac-blocks { column-width: 290px; column-gap: 14px; }
  .ac-block { break-inside: avoid; margin: 0 0 12px; padding: 8px 10px 10px; border: 1px solid var(--border);
              border-radius: 10px; background: var(--surface-1); }
  .ac-bh { display: flex; align-items: center; gap: 6px; cursor: grab; user-select: none; }
  .ac-bh::before { content: '⠿'; color: var(--muted); font-size: 11px; line-height: 1; }
  .ac-bh:focus-visible { outline: 2px solid var(--series-cp); outline-offset: 2px; border-radius: 6px; }
  .ac-bn { flex: 1 1 auto; font-size: 12px; font-weight: 600; overflow-wrap: anywhere; }
  .ac-bc { flex: 0 0 auto; font: inherit; font-size: 12px; font-weight: 700; font-variant-numeric: tabular-nums;
           border: 1px solid var(--border); background: var(--page); color: var(--text-primary);
           border-radius: 999px; padding: 1px 9px; cursor: pointer; }
  .ac-bc:hover { border-color: var(--series-cp); color: var(--series-cp); }
  .ac-block.dragging { opacity: .45; }
  .ac-block.drag-over-before { box-shadow: 0 -3px 0 0 var(--series-cp); }
  .ac-block.drag-over-after { box-shadow: 0 3px 0 0 var(--series-cp); }
  .ac-chips { display: flex; flex-wrap: wrap; gap: 4px; margin-top: 7px; }
  .ac-chip { display: inline-flex; align-items: center; gap: 5px; padding: 2px 8px 2px 6px; font-size: 11px;
             text-decoration: none; color: var(--series-cp); background: var(--page);
             border: 1px solid var(--border); border-radius: 999px; white-space: nowrap; }
  .ac-chip:hover { border-color: var(--series-cp); }
  .ac-chip i { flex: 0 0 auto; width: 8px; height: 8px; border-radius: 2px;
               box-shadow: inset 0 0 0 1px var(--pri-ring); }
  .ac-chip .ac-tm { color: var(--muted); font-size: 10px; }
  .acm td.cell { cursor: pointer; text-align: left; }
  .acm td.cell:hover { background: var(--page); }
  .acm td.zero { color: var(--muted); text-align: center; }
  .acm .n { font-variant-numeric: tabular-nums; font-weight: 700; font-size: 13px; }
  /* One line per priority present: swatch, name, then that priority's keys. */
  .acm .pline { display: flex; align-items: baseline; gap: 5px; margin-top: 3px; line-height: 1.45; }
  /* The ring keeps the pale low-priority steps visible against the surface, so the
     bottom of the scale is still a mark and not a blank gap. */
  .acm .pdot { flex: 0 0 auto; width: 9px; height: 9px; border-radius: 2px; margin-top: 2px;
               box-shadow: inset 0 0 0 1px var(--pri-ring); }
  .acm .pnm { flex: 0 0 auto; font-size: 10px; color: var(--muted); min-width: 44px; }
  /* Keys wrap between tickets, never inside one — a key split across two lines is
     not a key you can read or copy. */
  .acm .pkeys { font-size: 11px; }
  .acm .pkeys a { color: var(--series-cp); text-decoration: none; white-space: nowrap; }
  .acm .pkeys a:hover { text-decoration: underline; }
  .acm tr.tot td, .acm tr.tot th { border-top: 2px solid var(--border); font-weight: 700;
                                   text-align: center; vertical-align: middle; }
  .acm td.totc, .acm th.totc { background: var(--page); font-weight: 700; text-align: center;
                               vertical-align: middle; }
  .ac-legend { display: flex; gap: 14px; flex-wrap: wrap; font-size: 11px; color: var(--text-secondary);
               margin-bottom: 8px; align-items: center; }
  .ac-legend i { display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 5px;
                 vertical-align: -1px; box-shadow: inset 0 0 0 1px var(--pri-ring); }
  .ac-hint { color: var(--muted); }
  .panel-lead { margin: 0 0 16px; }
  /* Architecture Design tab: topic picker, diagrams, discussion checklist, impact lists. */
  .ds-views { margin: 0 0 14px; }
  .ds-chip { font: inherit; font-size: 13px; }
  .ds-topics { display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 10px; margin: 0 0 18px; }
  .ds-topic { text-align: left; font: inherit; color: var(--text-primary); background: var(--surface-1); cursor: pointer;
    border: 1px solid var(--border); border-radius: 10px; padding: 10px 12px; }
  .ds-topic:hover, .ds-topic.on { border-color: var(--series-cp); }
  .ds-topic.on { box-shadow: inset 0 0 0 1px var(--series-cp); }
  .ds-topic b { display: block; font-size: 14px; margin-bottom: 6px; }
  .ds-topic .m { display: flex; justify-content: space-between; font-size: 12px; color: var(--text-secondary); margin-top: 6px; }
  .ds-topic .pp { font-size: 12px; line-height: 1.6; margin-top: 7px; padding-top: 6px; border-top: 1px dashed var(--border); }
  .ds-topic .pp span { white-space: nowrap; }
  .ds-topic { display: flex; flex-direction: column; justify-content: flex-start; }
  .ds-goal { margin: 0 0 14px; font-size: 14px; color: var(--text-secondary); max-width: 80ch; }
  .ds-sub > h2 { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
  .ds-sub h3 { font-size: 14px; margin: 20px 0 6px; }
  .ds-fig { margin: 12px 0 4px; }
  .ds-fig .cap { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; font-size: 13.5px; font-weight: 600; margin-bottom: 6px; }
  .ds-fig .cv { overflow-x: auto; border: 1px solid var(--border); border-radius: 8px; background: var(--page); padding: 10px; }
  .ds-fig svg { display: block; margin: 0 auto; height: auto; }
  .ds-fig .note { font-size: 12.5px; color: var(--text-secondary); margin: 6px 0 0; line-height: 1.6; max-width: 90ch; }
  .ds-fig .note a { color: var(--series-cp); }
  .badge.ds-hot { background: #ffd43b; color: #4a3800; white-space: nowrap; }
  .ds-fig .cap .caption { margin: 0; font-weight: 400; }
  .ds-fig .cap a { color: var(--series-cp); }
  .ds-fig.hot .cv { border-color: #e0a800; box-shadow: inset 0 0 0 1px #e0a800; }
  .ds-ppl { display: flex; flex-wrap: wrap; gap: 5px 6px; align-items: center; margin: 0 0 7px; font-size: 12.5px; }
  .ds-ppl .h { font-weight: 600; margin-right: 2px; }
  .ds-ppl .h.opt { margin-left: 8px; font-weight: 400; color: var(--text-secondary); }
  .ds-ppl > .opt { display: contents; }
  .ds-pp { border: 1px solid var(--border); border-radius: 12px; padding: 2px 9px; background: var(--surface-1); color: var(--text-secondary); white-space: nowrap; }
  .ds-pp b { color: var(--text-primary); font-weight: 600; }
  .ds-ppl > .opt .ds-pp { border-style: dashed; }
  .ds-fig .pin rect { fill: #ffd43b; stroke: #b88700; }
  .ds-fig .pin text { fill: #4a3800; font-size: 11.5px; font-weight: 700; }
  .ds-topic .ds-hot { float: right; }
  .ds-basis { font-size: 11px; font-weight: 600; border-radius: 10px; padding: 2px 8px; border: 1px solid var(--border); color: var(--text-secondary); }
  .ds-basis.draft { border-style: dashed; border-color: var(--series-aa); color: var(--series-aa); }
  .ds-fig .bx { fill: var(--surface-1); stroke: var(--baseline); }
  .ds-fig .bx.key { fill: color-mix(in srgb, var(--series-cp) 12%, var(--surface-1)); stroke: var(--series-cp); }
  .ds-fig .bx.ok { fill: color-mix(in srgb, var(--series-ipod) 13%, var(--surface-1)); stroke: var(--series-ipod); }
  .ds-fig .bx.bad { fill: color-mix(in srgb, var(--critical) 9%, var(--surface-1)); stroke: var(--critical); }
  .ds-fig .bx.tbd { stroke: var(--series-aa); stroke-dasharray: 5 4; }
  .ds-fig .bx.q { fill: var(--surface-1); stroke: var(--series-cp); }
  .ds-fig .bx.start { fill: var(--grid); stroke: var(--baseline); }
  .ds-fig text { fill: var(--text-primary); font-size: 13px; }
  .ds-fig text.lb { font-size: 12px; fill: var(--text-secondary); }
  .ds-fig text.lb.bad { fill: var(--critical); }
  .ds-fig .lbg { fill: var(--page); }
  .ds-fig .ln { fill: none; stroke: var(--text-secondary); stroke-width: 1.3; }
  .ds-fig .ln.ret { stroke-dasharray: 5 4; }
  .ds-fig .ln.bad { stroke: var(--critical); stroke-dasharray: 6 4; }
  .ds-fig .life { stroke: var(--baseline); stroke-dasharray: 3 4; }
  .ds-fig .ah { fill: var(--text-secondary); }
  .ds-fig .ah.bad { fill: var(--critical); }
  .ds-tbl { font-size: 13px; }
  .ds-tbl td { vertical-align: top; }
  .ds-tbl a, .ds-reqs a, .ds-ck a { color: var(--series-cp); }
  .ds-tbl td.k { white-space: nowrap; }
  .ds-tbl td .ds-lk { text-align: left; }
  .ds-tbl th.w, .ds-tbl td.w { min-width: 170px; }
  .ds-kind-r { background: transparent; border: 1px solid var(--baseline); color: var(--text-secondary); }
  .ds-wrap { overflow-x: auto; }
  .ds-reqs { margin: 0; padding: 0; list-style: none; font-size: 13px; }
  .ds-reqs li { padding: 3px 0; }
  .ds-reqs b { margin-right: 8px; }
  .ds-ck { list-style: none; margin: 0; padding: 0; }
  .ds-ck > li { display: grid; grid-template-columns: 22px 1fr; gap: 6px; padding: 9px 0; border-bottom: 1px solid var(--grid); font-size: 13.5px; }
  .ds-ck input[type=checkbox] { width: 16px; height: 16px; margin: 2px 0 0; accent-color: var(--series-cp); cursor: pointer; }
  .ds-ck .txt { line-height: 1.5; cursor: pointer; }
  .ds-ck li.done .txt { color: var(--text-secondary); }
  .ds-ck .mt { font-size: 12px; color: var(--text-secondary); margin-top: 3px; display: flex; gap: 4px 10px; flex-wrap: wrap; align-items: center; }
  .ds-ck .cc { font-size: 13px; margin-top: 5px; padding: 5px 9px; border-radius: 6px; background: var(--page); white-space: pre-wrap; overflow-wrap: anywhere; }
  .ds-subs { display: flex; flex-wrap: wrap; gap: 6px; margin: 0 0 10px; }
  .ds-subtab { font: inherit; font-size: 14px; cursor: pointer; display: inline-flex; align-items: center; gap: 7px; padding: 8px 14px; text-align: left;
    border: 1px solid var(--border); border-radius: 8px; background: var(--surface-1); color: var(--text-primary); }
  .ds-subtab:hover { border-color: var(--series-cp); }
  .ds-subtab.on { border-color: var(--series-cp); box-shadow: inset 0 -3px 0 var(--series-cp); }
  .ds-subtab .caption { margin: 0; }
  .ds-rq { margin-top: 6px; font-size: 13px; }
  .ds-rq > summary, .ds-ver > summary { cursor: pointer; color: var(--series-cp); }
  .ds-rq .ds-wrap { margin-top: 6px; }
  .ds-ver { font-size: 12px; color: var(--text-secondary); margin-top: 4px; overflow-wrap: anywhere; }
  .ds-miss { font-size: 12px; margin-top: 3px; color: var(--critical); }
  .ds-hint { margin: 0 0 6px; }
  .ds-rqt th:nth-child(4), .ds-rqt td:nth-child(4) { width: 260px; }
  .ds-rqt th:nth-child(1) { width: 96px; } .ds-rqt th:nth-child(2) { width: 112px; }
  .badge.ds-own { background: color-mix(in srgb, var(--series-cp) 16%, transparent); color: var(--text-primary); }
  .badge.ds-own.DMS { background: color-mix(in srgb, #e8710a 20%, transparent); }
  .badge.ds-own.Shared { background: color-mix(in srgb, #9334e6 18%, transparent); }
  .ds-lk { font: inherit; font-size: 12px; background: none; border: 0; padding: 0; color: var(--series-cp); cursor: pointer; }
  .ds-lk:hover { text-decoration: underline; }
  .ds-edit { display: flex; gap: 6px; margin-top: 6px; align-items: flex-start; flex-wrap: wrap; }
  .ds-edit textarea, .ds-add input { flex: 1 1 260px; font: inherit; font-size: 13px; padding: 6px 8px; border: 1px solid var(--border);
    border-radius: 6px; background: var(--surface-1); color: var(--text-primary); }
  .ds-add { display: flex; gap: 6px; margin-top: 10px; flex-wrap: wrap; }
  .ds-status { font-size: 12px; color: var(--text-secondary); min-height: 1.2em; }
  .ds-gap { margin-top: 18px; }
  .vt-lead { display: flex; justify-content: space-between; align-items: flex-start; gap: 12px; flex-wrap: wrap; }
  .vt-risk { border-left: 4px solid var(--critical); background: color-mix(in srgb, var(--critical) 8%, transparent);
             padding: 8px 12px; border-radius: 6px; margin: 4px 0 12px; font-size: 13.5px; }
  .vt-risk b { color: var(--critical); }
  .vt-sum { margin: 4px 0 0; padding-left: 1.2em; font-size: 13.5px; line-height: 1.6; }
  .vt-sum li { margin: 3px 0; }
  .vt-sec-hd { display: flex; align-items: baseline; gap: 10px; flex-wrap: wrap; margin-bottom: 6px; }
  .vt-sec-hd h2 { margin: 0; }
  .vt-tickets { display: flex; gap: 6px; flex-wrap: wrap; margin: 4px 0 10px; font-size: 13px; }
  .vt-tickets .tk { border: 1px solid var(--border); border-radius: 6px; padding: 3px 8px; background: var(--page); }
  .vt-tickets a, .vt-sum a, .vt-item a, .vt-risk a { color: var(--series-cp); }
  .vt-ctx { color: var(--text-secondary); font-size: 12px; margin: 0 0 12px; }
  .vt-sec .stat-row { margin-bottom: 12px; }
  .vt-sec .stat-tile { padding: 10px 14px; min-width: 160px; }
  .vt-sec .stat-tile .value { font-size: 24px; }
  .vt-sec .stat-tile.fail .value { color: var(--critical); }
  .vt-sec .stat-tile.pass .value { color: var(--good); }
  .vt-sec .stat-tile.pending .value { color: #8a6200; }
  .vt-h3 { font-size: 14px; margin: 14px 0 6px; }
  .vt-trk-wrap { overflow-x: auto; margin-bottom: 12px; }
  .vt-trk { width: 100%; border-collapse: collapse; font-size: 13px; }
  .vt-trk th { text-align: left; font-size: 12px; color: var(--text-secondary); font-weight: 600; padding: 6px 8px; white-space: nowrap; }
  .vt-trk td { border-top: 1px solid var(--grid); padding: 7px 8px; vertical-align: top; }
  .vt-trk td.k { white-space: nowrap; } .vt-trk td.c { min-width: 130px; }
  .vt-trk a { color: var(--series-cp); }
  .vt-go { border: 0; background: none; padding: 0; margin-right: 5px; font: inherit; font-weight: 700; color: var(--text-primary); cursor: pointer; text-decoration: underline dotted; text-underline-offset: 3px; }
  details.vt-group > summary, details.vt-item > summary { list-style: none; }
  details.vt-group > summary::-webkit-details-marker, details.vt-item > summary::-webkit-details-marker { display: none; }
  details.vt-group > summary::before, details.vt-item > summary::before { content: '▸'; color: var(--muted); display: inline-block;
                                                                         transition: transform .15s; }
  details.vt-group[open] > summary::before, details.vt-item[open] > summary::before { transform: rotate(90deg); }
  details.vt-group { border: 1px solid var(--border); border-radius: 8px; margin: 10px 0; background: var(--page); }
  details.vt-group > summary { cursor: pointer; padding: 9px 12px; font-weight: 600; font-size: 14px; display: flex;
                                gap: 10px; align-items: baseline; flex-wrap: wrap; }
  details.vt-group > summary .cnt { font-weight: 400; font-size: 12px; color: var(--text-secondary); }
  .vt-group-body { padding: 0 12px 10px; }
  .vt-group-body .note { font-size: 12px; color: var(--text-secondary); margin: 0 0 8px; }
  details.vt-item { border-top: 1px dashed var(--grid); }
  details.vt-item > summary { cursor: pointer; padding: 6px 2px; font-size: 13px; display: flex; gap: 8px; align-items: baseline; flex-wrap: wrap; }
  details.vt-item > summary .id { font-weight: 700; min-width: 2.2em; font-variant-numeric: tabular-nums; }
  details.vt-item > summary .own { color: var(--text-secondary); font-size: 12px; }
  .vt-item dl { display: grid; grid-template-columns: max-content 1fr; gap: 4px 12px; margin: 2px 0 10px 2.2em; font-size: 13px; }
  .vt-item dt { color: var(--muted); }
  .vt-item dd { margin: 0; }
  .panel-lead h2 { margin: 0 0 4px; font-size: 16px; }
  .panel-lead p { margin: 0; color: var(--text-secondary); font-size: 12px; max-width: 76ch; }
  .qna-group { margin-bottom: 18px; }
  .qna-group > h3 {
    margin: 0 0 8px; font-size: 13px; font-weight: 600; color: var(--text-secondary);
    display: flex; align-items: baseline; gap: 8px;
  }
  .qna-group > h3 .n { font-size: 12px; font-weight: 400; color: var(--muted); }
  .qna-row {
    border: 1px solid var(--border); border-radius: 8px; padding: 10px 12px;
    margin-bottom: 6px; background: var(--surface-1);
  }
  .qna-row.closed { opacity: 0.62; }
  .qna-head { display: flex; align-items: baseline; gap: 10px; flex-wrap: wrap; }
  .qna-head .k { font-size: 12px; font-weight: 600; white-space: nowrap;
                 color: var(--series-cp); text-decoration: none; }
  .qna-head .k:hover { text-decoration: underline; }
  .qna-head .q { flex: 1; min-width: 220px; font-size: 13px; overflow-wrap: anywhere; }
  .qna-meta { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; margin-top: 7px; }
  .qna-meta .who { font-size: 11px; color: var(--muted); }
  .qna-wait { font-size: 11px; font-weight: 600; white-space: nowrap; color: var(--text-secondary); }
  .qna-wait.warn { color: #7a5600; }
  .qna-wait.late { color: var(--critical); }
  .qna-row select { font: inherit; font-size: 12px; padding: 2px 6px; border-radius: 6px;
                    border: 1px solid var(--border); background: var(--surface-1); color: var(--text-primary); }
  .qna-blocked { font-size: 11px; color: var(--critical); white-space: nowrap; }
  /* The dropdown beside it is our own handling state; this one is what Jira says. They
     are different questions, so the Jira one is a read-only badge and never a control. */
  .badge.qna-jira { white-space: nowrap; }
  .badge.qna-jira.is-blocked { background: var(--critical); color: #fff; }
  @media (prefers-color-scheme: dark) {
    :root:where(:not([data-theme="light"])) .qna-wait.warn { color: #f2c75c; }
  }
  :root[data-theme="dark"] .qna-wait.warn { color: #f2c75c; }
  .cmt-btn {
    background: none; border: 1px solid var(--border); border-radius: 999px; cursor: pointer;
    font-size: 11px; color: var(--text-secondary); padding: 0 7px; line-height: 17px;
  }
  .cmt-btn:hover { border-color: var(--series-cp); color: var(--series-cp); }
  .cmt-btn.has { border-color: var(--series-cp); color: var(--series-cp); font-weight: 600; }
  .cmt-box {
    margin: 4px 0 8px 50px; padding: 8px 10px; border: 1px solid var(--border);
    border-radius: 6px; background: var(--page);
  }
  .cmt-list { display: flex; flex-direction: column; gap: 6px; margin-bottom: 8px; }
  .cmt-item { font-size: 12px; }
  .cmt-item .who { color: var(--muted); font-size: 11px; margin-left: 6px; }
  .cmt-item .body { white-space: pre-wrap; overflow-wrap: anywhere; }
  .cmt-item .del {
    background: none; border: none; cursor: pointer; color: var(--muted);
    font-size: 12px; line-height: 1; padding: 0 2px; margin-left: 4px; visibility: hidden;
  }
  .cmt-item:hover .del { visibility: visible; }
  .cmt-item .del:hover { color: var(--series-aa); }
  .cmt-form { display: flex; gap: 6px; align-items: flex-start; }
  .cmt-form textarea {
    flex: 1; min-height: 46px; resize: vertical; font-family: inherit; font-size: 12px;
    background: var(--surface-1); border: 1px solid var(--border); border-radius: 6px;
    padding: 6px 8px; color: var(--text-primary);
  }
  /* The Bug list reuses the comment panel, but inside a table row of its own rather
     than under a line — so no left indent, and it spans the full width. */
  td.cmt-cell { padding: 0 !important; background: var(--page); }
  td.cmt-cell .cmt-box { margin: 0; border-left: none; border-right: none; border-radius: 0; }
  /* The cell spans every column, so on a table wider than the window the panel would
     stretch past the right edge and take the Send button with it. fitCommentBox() sets
     the width to what is actually on screen; sticky keeps it there while the table is
     scrolled sideways. */
  td.cmt-cell .cmt-box { position: sticky; left: 0; box-sizing: border-box; }
  td.cmt-col { width: 1%; white-space: nowrap; }
  th.cmt-col { width: 1%; }
  .cmt-status { font-size: 12px; color: var(--muted); margin-left: 8px; align-self: center; }
  .filters label.chk {
    display: inline-flex; align-items: center; gap: 5px; font-size: 13px;
    color: var(--text-secondary); cursor: pointer;
  }
  /* Watchlist ↔ Bug cross-check */
  .cmp-card { margin-bottom: 14px; }
  .cmp-head { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
  .cmp-feat { font-size: 12px; color: var(--muted); }
  .cmp-count { font-size: 12px; color: var(--muted); margin-left: auto; }
  .cmp-sum { margin: 6px 0 10px; font-size: 14px; }
  .cmp-why { max-width: 260px; }
  .cmp-term, .cmp-tag {
    display: inline-block; font-size: 11px; line-height: 16px; padding: 0 6px;
    border-radius: 999px; margin: 1px 3px 1px 0; white-space: nowrap;
  }
  .cmp-term { background: var(--grid); color: var(--text-secondary); }
  .cmp-tag { border: 1px solid var(--series-cp); color: var(--series-cp); }
  /* A ticket that is already linked is the settled case — it gets a quiet marker
     rather than the attention the unmatched ones need. */
  .cmp-card.is-linked { border-left: 3px solid var(--good); }
  /* Five similar tickets per card over a long watchlist is a page nobody scrolls. The
     count is already on the card head, so the table itself starts folded. */
  .cmp-matches > summary {
    cursor: pointer; font-size: 12px; font-weight: 600; color: var(--series-cp);
    padding: 6px 2px; list-style: none; user-select: none;
  }
  .cmp-matches > summary::-webkit-details-marker { display: none; }
  .cmp-matches > summary::before { content: '▸'; display: inline-block; width: 14px; }
  .cmp-matches[open] > summary::before { content: '▾'; }
  .cmp-matches > summary:hover { text-decoration: underline; }
  .muted-cell { color: var(--muted); font-size: 11px; }
  .cmp-linked {
    font-size: 11px; line-height: 17px; padding: 0 8px; border-radius: 999px;
    background: var(--grid); color: var(--text-secondary);
  }
  .cmp-sub { font-size: 12px; font-weight: 600; color: var(--muted); margin: 10px 0 6px; }
  .cmp-group {
    display: flex; align-items: center; gap: 8px; margin: 18px 0 8px; font-size: 13px;
    font-weight: 700; color: var(--text-primary);
  }
  .cmp-group:first-child { margin-top: 2px; }
  .cmp-group .n {
    font-size: 11px; font-weight: 600; color: var(--muted); background: var(--page);
    border: 1px solid var(--border); border-radius: 999px; padding: 1px 8px;
    font-variant-numeric: tabular-nums;
  }
  .cmp-rel { font-size: 12px; color: var(--muted); white-space: nowrap; }
  .cmp-rel.blocking { color: var(--good); font-weight: 600; }
  /* The ✎ that re-files an assignee into another team. Quiet until the row is hovered,
     so the cards stay readable; always visible once an override is in effect. */
  .team-edit {
    background: none; border: none; cursor: pointer; color: var(--muted);
    font-size: 11px; line-height: 1; padding: 0 2px; margin-left: 4px; visibility: hidden;
  }
  .bar-row:hover .team-edit { visibility: visible; }
  .team-edit:hover { color: var(--series-cp); }
  .team-edit.on { visibility: visible; color: var(--series-cp); }
  .team-form { margin-left: 6px; }
  .team-form select {
    font-size: 11px; padding: 0 2px; border-radius: 5px;
    border: 1px solid var(--series-cp); background: var(--surface-1); color: var(--text-primary);
  }
  /* Suggested SWE3 under a SWE2 that has none. Indented to sit under the lane column,
     so it reads as belonging to the line above rather than as another ticket. */
  .s3-sug { margin: 2px 0 6px 50px; }
  .s3-sug > summary {
    cursor: pointer; font-size: 12px; color: var(--series-cp);
    list-style: none; display: inline-flex; align-items: center; gap: 5px;
  }
  .s3-sug > summary::-webkit-details-marker { display: none; }
  .s3-sug > summary::before { content: '▸'; color: var(--muted); }
  .s3-sug[open] > summary::before { content: '▾'; }
  .s3-sug-body { padding: 6px 0 2px; display: flex; flex-direction: column; gap: 5px; }
  .s3-sug-row { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; font-size: 12px; }
  .s3-score { font-variant-numeric: tabular-nums; color: var(--muted); min-width: 34px; }
  .s3-meter { min-width: 54px; max-width: 54px; }
  .s3-title { color: var(--text-secondary); overflow-wrap: anywhere; }
  .s3-terms { display: inline-flex; flex-wrap: wrap; gap: 2px; }
  .trace-save-row { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; margin-bottom: 12px; }
  .trace-save-row .meta { font-size: 12px; color: var(--muted); }
  .trace-stats > summary {
    cursor: pointer; list-style: none; display: flex; align-items: baseline; gap: 10px; flex-wrap: wrap;
  }
  .trace-stats > summary::-webkit-details-marker { display: none; }
  .trace-stats > summary::before { content: '▾'; color: var(--muted); font-size: 13px; }
  .trace-stats:not([open]) > summary::before { content: '▸'; }
  .trace-stats > summary h2 { display: inline; margin: 0; font-size: 16px; }
  .trace-stats > summary .hint { font-size: 12px; color: var(--muted); font-weight: 400; }
  .trace-meter { height: 6px; background: var(--grid); border-radius: 3px; overflow: hidden; min-width: 90px; }
  .trace-meter > div { height: 100%; background: var(--series-cp); }
  .trace-owner-row, .trace-assignee-row { cursor: pointer; }
  .trace-owner-row:hover td, .trace-assignee-row:hover td { background: var(--page); }
  .trace-group { border: 1px solid var(--border); border-radius: 8px; margin-bottom: 10px; background: var(--page); }
  .trace-group[open] { background: var(--surface-1); }
  .trace-group > summary {
    cursor: pointer; padding: 11px 14px; font-size: 14px; font-weight: 600; list-style: none;
    display: flex; align-items: center; gap: 12px; flex-wrap: wrap;
  }
  .trace-group > summary::-webkit-details-marker { display: none; }
  .trace-group > summary::before { content: '▸'; color: var(--muted); font-weight: 400; }
  .trace-group[open] > summary::before { content: '▾'; }
  .trace-group > summary .meta { font-size: 12px; font-weight: 400; color: var(--text-secondary); }
  .trace-group > summary .trace-meter { width: 110px; margin-left: auto; }
  .trace-reqs { padding: 0 14px 14px; display: flex; flex-direction: column; gap: 10px; }
  .trace-req { border-top: 1px solid var(--grid); padding-top: 10px; }
  .trace-req-head { display: flex; gap: 8px; flex-wrap: wrap; align-items: baseline; margin-bottom: 6px; }
  .trace-req-head .rid { font-size: 11.5px; color: var(--muted); font-family: ui-monospace, Menlo, monospace; }
  .trace-req-head .rtitle { font-size: 13px; font-weight: 600; }
  .trace-req-head .rmeta { font-size: 11.5px; color: var(--muted); }
  /* Marks a requirement showing under an owner it was moved to by hand, so the
     report's original Owner is still one glance away. */
  .trace-req-head .rmoved { font-size: 11px; color: var(--warning); white-space: nowrap;
                            background: color-mix(in srgb, var(--warning) 18%, transparent);
                            border-radius: 999px; padding: 1px 7px; }
  .trace-line { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; font-size: 12.5px; padding: 2px 0; }
  /* A ticket of this requirement that now sits under another owner: kept in place,
     dimmed, so the block explains why it looks thinner than its twin. */
  .trace-line.away { opacity: .55; }
  .trace-line.away .moved-to { font-size: 11.5px; color: var(--muted); }
  .trace-line .lane {
    font-size: 10.5px; letter-spacing: .04em; color: var(--muted); width: 42px; flex-shrink: 0;
  }
  .trace-key { text-decoration: none; color: var(--series-cp); font-family: ui-monospace, Menlo, monospace; font-size: 12px; }
  .trace-key:hover { text-decoration: underline; }
  .trace-title { color: var(--text-secondary); font-size: 12px; overflow-wrap: anywhere; }
  .trace-arrow { color: var(--muted); }
  .trace-gap { color: var(--critical); font-size: 11.5px; font-weight: 600; }
  .trace-na { color: var(--good); font-size: 11.5px; font-weight: 600; }
  .st { display: inline-block; font-size: 10.5px; font-weight: 600; border-radius: 9px; padding: 1px 7px; white-space: nowrap; }
  .st.done { background: color-mix(in srgb, var(--good) 18%, transparent); color: var(--good); }
  .st.progress { background: color-mix(in srgb, var(--warning) 22%, transparent); color: #8a6200; }
  .st.todo { background: color-mix(in srgb, var(--critical) 13%, transparent); color: var(--critical); }
  .issue-entry { border: 1px solid var(--border); border-radius: 8px; margin-bottom: 10px; background: var(--page); }
  .issue-entry[open] { background: var(--surface-1); }
  .issue-entry > summary {
    cursor: pointer; padding: 11px 14px; font-size: 14px; font-weight: 600;
    display: flex; align-items: baseline; gap: 10px; flex-wrap: wrap; list-style: none;
  }
  .issue-entry > summary::-webkit-details-marker { display: none; }
  .issue-entry > summary::before { content: '▸'; color: var(--muted); font-weight: 400; }
  .issue-entry[open] > summary::before { content: '▾'; }
  .issue-entry > summary .issue-date { font-size: 12px; font-weight: 400; color: var(--muted); margin-left: auto; }
  .issue-body { padding: 0 16px 16px; font-size: 13px; line-height: 1.7; }
  .issue-body p { margin: 0 0 12px; }
  .issue-body h4 { margin: 18px 0 6px; font-size: 13px; }
  .issue-body ul { margin: 0 0 12px; padding-left: 18px; }
  .issue-body li { margin-bottom: 5px; }
  .issue-body code {
    font-family: ui-monospace, Menlo, monospace; font-size: 12px;
    background: var(--page); border: 1px solid var(--grid); border-radius: 4px; padding: 0 4px;
  }
  .issue-lead { font-size: 14px; border-left: 2px solid var(--series-cp); padding-left: 12px; }
  .issue-table-wrap { overflow-x: auto; margin: 0 0 14px; }
  .issue-table { width: 100%; border-collapse: collapse; font-size: 12.5px; min-width: 520px; }
  .issue-table th, .issue-table td { text-align: left; padding: 9px 12px; border-bottom: 1px solid var(--grid); vertical-align: top; }
  .issue-table th { font-size: 11px; text-transform: uppercase; letter-spacing: .03em; color: var(--muted); font-weight: 600; white-space: nowrap; }
  .issue-table td:first-child { white-space: nowrap; font-weight: 600; }
  .issue-table tbody tr:last-child td { border-bottom: none; }
  .issue-table .verdict-miss { color: #c9781f; }
  .issue-table .verdict-extra { color: var(--critical); }
  .issue-figure { margin: 0 0 14px; overflow-x: auto; }
  .issue-figure svg { display: block; max-width: 100%; height: auto; min-width: 520px; margin: 0 auto; }
  .issue-figure figcaption { font-size: 12px; color: var(--text-secondary); margin-top: 6px; }
  .issue-tickets { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 14px; }
  .issue-tickets a {
    font-size: 12px; text-decoration: none; color: var(--text-primary);
    border: 1px solid var(--border); border-radius: 999px; padding: 3px 10px;
  }
  .issue-tickets a:hover { border-color: var(--series-cp); color: var(--series-cp); }
  .issue-tickets a span { color: var(--muted); }
  .issue-chips { display: flex; gap: 5px; flex-wrap: wrap; margin-bottom: 12px; }
  .issue-chip { font-size: 11.5px; padding: 2px 8px; border-radius: 4px; background: var(--page); color: var(--text-secondary); }
  .issue-chip.start { background: color-mix(in srgb, var(--warning) 20%, transparent); color: #8a6200; }
  .issue-chip.stop { background: color-mix(in srgb, var(--critical) 15%, transparent); color: var(--critical); }
  #panel-Stats section.card { position: relative; }
  #panel-Stats section.card > h2, #panel-Stats section.card h2.drag-title {
    cursor: grab; user-select: none;
  }
  #panel-Stats section.card > h2::before, #panel-Stats section.card h2.drag-title::before {
    content: '⠿'; color: var(--muted); font-size: 15px; margin-right: 8px; vertical-align: 1px;
  }
  #panel-Stats section.card.dragging { opacity: .45; }
  #panel-Stats section.card.drag-over-before { box-shadow: 0 -3px 0 0 var(--series-cp); }
  #panel-Stats section.card.drag-over-after { box-shadow: 0 3px 0 0 var(--series-cp); }
  .cards-hint {
    display: flex; align-items: center; gap: 10px; flex-wrap: wrap;
    color: var(--muted); font-size: 12px; margin: 0 0 12px;
  }
  .refresh-status {
    margin: 0 28px 12px; padding: 12px 16px; background: var(--surface-1);
    border: 1px solid var(--border); border-radius: 10px; font-size: 13px;
  }
  .refresh-status-head { display: flex; justify-content: space-between; align-items: baseline; gap: 12px; }
  .refresh-status-head .elapsed { color: var(--muted); font-size: 12px; font-variant-numeric: tabular-nums; }
  .refresh-progress { height: 6px; background: var(--grid); border-radius: 3px; margin-top: 8px; overflow: hidden; }
  .refresh-progress > div {
    height: 100%; width: 0; background: var(--series-cp); border-radius: 3px;
    transition: width .4s ease;
  }
  .refresh-progress.indeterminate > div { width: 35% !important; animation: refresh-slide 1.4s ease-in-out infinite; }
  @keyframes refresh-slide { 0% { margin-left: -35%; } 100% { margin-left: 100%; } }
  .refresh-status.done .refresh-progress > div { background: var(--good); }
  .refresh-status.failed .refresh-progress > div { background: var(--critical); }
  .refresh-status-actions { margin-top: 10px; display: flex; gap: 8px; flex-wrap: wrap; }
  .refresh-status-actions a { color: var(--series-cp); font-size: 12px; align-self: center; }
  .matrix-wrap { overflow-x: auto; }
  .matrix-table { width: 100%; border-collapse: collapse; font-size: 13px; }
  .matrix-table th, .matrix-table td {
    padding: 7px 10px; border-bottom: 1px solid var(--grid);
    text-align: right; white-space: nowrap; font-variant-numeric: tabular-nums;
  }
  .matrix-table th { color: var(--muted); font-weight: 600; font-size: 11px; text-transform: uppercase; letter-spacing: .03em; }
  .matrix-table th:first-child, .matrix-table td:first-child { text-align: left; color: var(--text-secondary); }
  .matrix-table td.matrix-total, .matrix-table tr.matrix-total-row td { font-weight: 700; }
  .matrix-table tr.matrix-total-row td { border-top: 1px solid var(--border); border-bottom: none; }
  .matrix-cell-clickable { cursor: pointer; }
  .matrix-cell-clickable:hover { background: var(--page); text-decoration: underline; }
  .matrix-zero { color: var(--muted); }
  .matrix-pct { color: var(--muted); font-size: 11px; }
  .matrix-dot { display: inline-block; width: 9px; height: 9px; border-radius: 2px; margin-right: 7px; vertical-align: middle; }
  .aging-ctl { align-items: center; }
  .aging-ctl-label { font-size: 11px; color: var(--muted); font-weight: 600; text-transform: uppercase; letter-spacing: .03em; margin-right: 2px; }
  .matrix-table td.aging-name { max-width: 240px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .matrix-table tr.aging-rest-row td { color: var(--muted); cursor: pointer; }
  .matrix-table tr.aging-rest-row:hover td { background: var(--page); }
  .matrix-table tr.aging-share-row td { border-bottom: none; }
  .aging-more { margin-top: 10px; }
  .trend-table-details { margin-top: 10px; }
  .trend-table-details summary { cursor: pointer; font-size: 13px; color: var(--text-secondary); }
  .trend-table { width: 100%; border-collapse: collapse; margin-top: 8px; font-size: 12px; }
  .trend-table th, .trend-table td { padding: 5px 8px; border-bottom: 1px solid var(--grid); text-align: right; white-space: nowrap; }
  .trend-table th:first-child, .trend-table td:first-child { text-align: left; }
  .feature-mini { display: flex; gap: 16px; margin-bottom: 16px; flex-wrap: wrap; }
  .feature-mini .stat-tile { flex: 1; min-width: 160px; }
  .chip-row { display: flex; gap: 6px; margin-bottom: 12px; flex-wrap: wrap; }
  .chip {
    background: var(--page); border: 1px solid var(--border); border-radius: 999px;
    padding: 5px 12px; font-size: 12px; color: var(--text-secondary); cursor: pointer;
  }
  .chip.active { background: var(--series-cp); border-color: var(--series-cp); color: #fff; }
  .pta-tabs { margin: 0 0 14px; }
  .fx-table { width: 100%; border-collapse: collapse; font-size: 13px; }
  .fx-table th { background: #0d2a6b; color: #fff; text-align: left; padding: 7px 8px; font-weight: 700; }
  .fx-table td { border: 1px solid var(--border); padding: 6px 8px; vertical-align: top; }
  .fx-table a { color: var(--series-cp); white-space: nowrap; }
  .fx-table td.cases span[data-fx-go] { color: var(--critical); font-weight: 700; cursor: pointer; white-space: nowrap; }
  .fx-table td.cases span[data-fx-go]:hover { text-decoration: underline; }
  .fx-table textarea { width: 100%; min-width: 220px; min-height: 52px; box-sizing: border-box; font: inherit; font-size: 12.5px; resize: vertical; }
  .fx-table textarea.dirty { border-color: var(--warning); background: color-mix(in srgb, var(--warning) 8%, transparent); }
  .fx-table .tag { font-size: 11px; color: var(--text-secondary); }
  .hd-bar { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; margin: 0 0 10px; }
  .hd-table { width: 100%; border-collapse: collapse; font-size: 13px; }
  .hd-table th { background: #0d2a6b; color: #fff; text-align: left; padding: 7px 8px; font-weight: 700; }
  .hd-table td { border: 1px solid var(--border); padding: 6px 8px; vertical-align: middle; }
  .hd-table td.cat { background: color-mix(in srgb, var(--series-cp) 10%, var(--surface-1)); color: #0d2a6b; font-weight: 700; }
  .hd-table td.item { font-weight: 600; }
  .hd-table td.pr-Highest, .hd-table td.tg-red { color: var(--critical); font-weight: 700; }
  .hd-table td.cases { text-align: center; white-space: nowrap; }
  .hd-table td.cases span[data-hd-go] { color: var(--critical); font-weight: 700; cursor: pointer; }
  .hd-table td.cases span[data-hd-go]:hover { text-decoration: underline; }
  .hd-table .imp div { margin: 1px 0; }
  .hd-table .imp .st { color: var(--text-secondary); }
  .hd-table .imp .em { color: var(--critical); font-weight: 700; }
  .hd-table a { color: var(--series-cp); white-space: nowrap; }
  .hd-table input[data-hd-k=item] { min-width: 230px; }
  .hd-table textarea[data-hd-k=impact] { min-width: 300px; }
  .hd-table tr.hidden-row td { opacity: .45; }
  .hh { margin-top: 28px; padding-top: 16px; border-top: 1px solid var(--border); }
  .hh details { margin-top: 12px; } .hh summary { cursor: pointer; font-weight: 700; font-size: 14px; margin-bottom: 6px; }
  .hh .hh-old { color: var(--text-secondary); text-decoration: line-through; }
  .hh .hh-what { white-space: pre-line; } .hh .hh-st { white-space: nowrap; }
  .hd-grp { margin: 14px 0 6px; font-size: 14px; font-weight: 700; display: flex; align-items: center; gap: 8px; }
  .hd-own { display: inline-block; padding: 1px 8px; border-radius: 9px; font-size: 11.5px; font-weight: 700; color: #fff; white-space: nowrap; }
  .hd-own.H { background: var(--critical); }
  .hd-own.M { background: var(--series-cp); }
  .hd-table .team { font-size: 11px; color: var(--text-secondary); }
  .hd-table input[type=text], .hd-table textarea, .hd-table select { width: 100%; box-sizing: border-box; font: inherit; font-size: 12.5px; }
  .hd-table textarea { min-height: 60px; resize: vertical; }
  .pta-head { display: flex; align-items: center; gap: 8px; margin: 0 0 10px; font-size: 15px; font-weight: 700; flex-wrap: wrap; }
  .pta .stat-row { margin-bottom: 14px; }
  .pta .stat-tile { padding: 12px 16px; min-width: 200px; cursor: pointer; }
  .pta .stat-tile:hover { border-color: var(--series-cp); }
  .pta .stat-tile .value { font-size: 26px; }
  .pta .stat-tile .value small { font-size: 15px; color: var(--text-secondary); font-weight: 500; }
  .pta [data-pta-f] { cursor: pointer; }
  .pta .sub [data-pta-f]:hover, .pta .value [data-pta-f]:hover { text-decoration: underline; }
  .pta-grid { display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 1.15fr) minmax(0, .9fr); gap: 16px; margin-bottom: 14px; }
  @media (max-width: 1150px) { .pta-grid { grid-template-columns: 1fr; } }
  .pta-grid > section.card { margin: 0; }
  .pta-sec { margin: 0 0 10px; }
  .pta-sec .lab { font-size: 13px; display: flex; gap: 8px; align-items: baseline; flex-wrap: wrap; }
  .pta-sec .lab b { font-weight: 600; }
  .pta-sec .lab .muted { color: var(--text-secondary); font-size: 12px; }
  .pta-bar { display: flex; height: 16px; border-radius: 3px; overflow: hidden; margin-top: 3px; background: var(--grid); }
  .pta-bar > span { display: flex; align-items: center; justify-content: center; color: #fff; font-size: 10.5px; font-weight: 700; min-width: 0; }
  .pta-bar > span:hover { filter: brightness(1.1); }
  .pta-leg { display: flex; gap: 14px; flex-wrap: wrap; font-size: 12px; color: var(--text-secondary); margin-top: 8px; }
  .pta-leg i { display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 4px; vertical-align: -1px; }
  .pta-lb table { font-size: 12.5px; }
  .pta-lb td { overflow-wrap: anywhere; }
  .pta-lb td.n { text-align: center; font-weight: 700; color: var(--critical); }
  .pta-lb a, .pta-list a { color: var(--series-cp); }
  .pta-act { margin: 0; padding-left: 1.2em; font-size: 13px; line-height: 1.55; }
  .pta-act li { margin: 0 0 6px; }
  .pta-concl { background: color-mix(in srgb, var(--series-cp) 12%, var(--surface-1)); border: 1px solid var(--border); border-radius: 8px;
               padding: 10px 14px; font-size: 13.5px; margin: 0 0 14px; }
  .pta-list .table-wrap { max-height: 560px; overflow: auto; }
  .pta-list table { font-size: 12.5px; }
  .pta-list td.rm { color: var(--text-secondary); max-width: 360px; }
  .pta-list .bugk { white-space: nowrap; display: block; }
  .pta-list .bugk small { color: var(--text-secondary); }
  .pta-own { display: inline-block; padding: 1px 7px; border-radius: 9px; font-size: 11px; font-weight: 700; color: #fff; white-space: nowrap; }
  .pta-fbar { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; margin: 0 0 8px; font-size: 13px; }
  .group-header {
    padding: 8px 10px; font-size: 12px; font-weight: 700; color: var(--text-secondary);
    background: var(--page); border-bottom: 1px solid var(--grid);
  }
  /* Two columns, two rows — the column order in overviewNotesColumns() fills it
     left-to-right, top-to-bottom. Stacks to one column on a phone. */
  .notes-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; align-items: start; }
  @media (max-width: 760px) { .notes-grid { grid-template-columns: 1fr; } }
  .notes-col {
    background: var(--page); border: 1px solid var(--border); border-radius: 10px;
    padding: 16px; min-height: 140px;
  }
  .notes-col h3 { margin: 0 0 10px; font-size: 14px; color: var(--text-primary); }
  .notes-col ul { margin: 0; padding-left: 18px; font-size: 13px; color: var(--text-primary); line-height: 1.6; }
  .notes-col ul li { margin-bottom: 4px; }
  .notes-html { font-size: 13px; color: var(--text-primary); line-height: 1.6; overflow-wrap: anywhere; }
  .notes-html ul, .notes-html ol { margin: 0; padding-left: 18px; }
  .notes-html li { margin-bottom: 4px; }
  .notes-html p { margin: 0 0 6px; }
  .notes-html a { color: var(--series-cp); }
  /* Pasted screenshots: never wider than the column, and clearly a block of their own. */
  .notes-html img, .notes-editor img { display: block; max-width: 100%; height: auto; margin: 6px 0;
                                       border: 1px solid var(--grid); border-radius: 4px; }
  .notes-editor img { cursor: pointer; }
  .notes-editor img.img-selected { outline: 2px solid var(--series-cp); outline-offset: 2px; }
  /* An author `display` beats the UA rule behind [hidden], so hiding these needs to be
     spelled out — otherwise the panel stays on screen after the editor closes. */
  .img-tools[hidden], .img-handle[hidden] { display: none !important; }

  /* ---- Audio handbook, scoped so it cannot touch the rest of the page ---- */
  .aguide {
    box-sizing:border-box;
    --bg:#0F1319;
    --panel:#161C25;
    --panel-2:#1D2530;
    --line: rgba(255,255,255,0.09);
    --text:#E9EDF3;
    --muted:#8C97A6;
    --accent:#49BFB4;
    --accent-soft: rgba(73,191,180,0.14);
    --amber:#E3A947;
    --amber-soft: rgba(227,169,71,0.14);
    --red:#E27860;
    --red-soft: rgba(226,120,96,0.14);
    --blue:#6FA8E0;
    --blue-soft: rgba(111,168,224,0.14);
    --good:#6FCB92;
    --good-soft: rgba(111,203,146,0.14);
    
    
  }
  @media (prefers-color-scheme: light){  :root:not([data-theme="dark"]) .aguide {
      --bg:#F5F3EF; --panel:#FFFFFF; --panel-2:#FBF9F5;
      --line: rgba(20,20,20,0.10);
      --text:#1B1F27; --muted:#5C6472;
      --accent:#1E8A7F; --accent-soft: rgba(30,138,127,0.10);
      --amber:#B9791E; --amber-soft: rgba(185,121,30,0.10);
      --red:#C24E3A; --red-soft: rgba(194,78,58,0.10);
      --blue:#3A6FA8; --blue-soft: rgba(58,111,168,0.10);
      --good:#2C8F5A; --good-soft: rgba(44,143,90,0.10);
    }
  }
  :root[data-theme="light"] .aguide {
    --bg:#F5F3EF; --panel:#FFFFFF; --panel-2:#FBF9F5;
    --line: rgba(20,20,20,0.10);
    --text:#1B1F27; --muted:#5C6472;
    --accent:#1E8A7F; --accent-soft: rgba(30,138,127,0.10);
    --amber:#B9791E; --amber-soft: rgba(185,121,30,0.10);
    --red:#C24E3A; --red-soft: rgba(194,78,58,0.10);
    --blue:#3A6FA8; --blue-soft: rgba(58,111,168,0.10);
    --good:#2C8F5A; --good-soft: rgba(44,143,90,0.10);
  }
  .aguide * {box-sizing:border-box;}
  .aguide {
    background:var(--bg); color:var(--text);
    font-family:'Noto Sans TC','PingFang TC','Microsoft JhengHei',sans-serif;
    line-height:1.7; font-size:15.5px;
    
  }
  .aguide .ag-mono {font-family:'JetBrains Mono',monospace;}
  .aguide a {color:inherit;}
  .aguide h1, .aguide h2, .aguide h3, .aguide h4 {font-weight:700; margin:0 0 .5em; letter-spacing:.01em;}
  .aguide p {margin:0 0 1em;}
  .aguide /* ---- layout ---- */
  .shell {display:grid; grid-template-columns: 232px 1fr; max-width:1180px; margin:0 auto;}
  .aguide .side {
    position:sticky; top: calc(64px + env(safe-area-inset-top,0px));
    align-self:start; height: calc(100vh - 64px - env(safe-area-inset-top,0px));
    overflow:auto; padding:28px 18px 40px 24px;
  }
  .aguide .side nav a {
    display:block; padding:7px 10px; margin-bottom:2px; border-radius:8px;
    font-size:13.5px; color:var(--muted); text-decoration:none; border-left:2px solid transparent;
  }
  .aguide .side nav a:hover {color:var(--text); background:var(--panel-2);}
  .aguide .side .grp-label {font-size:11px; text-transform:uppercase; letter-spacing:.08em; color:var(--muted); margin:18px 0 6px 10px; opacity:.7;}
  .aguide .side .grp-label:first-child {margin-top:0;}
  .aguide header.top {
    position:sticky; top:0; z-index:40; background:color-mix(in srgb, var(--bg) 88%, transparent);
    backdrop-filter: blur(10px); border-bottom:1px solid var(--line);
    padding: calc(14px + env(safe-area-inset-top,0px)) 24px 14px;
  }
  .aguide header.top .bar {display:flex; align-items:center; justify-content:space-between; max-width:1180px; margin:0 auto;}
  .aguide header.top .brand {display:flex; align-items:center; gap:10px; font-weight:700; font-size:14.5px;}
  .aguide header.top .brand .dot {width:9px;height:9px;border-radius:50%; background:var(--accent); box-shadow:0 0 0 4px var(--accent-soft);}
  .aguide header.top .mobilenav {display:none;}
  .aguide main {padding: 30px 30px 100px; min-width:0;}
  .aguide section {margin-bottom:64px; scroll-margin-top:80px;}
  .aguide section > .ag-eyebrow {color:var(--accent); font-size:12.5px; font-weight:600; letter-spacing:.06em; margin-bottom:6px;}
  .aguide section > h2 {font-size:26px;}
  .aguide section > .ag-lede {color:var(--muted); font-size:15px; max-width:640px; margin-bottom:26px;}
  .aguide .ag-hero {padding:52px 0 20px;}
  .aguide .ag-hero h1 {font-size:clamp(28px,4vw,42px); line-height:1.25; max-width:680px;}
  .aguide .ag-hero .ag-sub {color:var(--muted); font-size:16px; max-width:600px; margin-top:14px;}
  .aguide .ag-hero .ag-tags {display:flex; gap:8px; flex-wrap:wrap; margin-top:22px;}
  .aguide .ag-tag {font-family:'JetBrains Mono',monospace; font-size:11.5px; padding:5px 10px; border-radius:6px; background:var(--panel-2); border:1px solid var(--line); color:var(--muted);}
  .aguide .ag-card {background:var(--panel); border:1px solid var(--line); border-radius:14px; padding:20px 22px;}
  .aguide .ag-grid2 {display:grid; grid-template-columns:1fr 1fr; gap:14px;}
  .aguide .grid3 {display:grid; grid-template-columns:repeat(3,1fr); gap:14px;}
  .aguide /* ---- architecture diagram ---- */
  .ag-arch-wrap {display:flex; gap:22px; align-items:flex-start;}
  .aguide .ag-arch-chain {flex:1; display:flex; flex-direction:column; align-items:stretch; gap:0;}
  .aguide .ag-arch-box {
    background:var(--panel); border:1px solid var(--line); border-radius:12px;
    padding:13px 16px; position:relative;
  }
  .aguide .ag-arch-box .ag-t {font-weight:700; font-size:14.5px;}
  .aguide .ag-arch-box .ag-d {color:var(--muted); font-size:12.5px; margin-top:2px;}
  .aguide .ag-arch-box.ag-sw {border-left:3px solid var(--accent);}
  .aguide .ag-arch-box.ag-hw {border-left:3px solid var(--amber);}
  .aguide .ag-arrow-down {text-align:center; color:var(--muted); font-size:15px; padding:5px 0; opacity:.6;}
  .aguide .ag-amp-row {display:flex; gap:10px;}
  .aguide .ag-amp-row .ag-arch-box {flex:1;}
  .aguide .ag-vcpu-box {
    width:230px; flex-shrink:0; background:var(--panel-2); border:1px dashed var(--red);
    border-radius:12px; padding:16px; position:sticky; top:120px;
  }
  .aguide .ag-vcpu-box .ag-t {font-weight:700; color:var(--red); font-size:14px; margin-bottom:6px;}
  .aguide .ag-vcpu-box ul {margin:8px 0 0; padding-left:18px; font-size:12.5px; color:var(--muted);}
  .aguide .ag-vcpu-box li {margin-bottom:5px;}
  @media (max-width:860px){  .aguide .ag-arch-wrap {flex-direction:column;}
  .aguide .ag-vcpu-box {width:100%; position:static;}
  }
  .aguide /* ---- components accordion ---- */
  details.ag-comp {
    background:var(--panel); border:1px solid var(--line); border-radius:12px;
    margin-bottom:10px; overflow:hidden;
  }
  .aguide details.ag-comp summary {
    list-style:none; cursor:pointer; padding:14px 18px; display:flex; align-items:center; gap:12px;
    font-weight:600; font-size:14.5px;
  }
  .aguide details.ag-comp summary::-webkit-details-marker {display:none;}
  .aguide details.ag-comp summary::before {content:"+"; color:var(--accent); font-family:'JetBrains Mono',monospace; width:16px; flex-shrink:0;}
  .aguide details.ag-comp[open] summary::before {content:"–";}
  .aguide details.ag-comp .ag-id {font-family:'JetBrains Mono',monospace; font-size:11px; color:var(--muted); font-weight:400;}
  .aguide details.ag-comp .ag-body {padding:0 18px 18px 46px; color:var(--muted); font-size:13.8px;}
  .aguide details.ag-comp .ag-body b {color:var(--text);}
  .aguide details.ag-comp .ag-body .ag-row {margin-bottom:8px;}
  .aguide /* ---- scenario cards ---- */
  .ag-scenario {background:var(--panel); border:1px solid var(--line); border-radius:12px; padding:18px 20px; margin-bottom:12px;}
  .aguide .ag-scenario .ag-name {font-weight:700; font-size:15px; margin-bottom:8px;}
  .aguide .ag-flow {display:flex; flex-wrap:wrap; align-items:center; gap:6px; font-family:'JetBrains Mono',monospace; font-size:12px; margin-bottom:10px;}
  .aguide .ag-flow .ag-step {background:var(--panel-2); border:1px solid var(--line); border-radius:7px; padding:4px 9px;}
  .aguide .ag-flow .ag-sep {color:var(--muted);}
  .aguide .ag-scenario p {color:var(--muted); font-size:13.8px; margin:0;}
  .aguide /* ---- ducking explain ---- */
  .ag-concept {display:grid; grid-template-columns:1fr 1fr; gap:14px;}
  @media (max-width:760px){  .aguide .ag-concept {grid-template-columns:1fr;}}
  .aguide .ag-concept .ag-card h4 {font-size:14.5px; color:var(--accent); margin-bottom:8px;}
  .aguide .ag-concept .ag-card p {font-size:13.8px; color:var(--muted); margin-bottom:0;}
  .aguide /* ---- issues section ---- */
  .ag-stat-bar {display:flex; gap:10px; flex-wrap:wrap; margin-bottom:26px;}
  .aguide .ag-stat {background:var(--panel); border:1px solid var(--line); border-radius:10px; padding:10px 14px; min-width:96px;}
  .aguide .ag-stat .ag-n {font-family:'JetBrains Mono',monospace; font-weight:600; font-size:20px;}
  .aguide .ag-stat .ag-l {font-size:11.5px; color:var(--muted); margin-top:2px;}
  .aguide .ag-topic-block {margin-bottom:30px;}
  .aguide .ag-topic-head {display:flex; align-items:baseline; gap:10px; margin-bottom:10px; border-bottom:1px solid var(--line); padding-bottom:8px;}
  .aguide .ag-topic-head h3 {font-size:17px; margin:0;}
  .aguide .ag-topic-head .ag-count {font-family:'JetBrains Mono',monospace; font-size:12px; color:var(--muted);}
  .aguide .ag-topic-note {font-size:12.8px; color:var(--muted); margin:-4px 0 12px;}
  .aguide details.ag-issue {background:var(--panel); border:1px solid var(--line); border-radius:11px; margin-bottom:8px;}
  .aguide details.ag-issue summary {
    list-style:none; cursor:pointer; padding:12px 16px; display:flex; align-items:center; gap:10px; flex-wrap:wrap;
  }
  .aguide details.ag-issue summary::-webkit-details-marker {display:none;}
  .aguide details.ag-issue summary .ag-num {font-family:'JetBrains Mono',monospace; font-size:11.5px; color:var(--muted); flex-shrink:0;}
  .aguide details.ag-issue summary .ag-ask {font-size:13.8px; font-weight:500; flex:1; min-width:200px;}
  .aguide details.ag-issue .ag-body {padding:0 16px 16px 40px; font-size:13.5px; color:var(--muted);}
  .aguide details.ag-issue .ag-body .ag-jira {margin-top:8px; font-family:'JetBrains Mono',monospace; font-size:11.5px; opacity:.75;}
  .aguide .ag-pill {
    font-family:'JetBrains Mono',monospace; font-size:10.5px; padding:3px 9px; border-radius:20px; flex-shrink:0;
    white-space:nowrap;
  }
  .aguide .ag-pill.ag-good {background:var(--good-soft); color:var(--good);}
  .aguide .ag-pill.ag-amber {background:var(--amber-soft); color:var(--amber);}
  .aguide .ag-pill.ag-red {background:var(--red-soft); color:var(--red);}
  .aguide .ag-pill.ag-blue {background:var(--blue-soft); color:var(--blue);}
  .aguide /* ---- glossary ---- */
  .ag-gloss {display:grid; grid-template-columns:repeat(3,1fr); gap:2px 20px;}
  @media (max-width:760px){  .aguide .ag-gloss {grid-template-columns:1fr 1fr;}}
  @media (max-width:480px){  .aguide .ag-gloss {grid-template-columns:1fr;}}
  .aguide .ag-gloss .ag-g {padding:8px 0; border-bottom:1px solid var(--line); font-size:13px;}
  .aguide .ag-gloss .ag-g b {font-family:'JetBrains Mono',monospace; color:var(--accent); font-weight:600;}
  .aguide footer {color:var(--muted); font-size:12px; text-align:center; padding:30px; border-top:1px solid var(--line);}

  @media (max-width:900px){  .aguide .shell {grid-template-columns:1fr;}
  .aguide .side {display:none;}
  .aguide header.top .mobilenav {
      display:flex; gap:6px; overflow-x:auto; margin-top:12px; padding-bottom:2px;
      -webkit-overflow-scrolling:touch;
    }
  .aguide header.top .mobilenav a {
      flex-shrink:0; font-size:12.5px; color:var(--muted); text-decoration:none;
      padding:6px 11px; background:var(--panel-2); border-radius:20px; border:1px solid var(--line);
    }
  .aguide main {padding:24px 18px 80px;}
  .aguide .ag-grid2, .aguide .grid3 {grid-template-columns:1fr;}
  }

  /* Card-embedded overrides: the guide loses its sidebar and sticky page header, and
     the section nav becomes a chip row at the top of the card. */
  .aguide { padding: 0; border-radius: 10px; }
  .aguide .ag-shell { grid-template-columns: 1fr; max-width: none; }
  .aguide .ag-side { display: none; }
  .aguide main { padding: 0; }
  .aguide .ag-hero { padding: 4px 0 8px; }
  .aguide section { margin-bottom: 44px; scroll-margin-top: 16px; }
  .aguide section:last-child { margin-bottom: 8px; }
  .aguide .ag-vcpu-box { position: static; }
  .aguide-nav { display: flex; gap: 6px; overflow-x: auto; padding-bottom: 10px; margin-bottom: 14px;
                border-bottom: 1px solid var(--line); }
  .aguide-nav a { flex-shrink: 0; font-size: 12.5px; color: var(--muted); text-decoration: none;
                  padding: 5px 11px; background: var(--panel-2); border-radius: 20px; border: 1px solid var(--line); }
  .aguide-nav a:hover { color: var(--text); }

  .img-tools { position: absolute; z-index: 40; display: flex; align-items: center; gap: 6px;
               background: var(--surface-1); border: 1px solid var(--border); border-radius: 8px;
               padding: 6px 10px; box-shadow: 0 6px 18px rgba(0,0,0,.14); font-size: 12px; }
  .img-tools .lbl { color: var(--muted); }
  .img-tools .val { color: var(--text-secondary); font-variant-numeric: tabular-nums; min-width: 34px; }
  .img-tools input[type=range] { width: 110px; accent-color: var(--series-cp); }
  .img-handle { position: absolute; z-index: 41; width: 16px; height: 16px; box-sizing: border-box;
                background: var(--series-cp); border: 2px solid var(--surface-1); border-radius: 3px;
                cursor: nwse-resize; touch-action: none; }
  .img-handle.dragging { transform: scale(1.15); }
  @media (max-width: 560px) { .img-tools { flex-wrap: wrap; max-width: calc(100vw - 32px); } }
  .notes-editor {
    min-height: 150px; max-height: 320px; overflow-y: auto; background: var(--surface-1);
    border: 1px solid var(--border); border-radius: 6px; padding: 8px 10px; font-size: 13px;
    color: var(--text-primary); line-height: 1.6; outline: none; overflow-wrap: anywhere;
  }
  .notes-editor:focus { border-color: var(--series-cp); }
  .notes-editor ul, .notes-editor ol { margin: 0; padding-left: 18px; }
  .notes-editor li { margin-bottom: 4px; }
  .notes-editor a { color: var(--series-cp); }
  .notes-toolbar {
    grid-column: 1/-1; display: flex; gap: 4px; flex-wrap: wrap; align-items: center;
    padding: 6px; border: 1px solid var(--border); border-radius: 8px; background: var(--page);
  }
  .notes-toolbar button {
    background: var(--surface-1); border: 1px solid var(--border); border-radius: 6px;
    min-width: 30px; height: 28px; padding: 0 8px; cursor: pointer; color: var(--text-primary); font-size: 12px;
  }
  .notes-toolbar button:hover { border-color: var(--series-cp); }
  .notes-toolbar button.swatch { width: 26px; min-width: 26px; padding: 0; }
  .notes-toolbar .sep { width: 1px; height: 18px; background: var(--border); margin: 0 4px; }
  /* One toolbar per note, inside the box it edits. A single toolbar for the whole
     panel was off-screen by the time anyone had scrolled to the note they wanted, and
     a sticky one still left you hunting for it. It appears on focus, so 66 rows are
     not 66 toolbars; mousedown is prevented on it, so the focus — and the selection —
     stay in the editor while a button is pressed. */
  .sch-note { position: relative; }
  /* Floated above the box rather than placed in the flow: a toolbar that takes space
     when it appears pushes the Save button out from under the pointer between mousedown
     and mouseup, and the click never lands. Absolute positioning means showing and
     hiding it changes no geometry at all. */
  .sch-note > .notes-toolbar {
    display: none; position: absolute; bottom: 100%; left: 0; margin-bottom: 4px; z-index: 5;
    background: var(--surface-1); box-shadow: 0 2px 8px rgba(0, 0, 0, .14);
  }
  .sch-note:focus-within > .notes-toolbar { display: flex; }
  :root[data-theme="dark"] .sch-note > .notes-toolbar { box-shadow: 0 2px 10px rgba(0, 0, 0, .6); }
  @media (prefers-color-scheme: dark) {
    :root:where(:not([data-theme="light"])) .sch-note > .notes-toolbar { box-shadow: 0 2px 10px rgba(0, 0, 0, .6); }
  }
  .notes-col textarea {
    width: 100%; min-height: 140px; resize: vertical; background: var(--surface-1);
    border: 1px solid var(--border); border-radius: 6px; padding: 8px; font-size: 13px;
    color: var(--text-primary); font-family: inherit; box-sizing: border-box;
  }
  .notes-empty { color: var(--muted); font-size: 13px; font-style: italic; }
  .btn {
    background: var(--surface-1); border: 1px solid var(--border); border-radius: 8px;
    padding: 6px 14px; cursor: pointer; color: var(--text-primary); font-size: 13px;
  }
  .btn:hover { border-color: var(--series-cp); }
  .btn.primary { background: var(--series-cp); border-color: var(--series-cp); color: #fff; }
  .btn.small { padding: 6px 9px; font-size: 13px; }
</style>
</head>
<body>
<div class="topbar">
<header>
  <h1 id="headerTitle"></h1>
  <p id="headerSubtitle"></p>
  <p style="margin-top:4px; font-weight:600;" id="headerUpdatedAt"></p>
</header>
<div class="toggle-row">
  <button class="refresh-toggle" id="headerTokenBtn" data-i18n="header_token_button"></button>
  <button class="refresh-toggle" id="refreshDataBtn" data-i18n="refresh_data_button"></button>
  <span class="share-wrap">
    <button class="share-toggle" id="shareTabBtn" data-i18n="share_button"></button>
    <div class="share-pop" id="sharePop" hidden>
      <h4 id="shareHeading"></h4>
      <input type="text" id="shareUrl" readonly>
      <div class="share-row">
        <input type="checkbox" id="shareAll">
        <label for="shareAll" data-i18n="share_all_tabs"></label>
      </div>
      <p class="share-note" data-i18n="share_note"></p>
      <div class="share-actions">
        <button type="button" class="btn small" id="shareCopyBtn" data-i18n="share_copy"></button>
      </div>
    </div>
  </span>
  <button class="lang-toggle" id="langToggle">中文 / EN</button>
  <button class="theme-toggle" id="themeToggle">🌓 Theme</button>
</div>
</div>
<div class="refresh-status" id="refreshStatus" hidden>
  <div class="refresh-status-head">
    <span id="refreshStatusText"></span>
    <span class="elapsed" id="refreshStatusElapsed"></span>
  </div>
  <div class="refresh-progress" id="refreshProgress"><div id="refreshProgressBar"></div></div>
  <div class="refresh-status-actions" id="refreshStatusActions"></div>
</div>
<nav class="tabs" id="tabs">
  <button data-tab="Stats" data-i18n-tab="stats" class="active">Stats</button>
  <button data-tab="overview" data-i18n-tab="overview">Overview</button>
  <button data-tab="Bug" data-i18n-tab="bug">Bug</button>
  <button data-tab="Audio" data-i18n-tab="audio">Audio</button>
  <button data-tab="Pretest" data-i18n-tab="pretest">Pretest</button>
  <button data-tab="VehicleTest" data-i18n-tab="vehicle">Vehicle Test</button>
  <button data-tab="Traceability" data-i18n-tab="traceability">Traceability</button>
  <button data-tab="Schedule" data-i18n-tab="schedule">Schedule</button>
  <button data-tab="QnA" data-i18n-tab="qna">Q&amp;A</button>
  <button data-tab="Compare" data-i18n-tab="compare">Compare</button>
  <button data-tab="Knowledge" data-i18n-tab="knowledge">Knowledge</button>
  <button data-tab="Design" data-i18n-tab="design">Architecture</button>
</nav>
<main>

  <div class="panel" id="panel-overview">
    <div class="stat-row" id="completionTiles"></div>

    <section class="card">
      <h2 data-i18n="ov_subfeature_heading"></h2>
      <div style="display:flex; gap:24px; flex-wrap:wrap;">
        <div style="flex:1; min-width:280px;">
          <h3 style="margin:0 0 4px; font-size:14px;">CarPlay</h3>
          <p class="caption" id="subFeatureBarsCaption-CarPlay"></p>
          <div id="subFeatureBars-CarPlay"></div>
        </div>
        <div style="flex:1; min-width:280px;">
          <h3 style="margin:0 0 4px; font-size:14px;">Android Auto</h3>
          <p class="caption" id="subFeatureBarsCaption-AndroidAuto"></p>
          <div id="subFeatureBars-AndroidAuto"></div>
        </div>
        <div style="flex:1; min-width:280px;">
          <h3 style="margin:0 0 4px; font-size:14px;">iPod</h3>
          <p class="caption" id="subFeatureBarsCaption-iPod"></p>
          <div id="subFeatureBars-iPod"></div>
        </div>
      </div>
    </section>

    <section class="card">
      <h2 data-i18n="ov_assignee_heading"></h2>
      <p class="caption" data-i18n="team_map_note"></p>
      <div id="assigneeBarsContainer" style="display:grid; grid-template-columns:repeat(auto-fill, minmax(260px, 1fr)); gap:24px;"></div>
    </section>

    <section class="card">
      <h2 data-i18n="ov_list_heading"></h2>
      <p class="caption" id="missingCaption"></p>
      <div class="filters">
        <select id="missingSweFilter">
          <option value="" data-i18n="all_swe"></option>
          <option value="SWE2">SWE2</option>
          <option value="SWE3">SWE3</option>
          <option value="SWE5">SWE5</option>
        </select>
        <select id="missingFeatureFilter">
          <option value="" data-i18n="all_feature"></option>
          <option value="CarPlay">CarPlay</option>
          <option value="Android Auto">Android Auto</option>
          <option value="iPod">iPod</option>
        </select>
        <select id="missingStatusFilter">
          <option value="" data-i18n="all_status"></option>
          <option value="done" data-i18n="status_done"></option>
          <option value="not-done" data-i18n="status_not_done"></option>
        </select>
        <select id="missingLabelFilter">
          <option value="" data-i18n="all_label_bucket"></option>
          <option value="ASW-R2">ASW-R2</option>
          <option value="ASW-R3 (不含CPAA 0830)" data-i18n="label_bucket_asw_r3"></option>
          <option value="CPAA0830">CPAA0830</option>
          <option value="三者皆無" selected data-i18n="label_bucket_none"></option>
        </select>
        <select id="missingSubFeatureFilter">
          <option value="" data-i18n="all_subfeature"></option>
        </select>
        <select id="missingAssigneeFilter">
          <option value="" data-i18n="all_assignee"></option>
        </select>
        <input type="text" id="missingSearch" data-i18n-placeholder="search_placeholder">
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr>
            <th data-sort="key">Key</th><th data-sort="swe">SWE</th><th data-sort="feature" data-i18n="th_feature"></th>
            <th data-sort="subFeature" data-i18n="th_subfeature"></th><th data-sort="assignee" data-i18n="th_assignee"></th>
            <th data-sort="status" data-i18n="th_status"></th><th data-sort="labelBucket" data-i18n="th_label_bucket"></th><th data-sort="summary" data-i18n="th_summary"></th>
          </tr></thead>
          <tbody id="missingTbody"></tbody>
        </table>
      </div>
    </section>
  </div>

  <div class="panel active" id="panel-Stats"></div>
  <div class="panel" id="panel-Bug"></div>
  <div class="panel" id="panel-Audio"></div>
  <div class="panel" id="panel-Pretest"></div>
  <div class="panel" id="panel-VehicleTest"></div>
  <div class="panel" id="panel-Traceability"></div>
  <div class="panel" id="panel-Schedule"></div>
  <div class="panel" id="panel-QnA"></div>
  <div class="panel" id="panel-Compare"></div>
  <div class="panel" id="panel-Knowledge"></div>
  <div class="panel" id="panel-Design"></div>

</main>

<script>
const RAW = __DATA_JSON__;
const UPDATED_AT = "__UPDATED_AT__";
const DATA = RAW.tickets;
const BUGS = RAW.bugs;
const AUDIO = RAW.audio;
const PRETEST = RAW.pretest;
// The Facets / PCTS case results for the round whose workbooks are in the repo.
// null until build_pretest.py has run, and the Pretest tab copes with that.
const PRETEST_CASES = RAW.pretest_cases || null;
// Open Pretest bugs at each Monday 00:00 before the daily snapshots began — see
// pretest_trend_backfill.json. null when the file is absent.
const PT_BACKFILL = RAW.pretest_backfill || null;
const HISTORY = RAW.history || {};
const TRACE = RAW.traceability || null;
const TRACE_NOTES = Object.assign({ updated_at: null, updated_by: null, confirmed: {}, comments: {}, owners: {}, na: {} },
                                  RAW.traceability_notes || {});
const OVERVIEW_NOTES = RAW.overview_notes || { updated_at: null, updated_by: null, development_status: '', certification_status: '', risk: '' };
const BUG_COMMENTS = Object.assign({ updated_at: null, updated_by: null, comments: {} },
                                   RAW.bug_comments || {});
const BUG_FLAGS = (RAW.bug_flags && RAW.bug_flags.flags) || {};
function bugFlagBadge(key) {
  const f = BUG_FLAGS[key];
  const risk = bugRiskBadge(key);
  if (!f) return risk;
  const tip = (f.rank ? '#' + f.rank + ' ' : '') + (f.note || '');
  return ` <span class="badge prio-flag" title="${esc(tip)}">${esc(f.label || 'Priority')}${f.rank ? ' #' + f.rank : ''}</span>` + risk;
}

// --- Risk marks --------------------------------------------------------------------
// Set from the Pretest bug board's ticket dialog; shown as a red "⚠ Risk" badge next
// to the key everywhere a bug key is listed (bugFlagBadge carries it, so every place
// that shows the Priority flag shows this too). bug_risks.json:
// { updated_at, updated_by, risks: { key: { by, at } } }. The reason lives in the
// ticket's dashboard notes (bug_comments.json); a risk card shows the newest one.
const GITHUB_BUG_RISKS_PATH = 'bug_risks.json';
const BUG_RISKS = Object.assign({ updated_at: null, updated_by: null, risks: {} }, RAW.bug_risks || {});
function bugIsRisk(key) { return !!(BUG_RISKS.risks || {})[key]; }
function bugRiskBadge(key) {
  const r = (BUG_RISKS.risks || {})[key];
  if (!r) return '';
  return ` <span class="badge risk-flag" title="${esc(t('risk_tip', r.by || '?', (r.at || '').slice(0, 10)))}">${esc(t('risk_badge'))}${r.label ? ' · ' + esc(r.label) : ''}</span>`;
}
// The tags shown beside a key (yellow flag label such as "AA design", and the risk tag),
// so a bug-list search for a tag lists every ticket carrying it.
function bugTagText(key) { return (((BUG_FLAGS[key] || {}).label || '') + ' ' + bugRiskLabel(key)).toLowerCase(); }
function bugFlagLabel(key) { const f = BUG_FLAGS[key]; return f ? (f.label || 'Priority') : ''; }
function bugHasTopicFlag(key) { const g = bugFlagLabel(key); return !!g && g !== 'Priority'; }
function bugFlagLabels() { return [...new Set(Object.keys(BUG_FLAGS).map(bugFlagLabel))].sort(); }
function bugRiskLabel(key) { const r = (BUG_RISKS.risks || {})[key]; return (r && r.label) || ''; }
function bugRiskLabels() {
  return [...new Set(Object.values(BUG_RISKS.risks || {}).map(r => r.label).filter(Boolean))].sort();
}
async function refreshBugRisks() {
  try {
    const resp = await fetch(`https://raw.githubusercontent.com/${GITHUB_REPO}/main/${GITHUB_BUG_RISKS_PATH}?t=${Date.now()}`, { cache: 'no-store' });
    if (!resp.ok) return false;
    const fresh = await resp.json();
    if (!fresh || typeof fresh !== 'object') return false;
    // raw.githubusercontent is CDN-cached; never step back to an older copy.
    if (BUG_RISKS.updated_at && (!fresh.updated_at || new Date(fresh.updated_at) <= new Date(BUG_RISKS.updated_at))) return false;
    Object.assign(BUG_RISKS, { risks: fresh.risks || {}, updated_at: fresh.updated_at, updated_by: fresh.updated_by });
    return true;
  } catch (e) { return false; }
}
// Sets (on=true) or clears one ticket's mark: GET, change that one key, PUT — so two
// people marking different tickets merge instead of overwriting each other. `label` is
// the free-text risk tag; '' removes it. Re-saving keeps who marked it and when.
async function commitBugRisk(key, on, label) {
  const token = getGithubToken(false);
  if (!token) { alert(t('risk_need_token')); return false; }
  const apiBase = `https://api.github.com/repos/${GITHUB_REPO}/contents/${GITHUB_BUG_RISKS_PATH}`;
  const hdr = { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' };
  try {
    for (let attempt = 0; attempt < 2; attempt++) {
      const getResp = await fetch(apiBase + '?ref=main&t=' + Date.now(), { headers: hdr, cache: 'no-store' });
      let sha, remote = { risks: Object.assign({}, BUG_RISKS.risks) };
      if (getResp.ok) {
        const meta = await getResp.json();
        sha = meta.sha;
        try { remote = JSON.parse(decodeURIComponent(escape(atob((meta.content || '').replace(/\n/g, ''))))); }
        catch (e) { remote = {}; }
      } else if (getResp.status !== 404) {
        throw new Error(ghErr('GET', getResp.status));
      }
      const risks = Object.assign({}, remote.risks || {});
      const who = traceUserName(false) || t('notes_meta_unknown');
      if (on) {
        const prev = risks[key];
        const mark = prev ? { by: prev.by, at: prev.at } : { by: who, at: new Date().toISOString() };
        const tag = (label === undefined ? (prev && prev.label) : label) || '';
        if (tag.trim()) mark.label = tag.trim();
        risks[key] = mark;
      } else delete risks[key];
      const payload = { updated_at: new Date().toISOString(), updated_by: who, risks };
      const b64 = btoa(unescape(encodeURIComponent(JSON.stringify(payload, null, 2))));
      const putResp = await fetch(apiBase, {
        method: 'PUT',
        headers: Object.assign({ 'Content-Type': 'application/json' }, hdr),
        body: JSON.stringify({ message: 'Update bug risk marks via dashboard', content: b64, sha, branch: 'main' }),
      });
      if (putResp.status === 409 && attempt === 0) continue;
      if (!putResp.ok) throw new Error(ghErr('PUT', putResp.status, (await putResp.text()).slice(0, 200)));
      Object.assign(BUG_RISKS, payload);
      return true;
    }
    return false;
  } catch (err) {
    alert(t('risk_save_error', String((err && err.message) || err)));
    return false;
  }
}
// The other tabs' lists after a mark changes. The Pretest tab is redrawn by its own
// caller, which knows whether a dialog is open on it.
function rerenderRiskLists() {
  try { renderBugPanel(); } catch (e) { /* tab not built yet */ }
  try { renderAudioPanel(); } catch (e) { /* tab not built yet */ }
  try { renderComparePanel(); } catch (e) { /* tab not built yet */ }
}
const WATCH = RAW.watch || [];
// Clarification questions ThunderSoft raised against our requirement documents.
// Their Jira status barely moves, so the real state of each one lives in
// qna_notes.json beside the comments — see QNA_NOTES below.
const AUDIO_CATS = Object.assign({ updated_at: null, updated_by: null, options: [], cats: {} },
                                 RAW.audio_categories || {});
const SCHEDULE = RAW.schedule || null;
const SCHED_NOTES = Object.assign({ updated_at: null, updated_by: null, state: {}, notes: {}, comments: {} },
                                  RAW.schedule_notes || {});
const QNA = RAW.qna || [];
const QNA_NOTES = Object.assign({ updated_at: null, updated_by: null, status: {}, comments: {} },
                                RAW.qna_notes || {});

// --- Per-assignee team corrections -------------------------------------------------
// build_data.py has already applied these when it stamped each ticket's team, so on a
// fresh build the map below is confirmation rather than correction. It is applied again
// here so that saving a change takes effect on the spot, instead of after the nightly
// rebuild — which is the whole point of being able to edit it from the page.
const TEAM_OVERRIDES = Object.assign({ updated_at: null, updated_by: null, teams: {} },
                                     RAW.team_overrides || {});
const GITHUB_TEAM_OVERRIDES_PATH = 'team_overrides.json';

// The frozen plan. `active` is the one being tracked against; `archive` keeps every
// earlier freeze, so re-freezing is a new version rather than destroying the record of
// what was promised before.
const FORECAST_BASELINE = Object.assign({ updated_at: null, updated_by: null, active: null, archive: [] },
                                        RAW.forecast_baseline || {});
const GITHUB_FORECAST_BASELINE_PATH = 'forecast_baseline.json';
function forecastBaselineRawUrl() {
  return `https://raw.githubusercontent.com/${GITHUB_REPO}/main/${GITHUB_FORECAST_BASELINE_PATH}`;
}
// Built where it is used, not here: GITHUB_REPO is declared further down the file, and
// a top-level const cannot read it before that line runs.
function teamOverridesRawUrl() {
  return `https://raw.githubusercontent.com/${GITHUB_REPO}/main/${GITHUB_TEAM_OVERRIDES_PATH}`;
}

function effTeam(rec) {
  return (TEAM_OVERRIDES.teams || {})[rec.assignee] || rec.team || 'Unknown';
}

async function refreshTeamOverrides() {
  try {
    const resp = await fetch(teamOverridesRawUrl() + "?t=" + Date.now(), { cache: "no-store" });
    if (!resp.ok) return false;
    const fresh = await resp.json();
    if (!fresh || typeof fresh !== 'object') return false;
    // The CDN can still be serving the pre-commit copy right after a save.
    if (TEAM_OVERRIDES.updated_at &&
        (!fresh.updated_at || new Date(fresh.updated_at) < new Date(TEAM_OVERRIDES.updated_at))) return false;
    TEAM_OVERRIDES.teams = fresh.teams || {};
    TEAM_OVERRIDES.updated_at = fresh.updated_at;
    TEAM_OVERRIDES.updated_by = fresh.updated_by;
    return true;
  } catch (e) { return false; }
}

// GET immediately before the PUT, so two people correcting different assignees merge
// instead of overwriting each other.
async function commitTeamOverrides(apply) {
  const token = getGithubToken(false);
  if (!token) { alert(t('team_need_token')); return false; }
  try {
    const apiBase = `https://api.github.com/repos/${GITHUB_REPO}/contents/${GITHUB_TEAM_OVERRIDES_PATH}`;
    const getResp = await fetch(apiBase + '?ref=main&t=' + Date.now(),
      { headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' }, cache: 'no-store' });
    let sha, remote = {};
    if (getResp.ok) {
      const meta = await getResp.json();
      sha = meta.sha;
      try { remote = JSON.parse(decodeURIComponent(escape(atob((meta.content || '').replace(/\n/g, ''))))); }
      catch (e) { remote = {}; }
    } else if (getResp.status !== 404) {
      throw new Error(ghErr('GET', getResp.status));
    }
    const teams = Object.assign({}, remote.teams || {});
    apply(teams);
    Object.keys(teams).forEach(k => { if (!teams[k]) delete teams[k]; });
    const payload = {
      updated_at: new Date().toISOString(),
      updated_by: traceUserName(false) || t('notes_meta_unknown'),
      teams,
    };
    const b64 = btoa(unescape(encodeURIComponent(JSON.stringify(payload, null, 2))));
    const putResp = await fetch(apiBase, {
      method: 'PUT',
      headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json', 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: 'Update assignee team overrides via dashboard', content: b64, sha, branch: 'main' }),
    });
    if (!putResp.ok) throw new Error(ghErr('PUT', putResp.status, (await putResp.text()).slice(0, 200)));
    TEAM_OVERRIDES.teams = payload.teams;
    TEAM_OVERRIDES.updated_at = payload.updated_at;
    TEAM_OVERRIDES.updated_by = payload.updated_by;
    return true;
  } catch (err) {
    alert(t('trace_save_error', String((err && err.message) || err)));
    return false;
  }
}

// Freezing writes the plan's NUMBERS, not its parameters, so the recorded baseline
// stays exactly what was promised even if the model, the sliders or this script change
// later. The parameters ride along as a record of how it was produced, nothing more.
async function commitForecastBaseline(entry) {
  const token = getGithubToken(false);
  if (!token) { alert(t('fc_freeze_need_token')); return false; }
  try {
    const apiBase = `https://api.github.com/repos/${GITHUB_REPO}/contents/${GITHUB_FORECAST_BASELINE_PATH}`;
    const getResp = await fetch(apiBase + '?ref=main&t=' + Date.now(),
      { headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' }, cache: 'no-store' });
    let sha, remote = {};
    if (getResp.ok) {
      const meta = await getResp.json();
      sha = meta.sha;
      try { remote = JSON.parse(decodeURIComponent(escape(atob((meta.content || '').replace(/\n/g, ''))))); }
      catch (e) { remote = {}; }
    } else if (getResp.status !== 404) {
      throw new Error(ghErr('GET', getResp.status));
    }
    // Whatever was active becomes history. Nothing is ever dropped — the point of a
    // baseline is that you can still see what you committed to three months ago.
    const archive = (remote.archive || []).slice();
    if (remote.active) archive.push(remote.active);
    const payload = {
      updated_at: new Date().toISOString(),
      updated_by: traceUserName(false) || t('notes_meta_unknown'),
      active: entry,
      archive,
    };
    const b64 = btoa(unescape(encodeURIComponent(JSON.stringify(payload, null, 2))));
    const putResp = await fetch(apiBase, {
      method: 'PUT',
      headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json', 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: 'Freeze forecast baseline via dashboard', content: b64, sha, branch: 'main' }),
    });
    if (!putResp.ok) throw new Error(ghErr('PUT', putResp.status, (await putResp.text()).slice(0, 200)));
    FORECAST_BASELINE.active = payload.active;
    FORECAST_BASELINE.archive = payload.archive;
    FORECAST_BASELINE.updated_at = payload.updated_at;
    FORECAST_BASELINE.updated_by = payload.updated_by;
    return true;
  } catch (err) {
    alert(t('trace_save_error', String((err && err.message) || err)));
    return false;
  }
}

// Pulled straight from the repo on load, like the other note files, so a freeze made on
// one machine shows up everywhere without waiting for the nightly rebuild.
async function refreshForecastBaseline() {
  try {
    const resp = await fetch(forecastBaselineRawUrl() + '?t=' + Date.now(), { cache: 'no-store' });
    if (!resp.ok) return false;
    const remote = await resp.json();
    if (!remote || typeof remote !== 'object') return false;
    FORECAST_BASELINE.active = remote.active || null;
    FORECAST_BASELINE.archive = remote.archive || [];
    FORECAST_BASELINE.updated_at = remote.updated_at || null;
    FORECAST_BASELINE.updated_by = remote.updated_by || null;
    return true;
  } catch (e) { return false; }
}

// The ✎ next to an assignee in the team cards. Opens a picker in place; choosing a team
// commits it and redraws every card, so the person moves column immediately.
function teamEditButton(name) {
  const set = (TEAM_OVERRIDES.teams || {})[name];
  return `<button type="button" class="team-edit${set ? ' on' : ''}" data-team-edit="${esc(name)}" ` +
         `title="${esc(set ? t('team_edit_set', set) : t('team_edit'))}">✎</button>`;
}

function openTeamEditor(btn, name) {
  const row = btn.closest('.bar-row');
  if (!row || row.querySelector('.team-form')) return;
  const current = (TEAM_OVERRIDES.teams || {})[name] || '';
  const form = document.createElement('span');
  form.className = 'team-form';
  form.innerHTML =
    `<select>${['', ...TEAM_ORDER.filter(x => x !== 'Unassigned' && x !== 'Unknown')]
      .map(x => `<option value="${esc(x)}"${x === current ? ' selected' : ''}>${esc(x || t('team_edit_clear'))}</option>`)
      .join('')}</select>`;
  // The row itself jumps to the assignee's tickets; clicks inside the editor must not.
  form.addEventListener('click', e => e.stopPropagation());
  row.appendChild(form);
  const sel = form.querySelector('select');
  sel.focus();
  let closed = false;
  const close = () => { if (!closed) { closed = true; form.remove(); } };
  sel.addEventListener('change', async () => {
    const value = sel.value;
    sel.disabled = true;
    const ok = await commitTeamOverrides(teams => {
      if (value) teams[name] = value; else delete teams[name];
    });
    close();
    if (!ok) return;
    renderAssigneeBars();
    renderBugPanel();
  });
  sel.addEventListener('blur', () => setTimeout(close, 150));
}
const FEATURE_COLORS = { "CarPlay": "var(--series-cp)", "Android Auto": "var(--series-aa)", "iPod": "var(--series-ipod)" };

// ---- i18n ----------------------------------------------------------------
// Only UI chrome (headings, captions, filter labels, table headers, badges)
// is translated. Actual Jira data (ticket keys, summaries, assignees, real
// Jira status text, sub-feature taxonomy names, team codes) is left as-is —
// translating that would misrepresent the source data.
let LANG = 'zh';
try {
  const saved = localStorage.getItem('cpaaDashboardLang');
  if (saved === 'zh' || saved === 'en') LANG = saved;
} catch (e) { /* localStorage unavailable — default to zh */ }

const STRINGS = {
  headerTitle: { zh: 'CPAA SWE3 / SWE5 票務儀表板', en: 'CPAA SWE3 / SWE5 Ticket Dashboard' },
  headerSubtitle: {
    zh: (total, bugTotal) => `Mobile Drive · Jira project NR1LT · filter 12399 · 資料來源:使用者匯出的 Jira Excel (CPAA_general_ticket),共 ${total} 張 SWE3/SWE5 票、${bugTotal} 張 Bug 票`,
    en: (total, bugTotal) => `Mobile Drive · Jira project NR1LT · filter 12399 · Source: user-exported Jira Excel (CPAA_general_ticket) — ${total} SWE3/SWE5 tickets, ${bugTotal} Bug tickets`,
  },
  headerUpdatedAt: { zh: d => `最後更新日期:${d}`, en: d => `Last updated: ${d}` },
  tab_overview: { zh: '總覽', en: 'Overview' },
  tab_knowledge: { zh: '知識庫', en: 'Knowledge' },
  tab_design: { zh: '架構設計', en: 'Architecture' },
  ds_heading: { zh: 'Projection / CMS / DMS 架構設計', en: 'Projection / CMS / DMS architecture design' },
  ds_caption: { zh: (scope, d) => `範圍:${scope} · 內容更新 ${d}`, en: (scope, d) => `Scope: ${scope} · content updated ${d}` },
  ds_empty: { zh: '尚未建立 design_topics.json', en: 'design_topics.json has not been created yet' },
  ds_v_topics: { zh: '主題與圖', en: 'Topics and diagrams' },
  ds_v_hot: { zh: n => `★ 優先討論 (${n})`, en: n => `★ Discuss first (${n})` },
  ds_hot: { zh: '★ 優先討論', en: '★ Discuss first' },
  ds_hot_n: { zh: n => `★ 優先 ${n}`, en: n => `★ First ${n}` },
  ds_subtask_of: { zh: p => `(${p} 的子票)`, en: p => `(subtask of ${p})` },
  ds_ppl: { zh: '一起討論', en: 'Discuss with' },
  ds_ppl_opt: { zh: '需要時加入', en: 'If needed' },
  ds_ppl_tip: { zh: '依 Jira 指派與分析留言整理(2026-12-29)', en: 'From Jira assignments and analysis comments (2026-12-29)' },
  ds_hot_hint: { zh: '與 Pretest(含 Jira 的 Pre-Cert 標籤)或 AA design 相關、還沒解決、設計也還沒定的票。圖上的 ★ 標出票的問題落在哪一步。排序:AA design 在前,再依 Jira 優先度與到期日。checklist 都勾完或票結案後,標記會自動消失。',
                 en: 'Tickets tied to Pretest (including Jira\'s Pre-Cert labels) or AA design that are neither resolved nor settled. The ★ in a diagram shows the step the ticket is about. Order: AA design first, then Jira priority and due date. A mark goes away once its checklist is ticked or the ticket is closed.' },
  ds_hot_none: { zh: '目前沒有需要優先討論的票。', en: 'Nothing to discuss first right now.' },
  ds_th_hotwhy: { zh: '為什麼優先', en: 'Why first' },
  ds_th_fig: { zh: '在哪張圖', en: 'Diagram' },
  ds_th_prio: { zh: 'Jira 優先度', en: 'Jira priority' },
  ds_th_due: { zh: '到期日', en: 'Due' },
  ds_f_hot: { zh: '只看優先討論', en: 'Discuss first only' },
  ds_v_checks: { zh: '討論 checklist', en: 'Discussion checklist' },
  ds_v_issues: { zh: 'Issue 對照', en: 'Issues' },
  ds_v_reqs: { zh: (h, n) => `需求對照 (未對到 ${n})`, en: (h, n) => `Requirements (${n} not drawn)` },
  ds_rq_fig: { zh: (n, p) => `對應需求 ${n} 條${p ? `,其中 ${p} 條只畫到一部分` : ''}`, en: (n, p) => `${n} requirements${p ? `, ${p} only partly drawn` : ''}` },
  ds_rq_owner: { zh: '負責', en: 'Owner' },
  ds_rq_step: { zh: '對到圖上哪一步', en: 'Step in the diagram' },
  ds_rq_text: { zh: '需求', en: 'Requirement' },
  ds_rq_nostep: { zh: '圖上沒有這一步', en: 'Not a step in the diagram' },
  ds_rq_hint: { zh: '建議:', en: 'Suggestion: ' },
  ds_rq_code: { zh: '代碼位置(R1L-Gen5)', en: 'Code reference (R1L-Gen5)' },
  ds_rq_none: { zh: '未對到', en: 'Not drawn' },
  ds_rq_caption: { zh: (s, n) => `來源:${s},去重後 ${n} 條。圖上有畫出那一步才算對到;只畫到一部分的會寫出缺什麼。代碼位置取自 R1L-Gen5 量產代碼,不是 NR1L。`,
                   en: (s, n) => `Source: ${s}, ${n} requirements after removing duplicates. A requirement counts only when a diagram draws the step; partly drawn ones say what is missing. Code references are from R1L-Gen5 production code, not NR1L. Requirement text is in Chinese as in the source.` },
  ds_rq_s_none: { zh: n => `未對到 (${n})`, en: n => `Not drawn (${n})` },
  ds_rq_s_part: { zh: n => `部分對到 (${n})`, en: n => `Partly drawn (${n})` },
  ds_rq_s_full: { zh: n => `已對到 (${n})`, en: n => `Drawn (${n})` },
  ds_rq_s_all: { zh: n => `全部 (${n})`, en: n => `All (${n})` },
  ds_rq_allown: { zh: '全部負責模組', en: 'All owners' },
  ds_rq_empty: { zh: '沒有符合的需求。', en: 'No matching requirements.' },
  ds_v_cases: { zh: 'Pretest 影響', en: 'Pretest impact' },
  ds_t_checks: { zh: '已討論完', en: 'Discussed' },
  ds_t_checks_sub: { zh: n => n ? `還有 ${n} 項待討論` : '全部討論完', en: n => n ? `${n} still open` : 'All discussed' },
  ds_t_decided: { zh: '設計已定的 Issue', en: 'Issues with a settled design' },
  ds_t_decided_sub: { zh: '相關 checklist 都已勾選', en: 'Every related checklist item is ticked' },
  ds_t_solved: { zh: '已解決的 Issue', en: 'Issues resolved' },
  ds_t_solved_sub: { zh: '依 Jira 狀態', en: 'From the Jira status' },
  ds_t_cases: { zh: '受影響的 Pretest case', en: 'Pretest cases affected' },
  ds_t_cases_sub: { zh: n => `${n} 個目前 Fail / Block · AA 有線、無線分開算`, en: n => `${n} Fail / Block now · AA wired and wireless counted separately` },
  ds_m_checks: { zh: (a, b) => `討論 ${a}/${b}`, en: (a, b) => `Discussed ${a}/${b}` },
  ds_m_issues: { zh: (a, b) => b ? `Issue 已解 ${a}/${b}` : '共同底圖', en: (a, b) => b ? `Resolved ${a}/${b}` : 'Shared base' },
  ds_b_log: { zh: '依 log 整理', en: 'From logs' },
  ds_b_spec: { zh: '依規格整理', en: 'From requirements' },
  ds_b_draft: { zh: '提案,待討論', en: 'Proposal, to discuss' },
  ds_h_checks: { zh: '討論 checklist', en: 'Discussion checklist' },
  ds_h_issues: { zh: '相關 Issue', en: 'Related issues' },
  ds_h_cases: { zh: '可能影響的 Pretest case', en: 'Pretest cases that may be affected' },
  ds_h_reqs: { zh: '相關需求', en: 'Related requirements' },
  ds_th_status: { zh: 'Jira 狀態', en: 'Jira status' },
  ds_th_design: { zh: '設計', en: 'Design' },
  ds_th_topic: { zh: '主題', en: 'Topic' },
  ds_th_case: { zh: 'Case', en: 'Case' },
  ds_th_result: { zh: '目前結果', en: 'Current result' },
  ds_th_kind: { zh: '影響', en: 'Impact' },
  ds_th_why: { zh: '原因', en: 'Reason' },
  ds_kind_d: { zh: '直接', en: 'Direct' },
  ds_kind_r: { zh: '回歸', en: 'Regression' },
  ds_kind_hint: { zh: '直接:Issue 票上寫明的 case。回歸:行為相關,設計改動後建議重測;這部分是依 case 名稱、測試備註或類別推定。',
                  en: 'Direct: named in the issue ticket. Regression: related behaviour, worth re-running after a design change; inferred from the case title, tester\'s note or section.' },
  ds_sec_all: { zh: n => `整類 ${n} 個`, en: n => `whole section, ${n}` },
  ds_no_case: { zh: '目前沒有對應的 Pretest case。', en: 'No Pretest case mapped.' },
  ds_not_run: { zh: '這一輪沒有', en: 'Not in this round' },
  ds_st_open: { zh: '待討論', en: 'To discuss' },
  ds_st_part: { zh: (a, b) => `討論中 ${a}/${b}`, en: (a, b) => `In progress ${a}/${b}` },
  ds_st_decided: { zh: '設計已定', en: 'Settled' },
  ds_primary: { zh: '主要', en: 'Main' },
  ds_related: { zh: '相關舊票', en: 'Earlier / linked' },
  ds_excluded: { zh: '不屬於設計主題', en: 'Not a design topic' },
  ds_unknown: { zh: '不在 Jira 匯出範圍', en: 'Outside the Jira export' },
  ds_by: { zh: (who, d) => `${who} · ${d} 確認`, en: (who, d) => `Confirmed by ${who} · ${d}` },
  ds_owner: { zh: w => `討論對象:${w}`, en: w => `With: ${w}` },
  ds_add_note: { zh: '寫結論', en: 'Add conclusion' },
  ds_edit_note: { zh: '改結論', en: 'Edit conclusion' },
  ds_note_ph: { zh: '討論結論、決定了什麼', en: 'What was decided' },
  ds_save: { zh: '儲存', en: 'Save' },
  ds_cancel: { zh: '取消', en: 'Cancel' },
  ds_add: { zh: '新增項目', en: 'Add item' },
  ds_add_ph: { zh: '新增一個要討論的問題', en: 'Add a question to discuss' },
  ds_del: { zh: '刪除', en: 'Delete' },
  ds_del_confirm: { zh: '要刪除這個自訂項目嗎?', en: 'Delete this added item?' },
  ds_saving: { zh: '儲存中…', en: 'Saving…' },
  ds_saved: { zh: '已存到 GitHub', en: 'Saved to GitHub' },
  ds_need_token: { zh: '要勾選或寫結論,需要先用右上角的 🔑 設定 GitHub token。', en: 'Set a GitHub token with the 🔑 button at the top right before ticking items or writing conclusions.' },
  ds_f_open: { zh: '只看待討論', en: 'Open items only' },
  ds_f_fail: { zh: '只看 Fail / Block', en: 'Fail / Block only' },
  ds_open_topic: { zh: '看圖', en: 'Open topic' },
  tab_vehicle: { zh: '實車測試', en: 'Vehicle Test' },
  vt_heading: { zh: '實車測試現況', en: 'Vehicle test status' },
  vt_caption: { zh: d => `更新:${d} · 點各分項展開細節`, en: d => `Updated ${d} · open each group for details` },
  vt_summary: { zh: '整體狀況', en: 'Overall' },
  vt_risk: { zh: '主要風險', en: 'Key risk' },
  vt_tickets: { zh: '相關票', en: 'Tickets' },
  vt_expect: { zh: '要求', en: 'Expected' },
  vt_result: { zh: '結果', en: 'Result' },
  vt_cause: { zh: '原因 / 下一步', en: 'Cause / next step' },
  vt_owner: { zh: '主責', en: 'Owner' },
  vt_expand: { zh: '全部展開', en: 'Expand all' },
  vt_collapse: { zh: '全部收合', en: 'Collapse all' },
  vt_pass: { zh: '正常', en: 'OK' },
  vt_pending: { zh: '待確認', en: 'Pending' },
  vt_count: { zh: (f, p, w) => [f && `未通過 ${f}`, p && `正常 ${p}`, w && `待確認 ${w}`].filter(Boolean).join(' · '),
              en: (f, p, w) => [f && `${f} not passed`, p && `${p} OK`, w && `${w} pending`].filter(Boolean).join(' · ') },
  vt_track: { zh: 'Test case 與追蹤票', en: 'Test cases and tracking tickets' },
  vt_track_dt: { zh: '追蹤', en: 'Tracking' },
  vt_no_ticket: { zh: '不需開票', en: 'No ticket' },
  vt_th_case: { zh: 'Test case', en: 'Test case' },
  vt_th_issue: { zh: '問題', en: 'Issue' },
  vt_th_ticket: { zh: '追蹤票 / Jira 狀態', en: 'Ticket / Jira status' },
  vt_th_state: { zh: '追蹤狀況', en: 'Tracking note' },
  vt_jira_status: { zh: 'Jira 目前狀態', en: 'Current Jira status' },
  vt_empty: { zh: '尚未建立 vehicle_test.json', en: 'vehicle_test.json has not been created yet' },
  tab_compare: { zh: '對照', en: 'Compare' },
  tab_qna: { zh: 'Q&A 釐清', en: 'Q&A' },
  tab_schedule: { zh: '認證時程', en: 'Schedule' },
  ac_col: { zh: '音訊分類', en: 'Audio category' },
  ac_all: { zh: '全部音訊分類', en: 'All audio categories' },
  ac_none: { zh: '(未分類)', en: '(unclassified)' },
  ac_add: { zh: '— 新增分類 —', en: '— add a category —' },
  ac_add_prompt: { zh: '新分類名稱:', en: 'New category name:' },
  ac_need_token: { zh: '要改音訊分類,需要先用右上角的 🔑 設定 GitHub token。',
                   en: 'Changing an audio category needs a GitHub token — use the 🔑 button at the top right.' },
  ac_heading: { zh: 'Audio 處理中 Bug:依分類', en: 'Audio bugs in flight, by category' },
  ac_team_all: { zh: n => `全部 Team (${n})`, en: n => `All teams (${n})` },
  ac_jump_hint: { zh: '跳到下面的清單,只看這個分類', en: 'Jump to the list below, filtered to this category' },
  cb_copy: { zh: '複製(貼到 Cert Bench)', en: 'Copy for Cert Bench' },
  cb_csv: { zh: '下載 CSV', en: 'Download CSV' },
  cb_hint: { zh: '把目前篩選出來的票複製成 Certification Bench Validation「APQM bug」頁籤的 A–F 欄(Title / Summary / Status / Open Date / Close Date / Team)。只有這六欄,貼在 A 欄不會動到後面手填的 DT/HDCC、Supplier ID 等欄位。',
             en: 'Copies the tickets now showing as columns A–F of the Certification Bench Validation "APQM bug" sheet (Title / Summary / Status / Open Date / Close Date / Team). Those six only — pasting at column A cannot reach the hand-filled DT/HDCC, Supplier ID and the rest.' },
  cb_copied: { zh: n => `已複製 ${n} 列`, en: n => `Copied ${n} row${n === 1 ? '' : 's'}` },
  cb_copy_failed: { zh: '複製失敗,請用下載 CSV', en: 'Copy failed — use Download CSV' },
  cb_empty: { zh: '目前篩選沒有任何票', en: 'Nothing in the current filter' },
  ac_status_active: { zh: '處理中 (不含 Eng build / Ready for test / Ready for integration / Monitoring)', en: 'In flight (excludes Eng build / Ready for test / Ready for integration / Monitoring)' },
  audio_status_all: { zh: '全部狀態', en: 'All statuses' },
  ac_caption: { zh: (n, u, x) => `${n} 張處理中的 Audio Bug(另外 ${x} 張在 Eng build / Ready for test / Ready for integration / Monitoring,等建置或驗證,不列入),其中 ${u} 張還沒分類。每個分類一個區塊,票上的色塊是 Priority(深=高)、後面是負責的 Team;點票開 Jira,點分類右邊的數字會跳到下面的清單。`,
                en: (n, u, x) => `${n} Audio bugs in flight (${x} more are parked in Eng build, Ready for test, Ready for integration or Monitoring, waiting on a build or on verification, and are left out), ${u} of them still unclassified. One block per category; each ticket carries a priority swatch (darker is higher) and the team that owns it. Click a ticket to open Jira, or the count beside a category to jump to the list below.` },
  ac_total: { zh: '總計', en: 'Total' },
  ac_reorder_hint: { zh: '拖曳分類標題可調整順序,或先點標題再用 ← → 移動(只影響你自己的瀏覽器,重新整理後仍會記得)', en: 'Drag a category heading to reorder, or focus one and move it with ← → (saved in your own browser only)' },
  ac_reset_order: { zh: '重設分類順序', en: 'Reset category order' },
  ac_empty: { zh: '沒有處理中的 Audio Bug。', en: 'No Audio bugs in flight.' },
  sch_heading: { zh: 'CPAA 認證時程', en: 'CPAA certification schedule' },
  sch_caption: { zh: (src, n, w) => `來源:${src},共 ${n} 項任務、${w} 週。完成與否是在這個頁面上按的,按鈕的紀錄跟 Excel 分開存,所以換新版 Excel 不會把你按過的清掉。`,
                 en: (src, n, w) => `From ${src}: ${n} tasks over ${w} weeks. Completion is marked on this page and stored separately from the workbook, so a new workbook never erases what you have ticked.` },
  sch_empty: { zh: '還沒有時程資料 — repo 裡找不到 schedule.json(或這次建置沒有跑 build_schedule.py)。',
               en: 'No schedule loaded — schedule.json is not in the repo, or this build did not run build_schedule.py.' },
  sch_view_now: { zh: '本週焦點', en: 'This week' },
  sch_view_gantt: { zh: '甘特圖', en: 'Gantt' },
  sch_view_list: { zh: '全部清單', en: 'All tasks' },
  sch_view_diff: { zh: n => `與上一版比較(${n})`, en: n => `Changes vs previous (${n})` },
  sch_chg_lead: { zh: (n, d) => `這一版跟上一版 Excel(${d})相比有 ${n} 項任務的時程變了 —— 點這裡看差異。`,
                  en: (n, d) => `${n} task(s) moved compared with the previous workbook (${d}) — click to see what changed.` },
  sch_chg_head: { zh: (src, cur, prev, sha) => `比對 <b>${src}</b>:這一版(${cur})vs 上一版(${prev} · ${sha})。上一版就是 repo 裡前一次換進來的那份 Excel,以下只列時程有動的任務;任務 id 不變,所以勾過的完成、卡住、備註和留言都還在。`,
                  en: (src, cur, prev, sha) => `Comparing <b>${src}</b>: this revision (${cur}) vs the previous one (${prev} · ${sha}) — the copy the repo held before this one. Only tasks whose timing moved are listed; ids are unchanged, so done/blocked ticks, notes and comments carry over.` },
  sch_chg_cur_new: { zh: '本次更新', en: 'this update' },
  sch_chg_later: { zh: '結束延後', en: 'Finish later' },
  sch_chg_earlier: { zh: '結束提前', en: 'Finish earlier' },
  sch_chg_reshaped: { zh: '結束不變、範圍調整', en: 'Same finish, reshaped' },
  sch_chg_added: { zh: '新增', en: 'Added' },
  sch_chg_removed: { zh: '移除', en: 'Removed' },
  sch_chg_same: { zh: '未變', en: 'Unchanged' },
  sch_chg_col_task: { zh: '任務', en: 'Task' },
  sch_chg_col_old: { zh: '上一版', en: 'Previous' },
  sch_chg_col_new: { zh: '這一版', en: 'Now' },
  sch_chg_col_bar: { zh: '虛線框 = 上一版 · 實心 = 這一版', en: 'dashed = previous · solid = now' },
  sch_chg_col_what: { zh: '變化', en: 'What changed' },
  sch_chg_start: { zh: n => n > 0 ? `開始延後 ${n} 週` : `開始提前 ${-n} 週`, en: n => n > 0 ? `starts ${n}w later` : `starts ${-n}w earlier` },
  sch_chg_end: { zh: n => n > 0 ? `結束延後 ${n} 週` : `結束提前 ${-n} 週`, en: n => n > 0 ? `ends ${n}w later` : `ends ${-n}w earlier` },
  sch_chg_dur: { zh: n => n > 0 ? `工期 +${n} 週` : `工期 ${n} 週`, en: n => n > 0 ? `+${n}w long` : `${n}w long` },
  sch_chg_shape: { zh: '分段/顏色改了', en: 'segments / colour changed' },
  sch_chg_marks: { zh: '里程碑', en: 'Milestones' },
  sch_chg_mark_new: { zh: '新增', en: 'new' },
  sch_chg_mark_gone: { zh: '拿掉', en: 'removed' },
  sch_chg_none: { zh: '跟上一版相比,沒有任何任務的時程改變。', en: 'No task moved compared with the previous workbook.' },
  sch_chg_badge_title: { zh: '跟上一版 Excel 相比時程有變', en: 'Moved since the previous workbook' },
  sch_chg_row: { zh: (o, d) => `與上一版相比:原 ${o}${d ? ' · ' + d : ''}`, en: (o, d) => `vs previous: was ${o}${d ? ' · ' + d : ''}` },
  sch_ghost: { zh: '顯示上一版位置', en: 'Show previous position' },
  sch_only_veh: { zh: n => `🚗 只看用車(${n})`, en: n => `🚗 Vehicle only (${n})` },
  sch_only_veh_title: { zh: '點一下只看用車相關的項目,再點一次恢復', en: 'Click to show vehicle-dependent tasks only; click again to show all' },
  sch_only_chg: { zh: n => `只看有變更(${n})`, en: n => `Changed only (${n})` },
  sch_now_week: { zh: (w, d) => `本週 ${w}(${d} 起)`, en: (w, d) => `This week: ${w} (from ${d})` },
  sch_grp_late: { zh: '逾期', en: 'Overdue' },
  sch_mark_blocked: { zh: '標記卡住', en: 'Mark blocked' },
  sch_unmark_blocked: { zh: '解除卡住', en: 'Unblock' },
  sch_blocked: { zh: '卡住', en: 'Blocked' },
  sch_blocked_by: { zh: (who, when) => `卡住 · ${who} · ${when}`, en: (who, when) => `Blocked by ${who} on ${when}` },
  sch_grp_active: { zh: '進行中', en: 'In progress' },
  sch_grp_soon: { zh: '四週內開始', en: 'Starting within 4 weeks' },
  sch_grp_done: { zh: '已完成', en: 'Done' },
  sch_grp_todo: { zh: '未開始', en: 'Not started' },
  sch_none_late: { zh: '沒有逾期的任務。', en: 'Nothing overdue.' },
  sch_none_active: { zh: '本週沒有應該進行的任務。', en: 'Nothing is scheduled for this week.' },
  sch_none_soon: { zh: '未來四週沒有新任務開始。', en: 'No new task starts in the next four weeks.' },
  sch_st_active: { zh: n => n > 0 ? `進行中 · 剩 ${n} 週` : '進行中 · 本週到期', en: n => n > 0 ? `in progress, ${n} weeks left` : 'in progress, due this week' },
  sch_st_late: { zh: n => `逾期 ${n} 週`, en: n => `${n} weeks overdue` },
  sch_st_todo: { zh: n => `${n} 週後開始`, en: n => `starts in ${n} weeks` },
  sch_st_done_on: { zh: '已完成 · 準時', en: 'done, on time' },
  sch_st_done_early: { zh: n => `已完成 · 提早 ${n} 週`, en: n => `done, ${n} weeks early` },
  sch_st_done_late: { zh: n => `已完成 · 延遲 ${n} 週`, en: n => `done, ${n} weeks late` },
  sch_st_done_assumed: { zh: '已完成(追認)', en: 'done (assumed)' },
  sch_assumed_note: { zh: w => `計畫結束在 ${w} 之前的任務預設視為已完成。其中哪一項其實還沒做完,把它的勾取消,它就會回到逾期。`,
                      en: w => `Anything planned to finish before ${w} is taken as done. Un-tick one that is not, and it goes back to overdue.` },
  sch_mark_done: { zh: '標記完成', en: 'Mark done' },
  sch_mark_undone: { zh: '取消完成', en: 'Re-open' },
  sch_done_by: { zh: (who, when) => `${who} 於 ${when} 確認`, en: (who, when) => `confirmed by ${who} on ${when}` },
  sch_range: { zh: (a, b) => a === b ? a : `${a} → ${b}`, en: (a, b) => a === b ? a : `${a} → ${b}` },
  sch_tile_late: { zh: '逾期', en: 'Overdue' },
  sch_tile_active: { zh: '本週進行中', en: 'Active this week' },
  sch_tile_soon: { zh: '四週內開始', en: 'Starting soon' },
  sch_tile_done: { zh: '已完成', en: 'Done' },
  sch_tile_done_sub: { zh: (d, n) => `共 ${n} 項任務`, en: (d, n) => `of ${n} tasks` },
  sch_legend: { zh: '條顏色沿用 Excel 的分類', en: 'Bar colour follows the workbook' },
  sch_kind_ours: { zh: '我方任務', en: 'Ours' },
  sch_kind_supplier: { zh: '硬體/供應商', en: 'Hardware / supplier' },
  sch_kind_resubmit: { zh: '重送循環', en: 'Re-submission' },
  sch_kind_final: { zh: '最終審查', en: 'Final review' },
  sch_today: { zh: d => `今天 ${d}`, en: d => `Today — ${d}` },
  sch_drag_hint: { zh: '可直接拖曳左右移動', en: 'drag to pan' },
  sch_hide_done_n: { zh: n => `隱藏已完成(${n})`, en: n => `Hide done (${n})` },
  sch_pick_hint: { zh: '點左邊的任務名稱,這裡會顯示那一項的細節 —— 可以直接標記完成或留言。',
                   en: 'Click a task name on the left and its details appear here, ready to mark done or comment on.' },
  sch_pick_gone: { zh: '這項已經不在上面的圖裡了,是被上面的篩選濾掉的。',
                   en: 'This one is no longer in the chart above — a filter is hiding it.' },
  sch_phase_all: { zh: n => `全部階段(${n})`, en: n => `All phases (${n})` },
  sch_phase_n: { zh: (name, n) => `${name}(${n})`, en: (name, n) => `${name} (${n})` },
  sch_filtered_note: { zh: (shown, total) => `顯示 ${shown} / ${total} 項`, en: (shown, total) => `showing ${shown} of ${total}` },
  sch_note_ph: { zh: '備註 —— 這一項的進度、卡在哪、誰在追。打完按儲存,會存回 GitHub,換台電腦也看得到。',
                 en: 'Notes — where this one stands, what it is waiting on, who is chasing it. Save commits it to GitHub, so it follows you to another machine.' },
  sch_note_save: { zh: '儲存備註', en: 'Save note' },
  pt_replaces: { zh: '取代', en: 'replaces' },
  pt_replaces_title: { zh: 'Excel 上原本打的是這張票;現在擋住這些測項的是左邊這張(pretest_bug_remap.json)',
                       en: 'The workbook still names this ticket; the one on the left is what blocks those cases now (pretest_bug_remap.json)' },
  sch_veh_badge: { zh: '用車', en: 'Vehicle' },
  sch_veh_title: { zh: '用車相關:這一項需要實車', en: 'Vehicle-dependent: needs the test vehicle' },
  sch_veh_plan: { zh: '🚗 用車計畫', en: '🚗 Vehicle plan' },
  sch_veh_shared: { zh: n => `共用 · 這 ${n} 項看到的是同一份,改一處全部同步`, en: n => `shared by ${n} tasks — edit once, all update` },
  sch_veh_ph: { zh: '用車計畫 —— 哪台車、哪段時間給哪個測試、跟誰借、衝突怎麼排。所有用車相關的項目共用這一格。',
                en: 'Vehicle plan — which car, which window for which test, who lends it, how conflicts are resolved. Shared by every vehicle-dependent task.' },
  sch_note_saved: { zh: '已儲存', en: 'Saved' },
  sch_note_dirty: { zh: '未儲存', en: 'unsaved' },
  sch_note_meta: { zh: (who, when) => `${who} · ${when}`, en: (who, when) => `${who} · ${when}` },
  sch_note_leave: { zh: '有備註還沒儲存,確定要離開嗎?', en: 'Some notes are not saved yet. Leave anyway?' },
  sch_filter_feature: { zh: '全部產品', en: 'All features' },
  sch_filter_status: { zh: '全部狀態', en: 'All statuses' },
  sch_hide_done: { zh: '隱藏已完成', en: 'Hide done' },
  sch_need_token: { zh: '要標記完成或留言,需要先用右上角的 🔑 設定 GitHub token。',
                    en: 'Marking a task done or posting a comment needs a GitHub token — use the 🔑 button at the top right.' },
  qna_heading: { zh: '需求釐清問題 (Q&A)', en: 'Requirement clarification questions (Q&A)' },
  qna_caption: { zh: (n, src) => `Jira filter 12699 共 ${n} 題,來自 ${src} 份來源文件。這些票的 Jira 狀態不會隨回覆動,所以下面每題的處理狀態是在這個頁面上標的。`,
                 en: (n, src) => `${n} questions from Jira filter 12699, across ${src} source documents. Their Jira status does not move as answers come in, so each question's handling status below is set on this page.` },
  qna_tile_total: { zh: '問題總數', en: 'Questions' },
  qna_tile_open: { zh: '待我回覆', en: 'Waiting on me' },
  qna_tile_open_sub: { zh: (a, i) => `另有 ${a} 題已回覆待確認、${i} 題需內部討論`, en: (a, i) => `${a} answered pending confirmation, ${i} need internal discussion` },
  qna_tile_oldest: { zh: '等待最久', en: 'Longest wait' },
  qna_tile_oldest_sub: { zh: key => `${key} · 自建立起`, en: key => `${key} · since it was raised` },
  qna_tile_avg: { zh: '平均等待', en: 'Average wait' },
  qna_tile_avg_sub: { zh: n => `未結案的 ${n} 題平均`, en: n => `mean across the ${n} still open` },
  qna_days: { zh: n => `${n} 天`, en: n => `${n}d` },
  qna_days_long: { zh: n => `已等 ${n} 天`, en: n => `waiting ${n} days` },
  qna_source_heading: { zh: '依來源文件', en: 'By source document' },
  qna_source_desc: { zh: '取標題第二個中括號裡的字,例如「[Q&A][CFTS044]…」就歸到 CFTS044。認不出來的歸到 Other。',
                     en: 'Taken from the second bracket in the title — "[Q&A][CFTS044]…" lands under CFTS044. Anything unparseable goes to Other.' },
  qna_source_sub: { zh: (open_, total) => `${open_} 題未結案 / 共 ${total} 題`, en: (open_, total) => `${open_} open of ${total}` },
  qna_list_heading: { zh: '問題清單', en: 'Questions' },
  qna_list_desc: { zh: '依來源文件分組。點 💬 可以留言,處理狀態改了會直接存回 GitHub。',
                   en: 'Grouped by source document. 💬 opens the thread; changing the handling status commits straight back to GitHub.' },
  qna_st_pending: { zh: '待我回覆', en: 'Waiting on me' },
  qna_st_answered: { zh: '已回覆待確認', en: 'Answered, pending confirmation' },
  qna_st_internal: { zh: '需內部討論', en: 'Needs internal discussion' },
  qna_st_closed: { zh: '已結案', en: 'Closed' },
  qna_status_label: { zh: '處理狀態', en: 'Handling status' },
  qna_status_saved: { zh: '已儲存', en: 'Saved' },
  qna_status_saving: { zh: '儲存中…', en: 'Saving…' },
  qna_asked_by: { zh: (who, when) => `${who} 於 ${when} 提出`, en: (who, when) => `raised by ${who} on ${when}` },
  qna_jira_blocked: { zh: 'Jira 狀態:Blocked', en: 'Jira status: Blocked' },
  qna_jira_status: { zh: 'Jira 狀態', en: 'Jira status' },
  qna_empty: { zh: '目前沒有 Q&A 問題 — 可能是 filter 12699 空的,或這次建置沒有抓到 qna_export.csv。',
               en: 'No Q&A questions — either filter 12699 is empty, or this build had no qna_export.csv.' },
  qna_need_token: { zh: '要改處理狀態或留言,需要先用右上角的 🔑 設定 GitHub token。',
                    en: 'Setting a handling status or posting a comment needs a GitHub token — use the 🔑 button at the top right.' },
  team_edit: { zh: '修改這個人的團隊', en: 'Change this person\u2019s team' },
  team_edit_set: { zh: tm => `已改為 ${tm}(點擊可再修改)`, en: tm => `Set to ${tm} — click to change` },
  team_edit_clear: { zh: '(回到預設)', en: '(back to default)' },
  team_need_token: { zh: '要修改團隊得先填 GitHub token(右上角的鑰匙按鈕)', en: 'Changing a team needs a GitHub token — use the key button at the top right' },
  cmp_heading: { zh: '追蹤清單 ↔ Bug 清單 對照', en: 'Watchlist ↔ Bug list cross-check' },
  cmp_caption: { zh: (n, m) => `把追蹤清單的 ${n} 張票，逐一跟 Bug 清單的 ${m} 張票比對相似度。比對是每次開啟頁面時在瀏覽器裡即時算的,所以永遠跟當下的 Bug 清單一致;兩邊的 Jira 資料本身則是每天早上 09:00 由 Actions 更新一次(或按右上角「重新整理資料」手動觸發)`,
                 en: (n, m) => `Scores each of the ${n} watchlist tickets against all ${m} Bug tickets. The matching runs in your browser every time the page loads, so it always reflects the current Bug list; the Jira data on both sides is refreshed once a day at 09:00 by Actions (or on demand with "Refresh data" at the top right)` },
  cmp_missing: { zh: '還沒有追蹤清單資料。請確認 Actions 已經跑過含 watch_export.csv 的新版流程', en: 'No watchlist data yet — check that Actions has run the updated workflow that produces watch_export.csv' },
  cmp_tile_watch: { zh: '追蹤清單票數', en: 'Watchlist tickets' },
  cmp_tile_linked: { zh: '已關聯,免比對', en: 'Already linked' },
  cmp_tile_matched: { zh: '有相似 Bug', en: 'With a match' },
  cmp_tile_unmatched: { zh: '待處理', en: 'Needs attention' },
  cmp_tile_sub_linked: { zh: '有 is blocked by 關聯', en: 'has an "is blocked by" link' },
  cmp_tile_sub_todo: { zh: '無關聯也無相似票', en: 'no link, no match' },
  cmp_linked_badge: { zh: '已關聯,免比對', en: 'Linked — not matched' },
  cmp_linked_heading: { zh: 'Jira 上已關聯的 work item', en: 'Linked work items in Jira' },
  cmp_linked_count: { zh: n => `${n} 筆 is blocked by`, en: n => `${n} blocking` },
  cmp_th_rel: { zh: '關聯', en: 'Link' },
  cmp_show_linked_matches: { zh: '已關聯的也跑比對', en: 'Match the linked ones too' },
  cmp_tile_sub_threshold: { zh: pct => `門檻 ${pct}% 以上`, en: pct => `at or above ${pct}%` },
  cmp_threshold_label: { zh: '相似度門檻', en: 'Similarity threshold' },
  cmp_topn_label: { zh: '每張最多顯示', en: 'Matches per ticket' },
  cmp_topn_value: { zh: n => `${n} 筆`, en: n => `${n}` },
  cmp_only_unmatched: { zh: '只看待處理的', en: 'Only the ones needing attention' },
  cmp_th_score: { zh: '相似度', en: 'Score' },
  cmp_th_why: { zh: '共同關鍵詞', en: 'Shared terms' },
  cmp_no_match: { zh: '在目前門檻下找不到相似的 Bug 票', en: 'No Bug ticket above the current threshold' },
  cmp_match_count: { zh: n => `${n} 筆相似`, en: n => `${n} similar` },
  cmp_show_matches: { zh: n => `可能關聯的 ticket (${n})`, en: n => `Possibly related tickets (${n})` },
  cmp_assignee_unknown: { zh: '不在匯出範圍', en: 'not in the export' },
  cmp_same_feature: { zh: '同 Feature', en: 'same feature' },
  cmp_same_subfeature: { zh: '同 Sub-feature', en: 'same sub-feature' },
  cmp_export: { zh: '複製比對結果', en: 'Copy result' },
  cmp_exported: { zh: '已複製', en: 'Copied' },
  tab_stats: { zh: '統計數據', en: 'Stats' },
  tab_bug: { zh: 'Bug', en: 'Bug' },
  tab_audio: { zh: 'Audio', en: 'Audio' },
  tab_pretest: { zh: 'Pretest', en: 'Pretest' },
  tab_traceability: { zh: 'Traceability', en: 'Traceability' },

  ov_subfeature_heading: { zh: 'Sub-feature 分佈(僅未完成票,SWE2+SWE3+SWE5 合併計算,依 CarPlay/Android Auto/iPod 分欄)', en: 'Sub-feature breakdown (not-done tickets only, SWE2+SWE3+SWE5 combined, split by CarPlay/Android Auto/iPod)' },
  ov_assignee_heading: { zh: 'Assignee 分佈(僅未完成票,SWE2+SWE3+SWE5 合併計算,依組織分欄)', en: 'Assignee breakdown (not-done tickets only, SWE2+SWE3+SWE5 combined, split by team)' },
  team_map_note: { zh: '組織對應依據 cpaa-dashboard skill 的 TEAM_MAP;沒有對應到組織的人歸在「Unknown」', en: 'Team mapping follows the cpaa-dashboard skill’s TEAM_MAP; anyone not mapped falls under "Unknown"' },
  ov_list_heading: { zh: '票清單(依 Label 分類篩選)', en: 'Ticket list (filter by label category)' },

  ov_trend_heading: { zh: 'Bug 未完成票數趨勢(燃盡圖 · 依 Team 分類)', en: 'Bug not-done trend (burndown · by team)' },
  trend_caption: { zh: (a, b) => `每日快照,${a} ~ ${b}(每天自動記錄一次;資料從此功能上線那天開始累積,無法回溯更早的歷史)`, en: (a, b) => `Daily snapshots, ${a} – ${b} (recorded automatically once per day; history starts from when this feature was deployed and can't be backfilled further)` },
  trend_insufficient_body: { zh: '目前累積的快照天數還不夠畫趨勢線。系統會從今天開始每天自動記錄一筆,幾天後這裡就會出現趨勢圖', en: "Not enough daily snapshots yet to draw a trend line. One is recorded automatically every day starting today, so a trend will appear here after a few days" },
  trend_table_toggle: { zh: '顯示資料表格', en: 'Show data table' },
  trend_th_date: { zh: '日期', en: 'Date' },

  fc_heading: { zh: 'Bug 未完成數量預測(實際 vs 情境曲線)', en: 'Not-done Bug forecast (actual vs scenario curve)' },
  fc_caption: { zh: (a, b, n) => `實際資料 ${a} ~ ${b}(每日快照),今天未完成 ${n} 張。右半邊是依下方三個假設推出來的情境,不是統計外插`,
                en: (a, b, n) => `Measured ${a} – ${b} (daily snapshots), ${n} open today. The right half is a scenario built from the three assumptions below, not a statistical extrapolation` },
  fc_insufficient: { zh: '每日快照還不到兩週,畫不出每週的實際值。系統每天會自動記一筆,再過幾天這裡就會出現', en: 'Fewer than two weeks of daily snapshots, so there are no weekly actuals to draw yet. One is recorded automatically every day — this will appear in a few days' },

  fc_dim_label: { zh: '堆疊維度', en: 'Stack by' },
  fc_dim_status2: { zh: '處理中 / 未開始', en: 'In flight / not started' },
  fc_status2_wip: { zh: '處理中(In Progress・Reopen・Need info)', en: 'In flight (In Progress · Reopen · Need info)' },
  fc_status2_idle: { zh: '未開始或卡住(To Do・Blocked)', en: 'Not started or stuck (To Do · Blocked)' },
  fc_dim_status: { zh: '處理狀態', en: 'Status' },
  fc_dim_rca: { zh: 'Root Cause Analysis', en: 'Root Cause Analysis' },
  fc_dim_team: { zh: '依 Team', en: 'By team' },
  fc_rca_filled: { zh: '已填 RCA', en: 'RCA filled in' },
  fc_rca_empty: { zh: '未填 RCA', en: 'RCA empty' },
  fc_rca_unknown: { zh: 'RCA 未知(舊資料)', en: 'RCA unknown (older data)' },
  fc_other: { zh: '其他', en: 'Other' },

  fc_start_label: { zh: '起點:目前每週新增', en: 'Start: arrivals per week today' },
  fc_basis_label: { zh: '套用實測新增', en: 'Use a measured rate' },
  fc_basis_recent: { zh: n => `近 ${n} 週實測`, en: n => `Last ${n} weeks measured` },
  fc_basis_created: { zh: n => `近 ${n} 週建立`, en: n => `Last ${n} weeks created` },
  fc_anchor_label: { zh: '情境起算於', en: 'Scenario starts at' },
  fc_peak_label: { zh: '新增高峰落在', en: 'Arrival peak at' },
  fc_peakrate_label: { zh: '高峰時每週新增', en: 'Arrivals per week at the peak' },
  fc_zero_label: { zh: '全部解決於', en: 'All cleared by' },
  fc_reset: { zh: '回預設', en: 'Reset' },
  // Shown next to the card heading only while the anchor week is NOT the default
  // (the last complete week).  The anchor lives in localStorage, so it is per
  // browser: without this badge the same dashboard quietly shows different
  // numbers in Chrome and Edge and nothing on screen says why.
  fc_anchor_badge: { zh: tag => `基準:${tag}(非預設)`, en: tag => `Baseline: ${tag} (not default)` },
  fc_anchor_badge_title: { zh: tag => `情境是從你自己選的週起算的,不是預設的最後一個完整週(${tag})。點一下回到預設。`,
                           en: tag => `The scenario starts at a week you picked, not the default last complete week (${tag}). Click to reset.` },
  fc_per_week: { zh: n => `${n} 張／週`, en: n => `${n} / week` },

  fc_cut_left: { zh: '實際 ←', en: 'actual ←' },
  fc_cut_right: { zh: '→ 情境', en: '→ scenario' },
  fc_lg_arr: { zh: '每週新增(■ 實測 → 情境)', en: 'Arrivals / week (■ measured → scenario)' },
  fc_lg_clo: { zh: '每週消化(■ 實測 → 情境需求)', en: 'Closures / week (■ measured → scenario demand)' },
  fc_lg_forecast: { zh: '情境(斜紋)', en: 'Scenario (hatched)' },
  fc_freeze: { zh: '凍結為基準', en: 'Freeze as baseline' },
  fc_freeze_confirm: { zh: (n, from, to) => `把目前的情境凍結成基準線?\n\n會寫入 ${n} 週的預測值(${from} ~ ${to}),存進 repo 的 forecast_baseline.json。\n之後每週的實際值都會和這條線比對,而且不會再隨實際值移動。\n\n舊的基準會保留在 archive 裡,不會被刪掉。`,
                       en: (n, from, to) => `Freeze the current scenario as the baseline?\n\n${n} weekly values (${from} – ${to}) will be written to forecast_baseline.json in the repo.\nEvery week from then on is measured against this line, and it will not re-anchor.\n\nAny previous baseline is kept in the archive.` },
  fc_lg_baseline: { zh: '基準線(已凍結)', en: 'Baseline (frozen)' },
  fc_narr_tracked: {
    zh: (anchor, n, mae, wk, gap, dir, running, worstWk, worstGap) =>
      `<b>vs 情境</b>:從 ${anchor} 起算,已有 ${n} 週可以對照,平均差 <b>${mae}</b> 張;` +
      `最新的 ${wk} ${dir} <b>${gap}</b> 張${running ? '(本週還沒結束)' : ''},偏離最大的是 ${worstWk}(${worstGap})。` +
      `<br><span style="color:var(--muted)">這些數字會隨上面的滑桿即時重算 — 它在回答「哪組假設貼近現實」,不是承諾追蹤。要固定下來請按「凍結為基準」。</span>`,
    en: (anchor, n, mae, wk, gap, dir, running, worstWk, worstGap) =>
      `<b>vs scenario</b>: starting from ${anchor}, ${n} weeks can be compared, off by <b>${mae}</b> on average; ` +
      `the latest, ${wk}, is <b>${gap}</b> ${dir}${running ? ' (week still running)' : ''}, and the widest was ${worstWk} (${worstGap}).` +
      `<br><span style="color:var(--muted)">These recompute as you move the sliders above — this answers "which assumptions fit reality", it is not commitment tracking. "Freeze as baseline" fixes it.</span>` },
  fc_narr_nobaseline: { zh: '目前<b>還沒有凍結基準線</b> — 情境每週會重新對齊到上週實際值,所以只看得到一週的領先/落後,不會累積。按「凍結為基準」就會把這條曲線固定下來開始追蹤。', en: 'No baseline is frozen yet — the scenario re-anchors to last week every week, so only a one-week reading is available and nothing accumulates. "Freeze as baseline" fixes the curve and starts the track record.' },
  fc_narr_baseline: {
    zh: (at, by, start, peakWk, peakRate, zeroWk) =>
      `<b>基準線</b>:凍結於 ${at}(${by});當時的假設是起點 ${start} 張／週、${peakWk} 高峰 ${peakRate} 張／週、${zeroWk} 歸零。這條線不會再動。`,
    en: (at, by, start, peakWk, peakRate, zeroWk) =>
      `<b>Baseline</b>: frozen ${at} by ${by}, assuming ${start}/week at the start, a peak of ${peakRate}/week at ${peakWk}, and zero by ${zeroWk}. It does not move again.` },
  fc_narr_baseline_gap: {
    zh: (wk, gap, dir, n, worstWk, worstGap, running) =>
      `<b>vs 基準</b>:${wk} ${dir} <b>${gap}</b> 張${running ? '(本週還沒結束,數字還會動)' : ''};` +
      `已比對 ${n} 週,偏離最大的是 ${worstWk}(${worstGap})。`,
    en: (wk, gap, dir, n, worstWk, worstGap, running) =>
      `<b>vs baseline</b>: ${wk} is <b>${gap}</b> ${dir}${running ? ' (the week is not over, so this will still move)' : ''}; ` +
      `${n} weeks compared, the widest being ${worstWk} (${worstGap}).` },
  fc_dir_behind: { zh: '比計畫多', en: 'above plan' },
  fc_dir_ahead: { zh: '比計畫少', en: 'below plan' },
  fc_dir_level: { zh: '打平', en: 'level' },
  fc_freeze_need_token: { zh: '凍結基準線要先填 GitHub token(右上角的鑰匙按鈕)', en: 'Freezing a baseline needs a GitHub token first (the key button, top right)' },
  fc_lg_target: { zh: '本週情境預測值', en: "This week's scenario target" },
  fc_target_tag: { zh: n => `情境 ${n}`, en: n => `scenario ${n}` },
  fc_inprogress_tag: { zh: '進行中', en: 'in progress' },
  fc_lg_partial: { zh: '本週進行中(淡色虛框)', en: 'Week in progress (faded, dashed)' },
  fc_tip_carry: { zh: '上週結轉', en: 'Carried from last week' },

  fc_th_week: { zh: '週', en: 'Week' },
  fc_th_kind: { zh: '類型', en: 'Kind' },
  fc_th_total: { zh: '合計', en: 'Total' },
  fc_actual: { zh: '實際', en: 'Actual' },
  fc_actual_partial: { zh: '實際(本週未完)', en: 'Actual (week still running)' },
  fc_forecast: { zh: '情境', en: 'Scenario' },

  fc_tip_nosplit: { zh: '這週的快照沒有記這個維度', en: "This week's snapshot doesn't carry this dimension" },
  fc_tip_target: { zh: '本週情境預測', en: "Scenario target for this week" },
  fc_tip_partial_note: { zh: '本週還沒結束,圖上不標這個差距', en: "The week isn't over, so this gap isn't labelled on the chart" },
  fc_tip_gap_more: { zh: '比情境多', en: 'More than the scenario' },
  fc_tip_gap_less: { zh: '比情境少', en: 'Fewer than the scenario' },
  fc_tip_gap_same: { zh: '和情境打平', en: 'Level with the scenario' },
  fc_tip_gap: { zh: '差距', en: 'Gap' },
  fc_tip_arr_real: { zh: '實測新增', en: 'Measured arrivals' },
  fc_tip_clo_real: { zh: '實測消化', en: 'Measured closures' },
  fc_tip_arr_plan: { zh: '本週新增', en: 'Arrivals this week' },
  fc_tip_clo_plan: { zh: '本週需消化', en: 'Closures needed' },

  fc_narr_scenario: {
    zh: (start, peakWk, peakRate, zeroWk, work, openNow, future) =>
      `<b>情境</b>:新增從今天的 ${start} 張／週爬到 <b>${peakWk}</b> 的 <b>${peakRate}</b> 張／週,之後遞減到 <b>${zeroWk}</b> 歸零;這段期間要處理的總量是 <b>${work}</b> 張(手上 ${openNow} + 未來新增 ${future})。`,
    en: (start, peakWk, peakRate, zeroWk, work, openNow, future) =>
      `<b>Scenario</b>: arrivals climb from today's ${start}/week to <b>${peakRate}</b>/week at <b>${peakWk}</b>, then taper to zero by <b>${zeroWk}</b>. That puts <b>${work}</b> bugs through the queue (${openNow} open now + ${future} still to arrive).` },
  fc_narr_capacity: {
    zh: (need, real, ratio) =>
      `<b>這個情境要求的產能</b>:高峰期每週得消化 <b>${need}</b> 張 — 目前實測是 <b>${real}</b> 張／週${ratio ? `,等於要提升到 <b>${ratio} 倍</b>` : ''}。`,
    en: (need, real, ratio) =>
      `<b>Capacity this scenario demands</b>: <b>${need}</b> closures per week at the peak — the measured rate is <b>${real}</b>/week${ratio ? `, so <b>${ratio}×</b> the current pace` : ''}.` },
  fc_narr_peak: {
    zh: (wk, n) => `未完成數量會在 <b>${wk}</b> 達到最高 <b>${n}</b> 張,之後下降 — 注意它比新增的高峰晚,因為消化跟不上的那幾週還在累積。`,
    en: (wk, n) => `The backlog peaks at <b>${n}</b> in <b>${wk}</b> and falls after that — later than the arrival peak, because the weeks where closures lag are still piling up.` },
  fc_narr_current: {
    zh: (wk, target, actual, gap, dir) =>
      `<b>本週對照</b>:這個情境對 <b>${wk}</b> 的預測是 <b>${target}</b> 張,目前實際 <b>${actual}</b> 張 — ${dir}`,
    en: (wk, target, actual, gap, dir) =>
      `<b>This week</b>: the scenario expected <b>${target}</b> for <b>${wk}</b>; the measured count so far is <b>${actual}</b> — ${dir}` },
  fc_narr_behind: { zh: '比計畫<b>多</b>,也就是落後進度(本週還沒結束,數字還會動)。', en: 'that is <b>above</b> plan — behind schedule (the week is not over, so this will still move).' },
  fc_narr_ahead: { zh: '比計畫<b>少</b>,也就是超前進度(本週還沒結束,數字還會動)。', en: 'that is <b>below</b> plan — ahead of schedule (the week is not over, so this will still move).' },
  fc_narr_ontrack: { zh: '剛好打平(本週還沒結束,數字還會動)。', en: 'exactly on plan (the week is not over, so this will still move).' },
  fc_narr_mix: {
    zh: d => `情境的柱子依<b>今天</b>的「${d}」比例上色 — 這個模型只推總量,不預測比例怎麼變,所以顏色的佔比是假設不變的。`,
    en: d => `Scenario bars are coloured by <b>today's</b> ${d} mix — the model projects the total only, so the proportions are held constant rather than predicted.` },
  fc_narr_nosplit: {
    zh: d => `灰色的實際柱子代表那幾週的每日快照還沒記「${d}」這個維度,只能顯示總數;這部分無法回溯補資料,往後的快照才會有。`,
    en: d => `Grey actual bars are weeks whose daily snapshot predates the ${d} breakdown, so only the total is known. That cannot be backfilled — later snapshots will carry it.` },

  ov_aging_heading: { zh: '未完成 Bug:Assignee × 卡住天數(點數字可跳到 Bug 清單)', en: 'Not-done Bugs by assignee × age (click a number to jump to the Bug list)' },
  aging_matrix_total: { zh: '合計', en: 'Total' },
  aging_caption: {
    zh: (total, unknown, shown, all) => `共 ${total} 張未完成 Bug,列出${shown < all ? `票數最多的前 ${shown} 位` : `全部 ${all} 位`} assignee,依建立日期至今的天數分欄;上方可切換 Priority${unknown ? `(其中 ${unknown} 張沒有建立日期,不列入天數各欄,但仍計入合計)` : ''}`,
    en: (total, unknown, shown, all) => `${total} not-done Bugs — ${shown < all ? `the ${shown} busiest` : `all ${all}`} assignees, split by days since creation; the chips above narrow it to one priority${unknown ? ` (${unknown} without a creation date are left out of the age columns but still counted in Total)` : ''}`,
  },
  aging_pri_all: { zh: n => `全部 (${n})`, en: n => `All (${n})` },
  aging_th_assignee: { zh: 'Assignee', en: 'Assignee' },
  aging_share: { zh: '占比', en: 'Share' },
  aging_rest: { zh: n => `其他 ${n} 位`, en: n => `${n} others` },
  aging_rest_hint: { zh: '點這列展開全部 assignee,每個數字就都能點', en: 'Click to list every assignee, so each number becomes clickable' },
  aging_show_all: { zh: n => `顯示全部 ${n} 位 assignee`, en: n => `Show all ${n} assignees` },
  aging_show_top: { zh: n => `只看前 ${n} 名`, en: n => `Top ${n} only` },
  aging_0_7: { zh: '0-7 天', en: '0-7 days' },
  aging_8_14: { zh: '8-14 天', en: '8-14 days' },
  aging_15_30: { zh: '15-30 天', en: '15-30 days' },
  aging_30_plus: { zh: '超過 30 天', en: 'Over 30 days' },

  ov_buginflow_heading: { zh: 'Bug 每週新增數量(近 12 週,依建立日期,含 0 筆的週)', en: 'Weekly new bugs (trailing 12 weeks by creation date, zero weeks included)' },
  buginflow_caption: { zh: (a, b) => `ISO 週次 ${a} ~ ${b}(固定顯示到今天為止最近 12 週,即使某幾週沒有新票也會顯示為 0)`, en: (a, b) => `ISO week ${a} – ${b} (always the trailing 12 weeks up to today; weeks with no new bugs show as 0)` },
  buginflow_no_data: { zh: '目前的資料沒有建立日期欄位,無法統計', en: 'No creation-date data available to chart' },

  bug_age_filter_all: { zh: '全部卡住天數', en: 'All ages' },
  bug_age_0_7: { zh: '0-7 天', en: '0-7 days' },
  bug_age_8_14: { zh: '8-14 天', en: '8-14 days' },
  bug_age_15_30: { zh: '15-30 天', en: '15-30 days' },
  bug_age_30_plus: { zh: '超過 30 天', en: 'Over 30 days' },

  all_swe: { zh: '全部 SWE', en: 'All SWE' },
  all_feature: { zh: '全部 Feature', en: 'All Features' },
  all_status: { zh: '全部狀態', en: 'All Statuses' },
  status_done: { zh: '已完成', en: 'Done' },
  status_not_done: { zh: '未完成', en: 'Not done' },
  all_label_bucket: { zh: '全部 Label 分類', en: 'All Label Categories' },
  label_bucket_asw_r3: { zh: 'ASW-R3 (不含CPAA 0830)', en: 'ASW-R3 (excl. CPAA 0830)' },
  label_bucket_none: { zh: '三者皆無', en: 'None of the above' },
  all_subfeature: { zh: '全部 Sub-feature', en: 'All Sub-features' },
  all_assignee: { zh: '全部 Assignee', en: 'All Assignees' },
  all_team: { zh: '全部 Team', en: 'All teams' },
  all_severity: { zh: '全部 Severity', en: 'All Severities' },
  all_priority: { zh: '全部 Priority', en: 'All Priorities' },
  all_group: { zh: '全部分類', en: 'All Categories' },
  search_placeholder: { zh: '搜尋 key、summary 或標籤...', en: 'Search key, summary or tag...' },

  th_feature: { zh: 'Feature', en: 'Feature' },
  th_subfeature: { zh: 'Sub-feature', en: 'Sub-feature' },
  th_assignee: { zh: 'Assignee', en: 'Assignee' },
  th_status: { zh: 'Status', en: 'Status' },
  th_label_bucket: { zh: 'Label 分類', en: 'Label Category' },
  th_summary: { zh: 'Summary', en: 'Summary' },
  th_severity: { zh: 'Severity', en: 'Severity' },
  th_priority: { zh: 'Priority', en: 'Priority' },
  th_group: { zh: '分類', en: 'Category' },
  th_issue_type: { zh: 'Issue Type', en: 'Issue Type' },

  empty_state: { zh: '沒有符合條件的票', en: 'No tickets match the current filters' },
  uncategorized: { zh: '未分類', en: 'Uncategorized' },
  severity_unspecified: { zh: '未標示', en: 'Unspecified' },

  swe_completion_label: { zh: swe => `${swe} 完成率`, en: swe => `${swe} completion` },
  swe_total_label: { zh: '合計 (SWE2+SWE3+SWE5)', en: 'Total (SWE2+SWE3+SWE5)' },
  tile_sub: { zh: (d, t, p) => `未完成 · 完成率 ${p}%(${d} / ${t} 已完成)`, en: (d, t, p) => `Not done · ${p}% complete (${d} / ${t} done)` },

  jump_tooltip: { zh: name => `點擊查看「${name}」的票`, en: name => `Click to view tickets for "${name}"` },
  jump_tooltip_plain: { zh: name => `點擊查看 ${name} 的票`, en: name => `Click to view ${name}'s tickets` },
  assignee_caption: { zh: total => `在 ${total} 張未完成票中,依 assignee 統計的票數`, en: total => `Ticket counts by assignee, out of ${total} not-done tickets` },
  subfeature_caption: { zh: (total, feature) => `在 ${total} 張未完成的 ${feature} 票中(SWE2+SWE3+SWE5 合併),依功能子分類(cpaa-feature-taxonomy)統計的票數;無法明確對應到子分類的票歸在「未分類」`, en: (total, feature) => `Ticket counts by sub-feature (cpaa-feature-taxonomy), out of ${total} not-done ${feature} tickets (SWE2+SWE3+SWE5 combined); tickets that can't be clearly matched fall under "Uncategorized"` },
  missing_caption: { zh: (n, total) => `共 ${n} 張票 (DATA 總數 ${total} 張,含已完成與未完成)`, en: (n, total) => `${n} tickets shown (out of ${total} total, done and not-done included)` },

  bug_priority_bug_total: { zh: 'Bug 總數', en: 'Total Bugs' },
  bug_label_heading: { zh: 'Label 分佈(僅未完成 Bug)', en: 'Label breakdown (not-done Bugs only)' },
  bug_assignee_heading: { zh: 'Assignee 分佈(僅未完成 Bug,依組織分欄)', en: 'Assignee breakdown (not-done Bugs only, split by team)' },
  bug_list_heading: { zh: 'Bug 清單(依 Feature / Label 分類篩選)', en: 'Bug list (filter by feature / label category)' },
  bug_label_caption: { zh: t => `在 ${t} 張未完成的 Bug 票中,依標籤分類的票數(每張票只計入一類,依 ASW-R2 → ASW-R3(不含CPAA 0830) → CPAA0830 → 三者皆無 的優先順序判斷)`, en: t => `Ticket counts by label category, out of ${t} not-done Bugs (each ticket counted once, priority order: ASW-R2 → ASW-R3 (excl. CPAA 0830) → CPAA0830 → none of the above)` },
  bug_assignee_caption: { zh: t => `在 ${t} 張未完成 Bug 中,依 assignee 統計的票數`, en: t => `Ticket counts by assignee, out of ${t} not-done Bugs` },
  new_badge: { zh: 'New!', en: 'New!' },
  overview_notes_heading: { zh: '專案總覽(可編輯)', en: 'Project Overview (editable)' },
  notes_dev_heading: { zh: 'Development status', en: 'Development status' },
  notes_cert_heading: { zh: 'Certification status', en: 'Certification status' },
  notes_risk_heading: { zh: 'Risk (External)', en: 'Risk (External)' },
  notes_risk_internal_heading: { zh: 'Risk (Internal)', en: 'Risk (Internal)' },
  audio_notes_heading: { zh: 'Audio 備註(可編輯)', en: 'Audio notes (editable)' },
  audio_notes_caption: { zh: '這一頁的自由筆記:進度、卡點、跟 Harman／MDI 的待辦。與統計數據頁的專案總覽用同一組編輯工具與同一把 token', en: 'Free-text notes for this tab — progress, blockers, open items with Harman/MDI. Same editor and same token as the project overview on the Stats tab' },
  pt_notes_heading: { zh: 'Bug 整體現狀(可編輯)', en: 'Overall bug status (editable)' },
  pt_view_notes: { zh: '📝 整體現狀', en: '📝 Summary' },
  pt_view_group: { zh: '🗂 Bug 看板', en: '🗂 Bug board' },
  pta_tab_overview: { zh: '總覽', en: 'Overview' },
  hd_tab: { zh: 'Harman dependency', en: 'Harman dependency' },
  fx_tab: { zh: 'Flextech dependency', en: 'Flextech dependency' },
  fx_heading: { zh: 'Flextech Dependency', en: 'Flextech Dependency' },
  fx_caption: { zh: '還沒完成、和 Flextech 台架相關的票:Risk 標記含 Flextech 的會自動列入,其他的可以用下方「新增」加進來。Jira 狀態變成完成後會自動消失。', en: 'Open tickets tied to the Flextech benches: bugs whose risk tag mentions Flextech are listed automatically, others can be added below. A ticket drops off once Jira marks it done.' },
  fx_th_key: { zh: 'Bug', en: 'Bug' },
  fx_th_sum: { zh: '問題', en: 'Issue' },
  fx_th_status: { zh: '狀態', en: 'Status' },
  fx_th_who: { zh: '負責人', en: 'Assignee' },
  fx_th_cases: { zh: '卡住的 Pretest case', en: 'Pretest cases held up' },
  fx_th_desc: { zh: '和 Flextech 的關係', en: 'Flextech link' },
  fx_th_note: { zh: '備註', en: 'Notes' },
  fx_note_ph: { zh: '輸入備註…', en: 'Add a note…' },
  fx_save: { zh: '儲存', en: 'Save' },
  fx_unsaved: { zh: n => `${n} 筆未儲存`, en: n => `${n} unsaved` },
  fx_add_ph: { zh: 'NR1LT-xxxx', en: 'NR1LT-xxxx' },
  fx_add: { zh: '+ 新增', en: '+ Add' },
  fx_remove: { zh: '移除', en: 'Remove' },
  fx_by_tag: { zh: 'Risk 標記', en: 'risk tag' },
  fx_unknown: { zh: '不在 Jira 匯出範圍', en: 'not in the Jira export' },
  fx_none: { zh: '目前沒有未完成的 Flextech 相關票。', en: 'No open Flextech-related ticket.' },
  fx_done_hidden: { zh: n => `另有 ${n} 張已完成,不列出`, en: n => `${n} more are done and not listed` },
  fx_meta: { zh: (d, w) => `最後儲存:${d} by ${w}`, en: (d, w) => `Last saved ${d} by ${w}` },
  hd_heading: { zh: 'Harman Dependency', en: 'Harman Dependency' },
  hd_caption: { zh: (cp, aa) => `自動列出卡住 Pretest Fail case 的 Harman 票(${cp}${aa ? '、' + aa : ''})。NR1LB 票的 Team 寫 PM team 代表 MD 要處理,其他算 Harman;可在編輯裡手動改。Category、Item、Priority、Target、Impact 可編輯,存檔後所有人都看得到。`,
                en: (cp, aa) => `Lists the Harman tickets holding up failing Pretest cases (${cp}${aa ? ', ' + aa : ''}). An NR1LB ticket whose Team is "PM team" is MD's to act on; anything else is Harman's (override under Edit). Category, item, priority, target and impact are editable and shared once saved.` },
  hd_th_cat: { zh: 'Category', en: 'Category' },
  hd_th_item: { zh: 'Dependency item', en: 'Dependency item' },
  hd_th_jira: { zh: 'Jira', en: 'Jira' },
  hd_th_prio: { zh: 'Priority', en: 'Priority' },
  hd_th_target: { zh: 'Target', en: 'Target' },
  hd_th_cases: { zh: 'Blocked cases', en: 'Blocked cases' },
  hd_cases_typed: { zh: '手動填寫', en: 'entered by hand' },
  hd_cases_ph: { zh: p => `${p} case ID`, en: p => `${p} case IDs` },
  hd_th_impact: { zh: 'Impact / Status', en: 'Impact / Status' },
  hd_th_hide: { zh: '隱藏', en: 'Hide' },
  hd_th_owner: { zh: '處理方', en: 'Action owner' },
  hd_own_H: { zh: 'Harman', en: 'Harman' },
  hd_own_M: { zh: 'MD', en: 'MD' },
  hd_own_auto: { zh: s2 => `自動(${s2})`, en: s2 => `Auto (${s2})` },
  hd_grp_H: { zh: n => `Harman 要處理(${n})`, en: n => `Harman to act (${n})` },
  hd_grp_M: { zh: n => `MD 要處理(${n})`, en: n => `MD to act (${n})` },
  hd_slide_H: { zh: 'Harman 要處理的 Dependency', en: 'Harman Dependency: Harman to act' },
  hd_slide_M: { zh: 'MD 要處理的 Dependency', en: 'Harman Dependency: MD to act' },
  hd_slide_pm: { zh: 'NR1LB 票 Team = PM team', en: 'NR1LB Team = PM team' },
  hd_team: { zh: tm => `Team: ${tm}`, en: tm => `Team: ${tm}` },
  hd_edit: { zh: '✎ 編輯', en: '✎ Edit' },
  hd_cancel: { zh: '取消', en: 'Cancel' },
  hd_save: { zh: '儲存', en: 'Save' },
  hd_saving: { zh: '儲存中…', en: 'Saving…' },
  hd_saved: { zh: '已儲存', en: 'Saved' },
  hd_add: { zh: '+ 新增項目', en: '+ Add item' },
  hd_del: { zh: '刪除', en: 'Delete' },
  hd_dl: { zh: '⬇ 下載 MD 簡報', en: '⬇ Download MD slides' },
  hd_status: { zh: s2 => `Harman: ${s2}`, en: s2 => `Harman: ${s2}` },
  hd_impact_hint: { zh: '一行一點;開頭打 ! 的那行在簡報裡會變紅色粗體', en: 'One point per line; a line starting with ! turns red and bold in the slides' },
  hd_done_hidden: { zh: n => `已隱藏 ${n} 張 Jira 狀態為 Done 的 Harman 票(按「Edit」可看到)。`, en: n => `${n} Harman ticket${n > 1 ? 's' : ''} with Jira status Done hidden (shown under Edit).` },
  hd_done_tag: { zh: 'Done,不顯示在列表和投影片', en: 'Done — left out of the view and slides' },
  hd_keep: { zh: '關閉後仍追蹤', en: 'Still chase after close' },
  hd_none: { zh: '目前沒有 Pretest Fail case 在等 Harman 票。', en: 'No failing Pretest case is waiting on a Harman ticket.' },
  hd_tag_item: { zh: k => `Harman 標記(未連 NR1LB):${k}`, en: k => `Tagged Harman, no NR1LB link: ${k}` },
  hd_meta: { zh: (d, w) => `最後編輯:${d} by ${w}`, en: (d, w) => `Last edited ${d} by ${w}` },
  hh_heading: { zh: '歷史', en: 'History' },
  hh_caption: { zh: (a, b) => `上面表格的變化:手動編輯從 2026-12-16 起、每日自動紀錄從 ${a} 起,最後一次 ${b}。`, en: (a, b) => `What changed in the table above: hand edits since 2026-12-16, daily automatic record since ${a}, last run ${b}.` },
  hh_caption_new: { zh: '上面表格的變化:手動編輯從 2026-12-16 起;每日自動紀錄從下一次更新開始。', en: 'What changed in the table above: hand edits since 2026-12-16; the daily automatic record starts with the next refresh.' },
  hh_left: { zh: n => `已離開列表的票(${n})`, en: n => `Tickets no longer listed (${n})` },
  hh_th_rec: { zh: '最後的紀錄', en: 'Last recorded' },
  hh_th_why: { zh: '為什麼離開', en: 'Why it left' },
  hh_th_next: { zh: '接著追蹤', en: 'Followed in' },
  hh_th_when: { zh: '時間', en: 'When' },
  hh_th_what: { zh: '改了什麼', en: 'Change' },
  hh_th_bug: { zh: '卡住的 bug', en: 'Blocked bug' },
  hh_th_closed: { zh: '結案日', en: 'Closed' },
  hh_no_rec: { zh: '沒有手填內容', en: 'Nothing entered by hand' },
  hh_same_bug: { zh: k => `卡住同一張 bug:${k}`, en: k => `Blocks the same bug: ${k}` },
  hh_st_done: { zh: 'Jira 已關閉', en: 'Closed in Jira' },
  hh_st_hidden: { zh: '手動隱藏', en: 'Hidden by hand' },
  hh_st_gone: { zh: '沒有 Fail case 在等', en: 'No failing case waits on it' },
  hh_log: { zh: n => `變更紀錄(${n})`, en: n => `Change log (${n})` },
  hh_before: { zh: n => `建表前就結案的 Harman 票(${n})`, en: n => `Harman tickets closed before the table existed (${n})` },
  hh_before_note: { zh: '這張表 2026-12-16 才建立。這些票是依 11 月以來的 Pretest 結果和 Jira 連結找回來的。', en: 'The table was created on 2026-12-16. These were traced from the Pretest results since November and their Jira links.' },
  hh_ev_add: { zh: '開始手填 / 新增', en: 'Entered / added by hand' },
  hh_ev_del: { zh: '手動刪除', en: 'Deleted by hand' },
  hh_ev_in: { zh: '出現在列表', en: 'Appeared on the list' },
  hh_ev_out: { zh: '離開列表:沒有 Fail case 在等', en: 'Left the list: no failing case waits on it' },
  hh_ev_done: { zh: 'Jira 已關閉', en: 'Closed in Jira' },
  hh_ev_reopen: { zh: 'Jira 重新開啟', en: 'Reopened in Jira' },
  hh_ev_status: { zh: 'Jira 狀態', en: 'Jira status' },
  hh_yes: { zh: '是', en: 'Yes' }, hh_no: { zh: '否', en: 'No' }, hh_auto: { zh: '自動', en: 'Auto' }, hh_empty: { zh: '(空白)', en: '(empty)' },
  hd_slide_sub: { zh: (d, src) => `更新 ${d} · Blocked cases 來自 ${src}`, en: (d, src) => `As of ${d} · blocked cases from ${src}` },
  hd_save_error: { zh: m => `儲存失敗:${m}`, en: m => `Could not save: ${m}` },
  pta_tab: { zh: p => `${p} 分析`, en: p => `${p} analysis` },
  pta_title: { zh: (n, s, r) => `${n} — ${s}${r ? ' · Round ' + r : ''}`, en: (n, s, r) => `${n} — ${s}${r ? ' · Round ' + r : ''}` },
  pta_c_rate: { zh: 'Pass 率', en: 'Pass rate' },
  pta_c_rate_sub: { zh: (n, a, b) => `兩輪都有的 ${n} 條:${a} → ${b}`, en: (n, a, b) => `${n} cases in both rounds: ${a} → ${b}` },
  pta_c_rate_first: { zh: (p, e) => `Pass ${p} / 已執行 ${e}`, en: (p, e) => `${p} pass of ${e} executed` },
  pta_c_kind: { zh: 'Fail:降級 / 延續', en: 'Fails: regressed / carried over' },
  pta_c_kind_sub: { zh: (r, c) => `Pass→Fail ${r} · 上一輪就 Fail ${c}`, en: (r, c) => `${r} Pass→Fail · ${c} failing since last round` },
  pta_c_kind_new: { zh: n => ` · 新 case 或原本未測 ${n}`, en: n => ` · ${n} new or not run before` },
  pta_c_kind_none: { zh: n => `共 ${n} 條 Fail / Block(沒有上一輪可比較)`, en: n => `${n} Fail / Block (no previous round)` },
  pta_c_owner: { zh: n => `${n} 條 Fail 歸屬`, en: n => `Who owns the ${n} fails` },
  pta_c_proj: { zh: '可轉 Pass 預估', en: 'Projected pass' },
  pta_c_proj_sub: { zh: (n, r) => `已修與判定全數通過:再 +${n} 條(≈${r})`, en: (n, r) => `if fixed + judgement cases pass: +${n} (≈${r})` },
  pta_cls_H: { zh: 'Harman', en: 'Harman' },
  pta_cls_M: { zh: 'MD 未修', en: 'MD open' },
  pta_cls_F: { zh: '已修待重測', en: 'Fixed, retest' },
  pta_cls_J: { zh: '判定(無 Bug)', en: 'Judgement (no bug)' },
  pta_h_sec: { zh: n => `${n} 條 Fail 依 Section`, en: n => `${n} fails by section` },
  pta_reg_n: { zh: n => `其中降級 ${n}`, en: n => `${n} regressed` },
  pta_h_lb: { zh: (h, n) => `Harman 相依(${n} 條中佔 ${h} 條)`, en: (h, n) => `Harman dependencies (${h} of ${n} fails)` },
  pta_th_lb: { zh: 'NR1LB', en: 'NR1LB' },
  pta_th_issue: { zh: '問題', en: 'Issue' },
  pta_th_cases: { zh: 'Case', en: 'Cases' },
  pta_th_status: { zh: '狀態', en: 'Status' },
  pta_lb_tag: { zh: 'Harman 標記(未連 NR1LB)', en: 'Tagged Harman (no NR1LB link)' },
  pta_lb_none: { zh: '沒有 Fail 等 Harman', en: 'No fail waits on Harman' },
  pta_lb_note: { zh: '一條 case 可能同時等多張 NR1LB;依 Jira 的 is blocked by 連結與 Harman Risk 標記。', en: 'One case can wait on several NR1LB tickets; from Jira "is blocked by" links and Harman risk tags.' },
  pta_h_act: { zh: '行動建議(自動)', en: 'Suggested actions (auto)' },
  pta_a_retest: { zh: n => `下一版 build 重測 ${n} 條:相關 Bug 已修 / Ready for test`, en: n => `Retest ${n} cases on the next build: their bugs are fixed / ready for test` },
  pta_a_judge: { zh: n => `${n} 條沒有開 Bug:確認判定標準或走 waiver`, en: n => `${n} cases have no bug: confirm the verdict or file a waiver` },
  pta_a_lb: { zh: (k, s, n) => `追 Harman ${k}${s ? `(${s})` : ''}:卡住 ${n} 條`, en: (k, s, n) => `Chase Harman ${k}${s ? ` (${s})` : ''}: holds up ${n} cases` },
  pta_a_lbdone: { zh: (k, n) => `${k} 已完成,確認 ${n} 條是否可解除 Block`, en: (k, n) => `${k} is done: check whether ${n} cases can be unblocked` },
  pta_a_who: { zh: (w, t2, n) => `${w} 手上 ${t2} 張未修票(影響 ${n} 條)`, en: (w, t2, n) => `${w} holds ${t2} open tickets (${n} cases)` },
  pta_a_reg: { zh: (s2, n) => `降級集中在 ${s2}(${n} 條)`, en: (s2, n) => `Regressions cluster in ${s2} (${n})` },
  pta_concl: { zh: (n, h, m, f, j, pr) => `${n} 條 Fail:Harman ${h}、MD 未修 ${m}、已修待重測 ${f}、判定 ${j}。已修與判定全數通過時,Pass 率可到 ≈${pr}。`,
               en: (n, h, m, f, j, pr) => `${n} fails: Harman ${h}, MD open ${m}, fixed awaiting retest ${f}, judgement ${j}. If the fixed and judgement cases pass, the pass rate reaches ≈${pr}.` },
  pta_list_h: { zh: 'Fail case 清單', en: 'Failing cases' },
  pta_list_all: { zh: n => `全部 ${n} 條`, en: n => `All ${n}` },
  pta_list_clear: { zh: '顯示全部', en: 'Show all' },
  pta_list_shown: { zh: (f, n) => `篩選:${f}(${n} 條)`, en: (f, n) => `Filter: ${f} (${n})` },
  pta_f_kind_reg: { zh: '降級', en: 'Regressed' },
  pta_f_kind_carried: { zh: '延續', en: 'Carried over' },
  pta_f_kind_new: { zh: '新 case / 原本未測', en: 'New / not run before' },
  pta_th_case: { zh: 'Case', en: 'Case' },
  pta_th_sec: { zh: 'Section', en: 'Section' },
  pta_th_test: { zh: '測試項目', en: 'Test' },
  pta_th_res: { zh: '結果', en: 'Result' },
  pta_th_owner: { zh: '歸屬', en: 'Owner' },
  pta_th_bug: { zh: 'Bug', en: 'Bug' },
  pta_th_remark: { zh: '備註', en: 'Remark' },
  pta_plan_heading_CP: { zh: 'CP 補救計畫(可編輯)', en: 'CP recovery plan (editable)' },
  pta_plan_heading_AA: { zh: 'AA 補救計畫(可編輯)', en: 'AA recovery plan (editable)' },
  pta_plan_caption: { zh: '自動建議之外,這裡寫判斷性的計畫與結論;按 Edit 編輯,存檔會 commit 到 repo。', en: 'Write the judgement calls here, beyond the auto suggestions; Edit, then save commits to the repo.' },
  ptg_team_all: { zh: '全部 Team', en: 'All teams' },
  ptg_plat_all: { zh: 'CP + AA', en: 'CP + AA' },
  ptg_who_all: { zh: '全部處理人', en: 'All assignees' },
  ptg_scope_open: { zh: '只看未完成', en: 'Open only' },
  ptg_scope_all: { zh: '全部(含已完成)', en: 'All (incl. done)' },
  ptg_copy: { zh: '📋 複製成文字', en: '📋 Copy as text' },
  ptg_copied: { zh: '已複製', en: 'Copied' },
  ptg_total: { zh: n => `共 <b>${n}</b> 張`, en: n => `<b>${n}</b> tickets` },
  ptg_ts: { zh: (a, b) => `TS 負責 <b>${a}</b> · 非 TS <b>${b}</b>`, en: (a, b) => `TS-owned <b>${a}</b> · non-TS <b>${b}</b>` },
  ptg_unplanned_n: { zh: n => `未排定 ${n}`, en: n => `${n} unscheduled` },
  ptg_late_n: { zh: n => `已過日期仍未完成 ${n}`, en: n => `${n} past their date and still open` },
  ptg_unknown_n: { zh: n => `另有 ${n} 張不在 Jira 匯出範圍、狀態未知(選「全部」可看到)`, en: n => `${n} more are outside the Jira export, status unknown (choose "All" to see them)` },
  ptg_search: { zh: '搜尋 key / summary / 標籤 / 留言', en: 'Search key / summary / tag / comments' },
  ptg_unassigned: { zh: '(未指派)', en: '(unassigned)' },
  ptg_due_days_over: { zh: n => `逾期 ${n} 天`, en: n => `${n}d overdue` },
  ptg_due_today: { zh: '今天', en: 'today' },
  ptg_due_days_left: { zh: n => `剩 ${n} 天`, en: n => `${n}d left` },
  ptg_no_due: { zh: '未設定', en: 'not set' },
  ptg_jira_cmts: { zh: 'Jira 留言(新 → 舊)', en: 'Jira comments (newest first)' },
  ptg_jira_more: { zh: (shown, total) => `只顯示最新 ${shown} 則,共 ${total} 則 — 到 Jira 看全部`, en: (shown, total) => `Showing the newest ${shown} of ${total} — open Jira for all` },
  ptg_jira_none: { zh: 'Jira 上沒有留言', en: 'No comments on Jira' },
  ptg_jira_missing: { zh: '這次建置沒有抓到 Jira 留言(下次排程重建後就會出現)', en: 'This build carried no Jira comments (they appear after the next scheduled rebuild)' },
  ptg_dash_cmts: { zh: 'Dashboard 備註(和下方 Bug 清單的 💬 是同一串)', en: 'Dashboard notes (same thread as 💬 in the Bug list below)' },
  ptb_unplanned: { zh: '未排定', en: 'Unscheduled' },
  ptb_unplanned_sub: { zh: '把卡片拖到右邊的日期', en: 'Drag cards onto a date' },
  ptb_new_date: { zh: '新增日期', en: 'New date' },
  ptb_new_label: { zh: '說明(選填,例如 BSP R8)', en: 'Label (optional, e.g. BSP R8)' },
  ptb_add: { zh: '＋ 新增日期', en: '＋ Add date' },
  ptb_add_need_date: { zh: '請先選一個日期', en: 'Pick a date first' },
  ptb_add_exists: { zh: d => `${d} 已經有了`, en: d => `${d} already exists` },
  ptb_drop_here: { zh: '拖曳卡片到這裡', en: 'Drop cards here' },
  ptb_sub_head: { zh: (d, n) => `子任務 ${d}/${n} 完成`, en: (d, n) => `Subtasks ${d}/${n} done` },
  ptb_sub_tip: { zh: '展開或收合子任務', en: 'Show or hide subtasks' },
  ptb_group_head: { zh: k => `Blocked by ${k}`, en: k => `Blocked by ${k}` },
  ptb_group_tip: { zh: '同一張 NR1LB 票擋住、排在同一欄的卡片;拖這一組會整組一起移動,包含被上方篩選藏起來的。要單獨移一張,點開卡片用「看板日期」改。',
                   en: 'Cards in this column held up by the same NR1LB ticket; dragging the group moves all of them, including any the filters above hide. To move one card on its own, open it and change its board date.' },
  ptb_group_hidden: { zh: (n, tot) => `顯示 ${n} / 共 ${tot}`, en: (n, tot) => `${n} shown / ${tot} in all` },
  ptb_del_lane: { zh: '刪除這個日期', en: 'Delete this date' },
  ptb_edit_lane: { zh: '修改說明', en: 'Edit label' },
  ptb_edit_prompt: { zh: d => `${d} 的說明:`, en: d => `Label for ${d}:` },
  ptb_del_confirm: { zh: (d, n) => `刪除 ${d}?${n ? `上面的 ${n} 張卡片會回到「未排定」。` : ''}`, en: (d, n) => `Delete ${d}?${n ? ` Its ${n} cards go back to "Unscheduled".` : ''}` },
  ptb_saving: { zh: '儲存中…', en: 'Saving…' },
  ptb_saved: { zh: '已儲存', en: 'Saved' },
  ptb_need_token: { zh: '要先設定 🔑 GitHub token 才能存看板', en: 'Set the 🔑 GitHub token first to save the board' },
  ptb_save_error: { zh: m => `看板儲存失敗,已還原:${m}`, en: m => `Could not save the board (change undone): ${m}` },
  ptb_f_plat: { zh: '平台', en: 'Platform' },
  ptb_f_team: { zh: 'Team', en: 'Team' },
  ptb_f_who: { zh: '處理人', en: 'Assignee' },
  ptb_f_status: { zh: '狀態', en: 'Status' },
  ptb_f_jira_due: { zh: 'Jira Due date', en: 'Jira due date' },
  ptb_f_lane: { zh: '看板日期', en: 'Board date' },
  ptg_summary_btn: { zh: '🧾 產生 Summary', en: '🧾 Summary' },
  ptg_plat_all_bug: { zh: 'Pretest + Highest + 標籤', en: 'Pretest + Highest + tagged' },
  ptg_plat_pt: { zh: '只看 Pretest', en: 'Pretest only' },
  ptg_plat_hi: { zh: '只看 Highest(非 Pretest)', en: 'Highest (non-pretest) only' },
  pts_heading_bug: { zh: 'Bug Summary(Pretest + Highest)', en: 'Bug summary (pretest + Highest)' },
  pts_title_bug: { zh: (d, c) => `Bug Summary — Pretest + Highest(${d},危險線 ${c})`, en: (d, c) => `Bug summary — pretest + Highest (${d}, danger line ${c})` },
  pts_bug_pt_split: { zh: (cp, aa) => `CP ${cp} · AA ${aa}(兩邊都寫的各算一次)`, en: (cp, aa) => `CP ${cp} · AA ${aa} (tickets naming both count on each)` },
  pts_bug_hi: { zh: 'Highest(非 Pretest)', en: 'Highest (non-pretest)' },
  pts_heading: { zh: 'Pretest Bug Summary', en: 'Pretest bug summary' },
  pts_title: { zh: (d, c) => `Pretest Bug Summary(${d},危險線 ${c})`, en: (d, c) => `Pretest bug summary (${d}, danger line ${c})` },
  pts_cutoff: { zh: '危險日期(晚於此日即危險)', en: 'Danger date (later = at risk)' },
  pts_copy: { zh: '📋 複製', en: '📋 Copy' },
  pts_lang: { zh: '語言', en: 'Language' },
  pts_lang_both: { zh: '中英對照', en: '中文 + English' },
  pts_copied: { zh: '已複製 — 到「📝 整體現狀」按 Edit 貼上即可保留格式', en: 'Copied — paste into 📝 Summary → Edit to keep the formatting' },
  pts_caption: { zh: '依目前看板的日期、Risk 標記與備註即時產生,範圍是所有未完成的 pretest bug(不受上方篩選影響)。', en: 'Built live from the board dates, risk marks and notes, over every open pretest bug (the board filters do not apply).' },
  pts_h_overall: { zh: n => `整體:未完成 ${n} 張`, en: n => `Overall: ${n} open` },
  pts_plat_line: { zh: (name, n, ts, non, risk) => `${name}:${n} 張(TS ${ts} · 非 TS ${non} · Risk ${risk})`, en: (name, n, ts, non, risk) => `${name}: ${n} open (TS ${ts} · non-TS ${non} · risk ${risk})` },
  pts_plat_lanes: { zh: s => `看板日期:${s}`, en: s => `Board dates: ${s}` },
  pts_plat_unplanned: { zh: n => `未排定:${n}`, en: n => `Unscheduled: ${n}` },
  pts_both: { zh: n => `其中 ${n} 張標題同時寫 PCTS 與 Facets,CP、AA 各算一次`, en: n => `${n} tickets name both PCTS and Facets and are counted on both sides` },
  pts_h_dates: { zh: c => `時程(危險線 ${c})`, en: c => `Dates (danger line ${c})` },
  pts_late: { zh: (c, n) => `⚠ 排在 ${c} 之後:${n} 張`, en: (c, n) => `⚠ Scheduled after ${c}: ${n}` },
  pts_late_none: { zh: c => `看板上沒有排在 ${c} 之後的票`, en: c => `Nothing on the board is scheduled after ${c}` },
  pts_on_cut: { zh: (c, n) => `剛好排在 ${c}(沒有緩衝):${n} 張`, en: (c, n) => `Scheduled on ${c} itself (no buffer): ${n}` },
  pts_overdue: { zh: n => `已過看板日期仍未完成:${n} 張`, en: n => `Past their board date and still open: ${n}` },
  pts_unplanned: { zh: n => `未排定日期:${n} 張`, en: n => `No board date yet: ${n}` },
  pts_un_due_late: { zh: (c, s) => `⚠ Jira due date 晚於 ${c}:${s}`, en: (c, s) => `⚠ Jira due date after ${c}: ${s}` },
  pts_un_no_due: { zh: s => `連 Jira due date 也沒有:${s}`, en: s => `No Jira due date either: ${s}` },
  pts_un_due_ok: { zh: n => `其餘 ${n} 張的 Jira due date 在危險線之前`, en: n => `The other ${n} have a Jira due date before the danger line` },
  pts_h_risk: { zh: n => `Risk:${n} 張`, en: n => `Risks: ${n}` },
  pts_risk_none: { zh: '目前沒有標記 Risk 的未完成票', en: 'No open ticket is marked as a risk' },
  pts_no_tag: { zh: '(未標籤)', en: '(no tag)' },
  pts_board: { zh: d => `看板 ${d}`, en: d => `board ${d}` },
  pts_unsched: { zh: '未排定', en: 'unscheduled' },
  pts_from_jira: { zh: '[Jira 留言] ', en: '[Jira comment] ' },
  pts_no_reason: { zh: '尚未寫原因(沒有備註)', en: 'no reason written yet' },
  pts_un_due_late_n: { zh: (c, n) => `Jira due date 晚於 ${c}:${n} 張`, en: (c, n) => `Jira due date after ${c}: ${n}` },
  pts_un_no_due_n: { zh: n => `連 Jira due date 也沒有:${n} 張`, en: n => `No Jira due date either: ${n}` },
  pts_risk_tag_n: { zh: (g, n) => `${g}:${n} 張`, en: (g, n) => `${g}: ${n}` },
  pts_n_unsched: { zh: n => `未排定 ${n}`, en: n => `${n} unscheduled` },
  pts_n_after: { zh: (n, c) => `${c} 之後 ${n}`, en: (n, c) => `${n} after ${c}` },
  pts_n_on_cut: { zh: (n, c) => `剛好 ${c} ${n}`, en: (n, c) => `${n} on ${c}` },
  pts_n_no_reason: { zh: n => `沒寫原因 ${n}`, en: n => `${n} without a reason` },
  pts_n_unsched_or_after: { zh: (n, c) => `未排定或 ${c} 之後 ${n}`, en: (n, c) => `${n} unscheduled or after ${c}` },
  pts_n_not_risk: { zh: n => `未標 Risk ${n}`, en: n => `${n} not marked as risk` },
  pts_lb_done_short: { zh: '已完成,確認可否解除 Block', en: 'done — check whether they can be unblocked' },
  pts_h_harman_n: { zh: (k, b, cp, aa) => `Harman 相依:${k} 張 NR1LB 票,卡住 ${b} 張 bug,測試案例 CP ${cp} / AA ${aa}`, en: (k, b, cp, aa) => `Harman dependency: ${k} NR1LB tickets holding up ${b} bugs, test cases CP ${cp} / AA ${aa}` },
  pts_h_harman: { zh: n => `Harman 相依:提到 ${n} 張 NR1LB 票`, en: n => `Harman dependency: ${n} NR1LB tickets referenced` },
  pts_lb_line: { zh: (k, s, n, cp, aa) => `${k}${s ? `(${s})` : ''}:卡住 ${n} 張 bug,影響測試案例 CP ${cp} / AA ${aa}`, en: (k, s, n, cp, aa) => `${k}${s ? ` (${s})` : ''}: holds up ${n} bugs, test cases CP ${cp} / AA ${aa}` },
  pts_not_risk: { zh: '尚未標 Risk', en: 'not marked as a risk' },
  pts_lb_late: { zh: (n, c) => `其中 ${n} 張未排定或排在 ${c} 之後`, en: (n, c) => `${n} of them are unscheduled or after ${c}` },
  pts_lb_missing: { zh: n => `⚠ 標了 Harman 相依卻沒提到任何 NR1LB 票:${n} 張(建議補上 Harman 票號)`, en: n => `⚠ Marked Harman-dependent but no NR1LB ticket mentioned: ${n} (add the Harman ticket)` },
  pts_lb_done: { zh: k => `${k} 已完成 — 確認這些 bug 是否可以解除 Block / 重測`, en: k => `${k} is done — check whether these bugs can be unblocked / retested` },
  pts_lb_none: { zh: '未完成的票裡沒有提到任何 NR1LB 票', en: 'No open ticket mentions an NR1LB ticket' },
  risk_badge: { zh: '⚠ Risk', en: '⚠ Risk' },
  risk_tip: { zh: (by, at) => `由 ${by} 在 ${at} 標記為 Risk`, en: (by, at) => `Marked as a risk by ${by} on ${at}` },
  risk_need_token: { zh: '要先設定 🔑 GitHub token 才能標記 Risk', en: 'Set the 🔑 GitHub token first to mark risks' },
  risk_save_error: { zh: m => `Risk 標記儲存失敗:${m}`, en: m => `Could not save the risk mark: ${m}` },
  ptb_f_risk: { zh: 'Risk', en: 'Risk' },
  ptb_risk_on: { zh: '⚠ 標記為 Risk', en: '⚠ Mark as risk' },
  ptb_risk_off: { zh: '取消 Risk 標記', en: 'Remove risk mark' },
  ptb_risk_hint: { zh: '標籤會跟著 ⚠ Risk 一起出現在每個清單;儲存標籤時若還沒標 Risk 會一併標上。卡片上另外顯示這張票最新的 Dashboard 備註,詳細說明寫在下面的備註欄', en: 'The tag shows with ⚠ Risk in every list; saving a tag also marks the ticket as a risk. The card also shows the newest dashboard note — write details in the notes below' },
  ptb_risk_no_note: { zh: '(還沒有 Dashboard 備註)', en: '(no dashboard note yet)' },
  ptg_risk_only: { zh: '只看 Risk', en: 'Risks only' },
  ptg_risk_any: { zh: 'Risk / 標籤:不篩選', en: 'Risk / tag: any' },
  ptg_blk_any: { zh: 'Blocked:不篩選', en: 'Blocked: any' },
  ptg_blk_nostat: { zh: '排除 Blocked 狀態', en: 'Hide status Blocked' },
  ptg_blk_nolink: { zh: '排除所有被擋的(含 blocked by NR1LB)', en: 'Hide all blocked (incl. blocked by NR1LB)' },
  ptg_blk_only: { zh: '只看被擋的', en: 'Blocked only' },
  ptb_risk_label_ph: { zh: 'Risk 標籤(例如 Harman 依賴、影響認證)', en: 'Risk tag (e.g. Harman dependency)' },
  ptb_risk_label_save: { zh: '儲存標籤', en: 'Save tag' },
  ptg_risk_n: { zh: n => `⚠ Risk ${n}`, en: n => `⚠ ${n} risks` },
  ptb_f_updated: { zh: m => `看板最後更新:${m}`, en: m => `Board last saved: ${m}` },
  pt_notes_caption: { zh: '描述這一輪 pretest 的 bug 整體現狀:主要 blocker、狀態分布、卡在誰身上、下一步。與統計數據頁的專案總覽用同一組編輯工具與同一把 token', en: 'The overall pretest bug picture — main blockers, status spread, who things wait on, next steps. Same editor and same token as the project overview on the Stats tab' },
  bug_notes_heading: { zh: 'Bug 備註(可編輯)', en: 'Bug notes (editable)' },
  bug_notes_caption: { zh: '這一頁的自由筆記:本週重點票、卡在誰身上、與 RD／QA 約定的事項。與統計數據頁的專案總覽用同一組編輯工具與同一把 token', en: 'Free-text notes for this tab — key tickets this week, who things are blocked on, agreements with RD/QA. Same editor and same token as the project overview on the Stats tab' },
  notes_empty: { zh: '尚未填寫,點擊「編輯」開始撰寫', en: 'Not filled in yet — click Edit to add notes' },
  notes_meta: { zh: (at, who) => `最後更新:${String(at).slice(0, 10)} by ${who}`, en: (at, who) => `Last updated ${String(at).slice(0, 10)} by ${who}` },
  notes_meta_never: { zh: '尚未儲存過任何內容', en: 'Nothing saved yet' },
  notes_meta_unknown: { zh: '不明', en: 'someone' },
  edit_button: { zh: '編輯', en: 'Edit' },
  cancel_button: { zh: '取消', en: 'Cancel' },
  save_button: { zh: '儲存', en: 'Save' },
  saving_button: { zh: '儲存中…', en: 'Saving…' },
  notes_token_prompt: { zh: '請貼上具備此 repo 寫入權限的 GitHub Personal Access Token(僅會存在你自己瀏覽器裡,不會傳給任何第三方):', en: 'Paste a GitHub Personal Access Token with write access to this repo (stored only in your own browser, never sent anywhere else):' },
  notes_name_prompt: { zh: '你的名字(會顯示在「最後更新」旁):', en: 'Your name (shown next to "last updated"):' },
  notes_saved_msg: { zh: '已儲存!其他人重新整理頁面後,大約 1 分鐘內就會看到最新內容。', en: 'Saved! Others will see the update within about a minute after refreshing the page.' },
  notes_indent_hint: { zh: '提示:Tab 縮排(建立子項目)、Shift+Tab 取消縮排;貼上的格式會自動保留,連結存檔後可直接點擊。截圖可以直接貼進來,會自動縮到長邊 1400px 並隨內容一起存檔;點圖片後可拖曳右下角的方塊,或用下方的百分比調整大小', en: 'Tip: Tab indents (makes a sub-item), Shift+Tab outdents. Pasted formatting is kept, and links become clickable once saved. Screenshots can be pasted straight in — they are scaled to 1400px on the long edge and saved with the note. Click an image, then drag the corner square or use the percentage controls to resize it' },
  notes_img_too_big: { zh: '這張圖片即使縮小後仍超過 1.5 MB,沒有貼上。請先裁切,或改貼一個連結', en: 'This image is still over 1.5 MB after scaling, so it was not inserted. Crop it first, or paste a link instead' },
  notes_img_size: { zh: '大小', en: 'Size' },
  notes_img_delete: { zh: '刪除', en: 'Remove' },
  notes_img_drag: { zh: '拖曳右下角可調整大小', en: 'Drag this corner to resize' },
  notes_img_hint: { zh: '點圖片可以調整顯示大小', en: 'Click an image, then drag the corner square or use the percentage controls to resize it' },
  notes_img_failed: { zh: '這張圖片讀不進來。請先用截圖工具存成 PNG／JPG 檔,再從檔案貼上', en: 'That image could not be read. Save it as a PNG/JPG file first, then paste from the file' },
  notes_body_too_big: { zh: total => `內容有 ${total} MB,超過 3 MB 的上限——存下去會讓每個看這個頁面的人都下載這麼多。請刪掉幾張圖,或改貼連結`, en: total => `The note is ${total} MB, over the 3 MB limit — saving it would make everyone who opens this page download that much. Remove an image or two, or link to them instead` },
  notes_tb_bold: { zh: '粗體', en: 'Bold' },
  notes_tb_italic: { zh: '斜體', en: 'Italic' },
  notes_tb_underline: { zh: '底線', en: 'Underline' },
  notes_tb_color_green: { zh: '綠色(進度/日期)', en: 'Green (on track / dates)' },
  notes_tb_color_red: { zh: '紅色(風險)', en: 'Red (risk)' },
  notes_tb_color_orange: { zh: '橘色(注意)', en: 'Orange (watch)' },
  notes_tb_color_none: { zh: '取消顏色', en: 'Clear colour' },
  notes_tb_bullet: { zh: '項目符號', en: 'Bullet list' },
  notes_tb_outdent: { zh: '減少縮排', en: 'Outdent' },
  notes_tb_indent: { zh: '增加縮排', en: 'Indent' },
  notes_tb_link: { zh: '插入連結', en: 'Insert link' },
  notes_tb_unlink: { zh: '移除連結', en: 'Remove link' },
  notes_tb_clear: { zh: '清除格式', en: 'Clear formatting' },
  notes_link_prompt: { zh: '請輸入網址(http:// 或 https:// 開頭)', en: 'Enter a URL (must start with http:// or https://)' },
  notes_save_error: { zh: msg => `儲存失敗:${msg}`, en: msg => `Save failed: ${msg}` },
  notes_change_token: { zh: '更換 Token', en: 'Change token' },
  refresh_data_button: { zh: '🔄 更新最新資料', en: '🔄 Refresh latest data' },
  refreshing_data_button: { zh: '觸發中…', en: 'Triggering…' },
  refresh_data_confirm: { zh: '這會觸發 GitHub Actions 重新抓取 Jira 最新資料並重建整個網站,通常需要 1-2 分鐘完成。確定要繼續嗎?', en: 'This will trigger GitHub Actions to fetch the latest Jira data and rebuild the whole site, usually taking 1-2 minutes. Continue?' },
  refresh_data_success: { zh: '已觸發更新!請等待約 1-2 分鐘後重新整理頁面查看最新資料。', en: 'Update triggered! Please wait about 1-2 minutes, then refresh the page to see the latest data.' },
  refresh_data_error: { zh: msg => `觸發失敗:${msg}`, en: msg => `Trigger failed: ${msg}` },
  refresh_step_dispatching: { zh: '正在觸發 GitHub Actions…', en: 'Triggering GitHub Actions…' },
  refresh_step_waiting: { zh: '已觸發,等待 GitHub 建立執行紀錄…', en: 'Triggered — waiting for the run to appear…' },
  refresh_step_queued: { zh: '排隊中,等待 GitHub 配置執行機器…', en: 'Queued — waiting for a runner…' },
  refresh_step_running: { zh: (job, done, total) => `執行中:${job}(${done}/${total} 個步驟)`, en: (job, done, total) => `Running: ${job} (${done}/${total} steps)` },
  refresh_step_done: { zh: '✅ 更新完成,重新整理頁面就會看到最新資料', en: '✅ Update finished — reload the page to see the latest data' },
  refresh_step_failed: { zh: c => `❌ 更新失敗(${c})`, en: c => `❌ Update failed (${c})` },
  refresh_step_timeout: { zh: '已經超過 10 分鐘還沒跑完,請到 GitHub 看執行紀錄', en: 'Still running after 10 minutes — check the run log on GitHub' },
  refresh_step_poll_error: { zh: msg => `已觸發,但查不到進度(${msg})`, en: msg => `Triggered, but progress can't be read (${msg})` },
  refresh_elapsed: { zh: s => `已經過 ${s}`, en: s => `${s} elapsed` },
  refresh_reload_button: { zh: '重新整理頁面', en: 'Reload page' },
  cards_reorder_hint: { zh: '拖曳卡片標題可調整這一頁的排列順序(只影響你自己的瀏覽器,重新整理後仍會記得)', en: 'Drag a card title to reorder this page (saved in your own browser only)' },
  cards_reset_order: { zh: '恢復預設順序', en: 'Reset order' },
  share_button: { zh: '🔗 分享', en: '🔗 Share' },
  share_heading: { zh: tab => `分享連結(目前在「${tab}」)`, en: tab => `Share a link (currently on “${tab}”)` },
  share_all_tabs: { zh: '讓對方看到全部頁籤', en: 'Let them see every tab' },
  share_copy: { zh: '複製連結', en: 'Copy link' },
  share_copied: { zh: '已複製', en: 'Copied' },
  share_note: {
    zh: '這個網址是公開的,整份儀表板的資料都在同一個檔案裡。不勾的連結只是讓對方一打開停在這一頁、其他頁籤不顯示 —— 它不是權限控制,對方把網址參數刪掉就看得到全部。真的不能給的東西,不要放進這個儀表板。',
    en: 'This URL is public and the whole dashboard lives in one file. Leaving the box unticked only opens the link on this tab and hides the others — it is not access control, and anyone can see everything by deleting the parameter. Anything that truly cannot be shared does not belong on this dashboard.',
  },
  issue_notes_heading: { zh: '問題處理經驗', en: 'Issue post-mortems' },
  issue_notes_caption: { zh: '已經釐清根因的問題紀錄,點標題展開。留這些是為了下次遇到類似症狀時,不用再從 log 重新推一次', en: 'Write-ups of issues whose root cause is settled — click a title to expand. Kept so the next similar symptom does not have to be re-derived from logs' },
  audio_guide_heading: { zh: 'Audio 系統學習手冊', en: 'Audio system handbook' },
  audio_guide_caption: { zh: 'R1L-R 音訊架構(SYS3_CFTS019 SYSAD)與 CPAA Audio Team 30 個稽核問題的對照整理;先看架構再看問題,多數問題都落在架構圖上的同一兩個節點', en: 'The R1L-R audio architecture (SYS3_CFTS019 SYSAD) set against the 30 open CPAA audio audit questions — read the architecture first, and most of the questions land on the same one or two nodes' },
  issue_notes_empty: { zh: '目前沒有紀錄', en: 'No entries yet' },
  trace_missing: { zh: '尚未產生 traceability.json,這個頁籤沒有資料可以顯示', en: 'traceability.json has not been generated — nothing to show on this tab' },
  trace_source: { zh: (src, date) => `來源:${src} · 對照 Jira 連結關係產生於 ${date}`, en: (src, date) => `Source: ${src} · Jira links resolved on ${date}` },
  trace_tile_req: { zh: '需求項目', en: 'Requirements' },
  trace_tile_swe1: { zh: 'SWE1 票', en: 'SWE1 tickets' },
  trace_tile_swe2: { zh: 'SWE2 票', en: 'SWE2 tickets' },
  trace_tile_covered: { zh: '已關聯 SWE3 的 SWE2', en: 'SWE2 with a linked SWE3' },
  trace_tile_swe3: { zh: 'SWE3 票', en: 'SWE3 tickets' },
  trace_tile_sub_cover: { zh: (pct, gap) => `覆蓋率 ${pct}%,尚缺 ${gap} 張`, en: (pct, gap) => `${pct}% covered, ${gap} still missing` },
  trace_tile_sub_done: { zh: (d, total, pct) => `完成 ${d} / ${total}(${pct}%)`, en: (d, total, pct) => `${d} / ${total} done (${pct}%)` },
  trace_tile_sub_owner: { zh: n => `分屬 ${n} 位 owner`, en: n => `across ${n} owners` },
  trace_owner_heading: { zh: 'Owner 統計(依 SWE2 票數排序)', en: 'Per-owner summary (sorted by SWE2 count)' },
  trace_owner_caption: { zh: '已套用你改過的 owner(改一張票就會即時搬到新的 owner);同一筆需求的票若分屬不同 owner,會同時計入雙方。點任一列可跳到下方該 owner 的明細;覆蓋率 = 有關聯 SWE3 的 SWE2 佔該 owner 全部 SWE2 的比例', en: 'Reflects your owner edits (re-assigning a ticket moves its counts immediately). A requirement whose tickets belong to different owners is counted under each. Click a row to jump to that owner below. Coverage = share of the owner\'s SWE2 tickets that have a linked SWE3' },
  trace_th_owner: { zh: 'Owner', en: 'Owner' },
  trace_th_req: { zh: '需求', en: 'Reqs' },
  trace_th_swe1: { zh: 'SWE1', en: 'SWE1' },
  trace_th_swe2: { zh: 'SWE2', en: 'SWE2' },
  trace_th_covered: { zh: '有 SWE3', en: 'With SWE3' },
  trace_th_coverage: { zh: 'SWE3 覆蓋率', en: 'SWE3 coverage' },
  trace_th_swe3done: { zh: 'SWE3 完成', en: 'SWE3 done' },
  trace_assignee_heading: { zh: 'SWE2 Assignee 統計(依 Jira 現況)', en: 'Per-assignee summary (current Jira assignee of each SWE2)' },
  trace_assignee_caption: { zh: '以每張 SWE2 票在 Jira 上的 assignee 分組,同一張票只算一次。這跟上面的 Owner 不一樣:Owner 是報告裡登記的需求負責人,assignee 是票現在掛在誰身上', en: 'Groups each SWE2 ticket by its current Jira assignee, counting every ticket once. This is not the Owner above: Owner is who the report says owns the requirement, assignee is who holds the ticket today' },
  trace_th_assignee: { zh: 'Assignee', en: 'Assignee' },
  trace_th_swe2done: { zh: 'SWE2 完成', en: 'SWE2 done' },
  trace_filter_all_assignee: { zh: '全部 Assignee', en: 'All assignees' },
  trace_unassigned: { zh: '(未指派)', en: '(unassigned)' },
  trace_th_confirmed: { zh: '已確認', en: 'Confirmed' },
  trace_confirm_label: { zh: '已與 owner 確認', en: 'Confirmed with owner' },
  trace_confirm_meta: { zh: (who, at) => `${who} · ${at}`, en: (who, at) => `${who} · ${at}` },
  trace_filter_confirm_any: { zh: '全部確認狀態', en: 'Any confirmation state' },
  trace_filter_confirm_no: { zh: '只看未確認', en: 'Only unconfirmed' },
  trace_filter_confirm_yes: { zh: '只看已確認', en: 'Only confirmed' },
  bug_comment_col: { zh: '留言', en: 'Notes' },
  bug_comment_only: { zh: '只看有留言', en: 'Commented only' },
  bug_comment_saving: { zh: '儲存中…', en: 'Saving…' },
  bug_comment_saved: { zh: '已儲存', en: 'Saved' },
  bug_comment_delete_confirm: { zh: '刪除這則留言?', en: 'Delete this comment?' },
  bug_comment_delete_title: { zh: '刪除這則留言', en: 'Delete this comment' },
  bug_comment_need_token: { zh: '要留言得先填 GitHub token(右上角的鑰匙按鈕)', en: 'Posting a comment needs a GitHub token — use the key button at the top right' },
  trace_comment_add: { zh: '送出', en: 'Post' },
  trace_comment_placeholder: { zh: '對這張票留言…', en: 'Comment on this ticket…' },
  trace_comment_empty: { zh: '還沒有留言', en: 'No comments yet' },
  trace_save_button: { zh: n => `儲存變更(${n})`, en: n => `Save changes (${n})` },
  trace_saving: { zh: '儲存中…', en: 'Saving…' },
  trace_saved: { zh: '已儲存', en: 'Saved' },
  trace_save_error: { zh: msg => `儲存失敗:${msg}`, en: msg => `Save failed: ${msg}` },
  header_token_button: { zh: '🔑 Token', en: '🔑 Token' },
  token_check_ok: { zh: n => `Token 可以用:已連上 ${n},有寫入權限。存筆記、上傳 Excel、更新最新資料都會用這把`, en: n => `Token works: connected to ${n} with write access. Notes, Excel uploads and data refresh all use it` },
  token_check_readonly: { zh: n => `Token 有效，但對 ${n} 沒有寫入權限。請在 GitHub 把這把 token 的 Contents 和 Actions 設成 Read and write`, en: n => `The token is valid but cannot write to ${n} — give it Contents and Actions: Read and write on GitHub` },
  token_check_401: { zh: 'GitHub 不接受這把 token(過期、被撤銷或貼錯了),請到 GitHub 重新產生一把', en: 'GitHub rejected this token (expired, revoked or mistyped) — generate a new one on GitHub' },
  token_check_other: { zh: m => `已存下 token,但檢查時出錯:${m}`, en: m => `Token saved, but the check failed: ${m}` },
  gh_err_401: { zh: 'GitHub token 無效或已過期,請按 🔑 按鈕重新設定', en: 'the GitHub token is invalid or has expired — set it again with the 🔑 button' },
  gh_err_403: { zh: 'token 沒有這個 repo 的寫入權限(需要 Contents: read and write)', en: 'the token has no write access to this repo (it needs Contents: read and write)' },
  trace_notes_meta: { zh: (at, who) => `確認與留言最後更新:${at} by ${who}`, en: (at, who) => `Confirmations and comments last updated ${at} by ${who}` },
  trace_notes_meta_never: { zh: '目前還沒有任何確認或留言', en: 'No confirmations or comments yet' },
  trace_owner_set: { zh: '設定確認後的 owner', en: 'Set the confirmed owner' },
  trace_owner_jira: { zh: n => `Jira:${n}`, en: n => `Jira: ${n}` },
  trace_owner_unassigned: { zh: 'Jira:未指派', en: 'Jira: unassigned' },
  trace_owner_ok: { zh: '確定', en: 'OK' },
  trace_owner_clear: { zh: '清除', en: 'Clear' },
  trace_moved_from: { zh: who => `← 原 owner:${who}`, en: who => `← originally ${who}` },
  trace_moved_to: { zh: who => `→ 已改由 ${who} 負責`, en: who => `→ moved to ${who}` },
  trace_owner_meta: { zh: (n, diff) => `owner 覆寫 ${n} 筆,其中 ${diff} 筆與 Jira 不同`, en: (n, diff) => `${n} owner overrides, ${diff} differ from Jira` },
  trace_name_prompt: { zh: '請輸入你的名字(會記錄在確認與留言上)', en: 'Your name (recorded on confirmations and comments)' },
  trace_collapse_hint: { zh: '點標題可收合', en: 'click to collapse' },
  trace_detail_heading: { zh: '明細清單(依 Owner 分組)', en: 'Detail by owner' },
  trace_detail_caption: { zh: '每個需求列出對應的 SWE1 與 SWE2 票,SWE2 後面接的是它關聯到的 SWE3 票與狀態', en: 'Each requirement lists its SWE1 and SWE2 tickets; each SWE2 is followed by the SWE3 it links to, with status' },
  trace_filter_all_owner: { zh: '全部 Owner', en: 'All owners' },
  trace_filter_gap: { zh: '只看缺 SWE3 的 SWE2', en: 'Only SWE2 without SWE3' },
  trace_filter_has: { zh: '只看已有 SWE3 的 SWE2', en: 'Only SWE2 with SWE3' },
  trace_filter_any: { zh: '全部 SWE2', en: 'All SWE2' },
  trace_search: { zh: '搜尋票號、需求 ID 或標題…', en: 'Search key, requirement ID or title…' },
  trace_no_swe3: { zh: '無 SWE3', en: 'no SWE3' },
  trace_na_label: { zh: '不適用(視為完成)', en: 'N/A (counted as done)' },
  trace_sug_summary: { zh: n => `可能對應的 SWE3 (${n})`, en: n => `Possible SWE3 (${n})` },
  trace_sug_threshold: { zh: '建議門檻', en: 'Suggest at' },
  trace_sug_top: { zh: '最多', en: 'Max' },
  trace_sug_off: { zh: '關閉', en: 'off' },
  trace_sug_caption: { zh: n => `已連結 SWE3 的 SWE2 不再給建議;其餘的會從 ${n} 張 SWE3 候選票裡,依標題相似度排序列出可能對應的票(點開才展開)。比對是每次開啟頁面時在瀏覽器裡即時算的`,
                       en: n => `A SWE2 that already has a SWE3 gets no suggestions; the rest are matched by title against ${n} SWE3 candidates, best first, collapsed until you open one. The matching runs in your browser on every page load` },
  trace_no_swe2: { zh: '此需求沒有對應的 SWE2 票', en: 'no SWE2 ticket for this requirement' },
  trace_savebar_text: { zh: n => `有 ${n} 筆修改還沒存`, en: n => `${n} unsaved change${n === 1 ? '' : 's'}` },
  trace_dirty_tag: { zh: '未儲存', en: 'unsaved' },
  trace_discard: { zh: '捨棄', en: 'Discard' },
  trace_discard_confirm: { zh: n => `捨棄這 ${n} 筆還沒儲存的修改?\n會重新讀取 repo 上的版本,改過的內容會消失。`,
                           en: n => `Discard these ${n} unsaved change(s)?\nThe version in the repo will be re-read and your edits will be gone.` },
  trace_filter_lane_swe2: { zh: '只顯示 SWE2', en: 'SWE2 only' },
  trace_filter_lane_all: { zh: 'SWE1 + SWE2', en: 'SWE1 + SWE2' },
  trace_owner_summary_swe2: { zh: (req, s2, cov) => `${req} 需求 · ${s2} SWE2 · SWE3 覆蓋 ${cov}%`, en: (req, s2, cov) => `${req} reqs · ${s2} SWE2 · ${cov}% SWE3 coverage` },
  trace_owner_summary: { zh: (req, s1, s2, cov) => `${req} 需求 · ${s1} SWE1 · ${s2} SWE2 · SWE3 覆蓋 ${cov}%`, en: (req, s1, s2, cov) => `${req} reqs · ${s1} SWE1 · ${s2} SWE2 · ${cov}% SWE3 coverage` },
  trace_empty_filter: { zh: '沒有符合條件的資料', en: 'Nothing matches the current filters' },
  refresh_view_run: { zh: '在 GitHub 查看執行紀錄', en: 'View the run on GitHub' },
  refresh_hide_button: { zh: '關閉', en: 'Dismiss' },
  bug_missing_caption: { zh: n => `共 ${n} 張票 (Bug 總數 ${BUGS.length} 張)`, en: n => `${n} tickets shown (out of ${BUGS.length} Bugs total)` },

  audio_not_done_count: { zh: '未完成數量', en: 'Not-done count' },
  audio_pct_sub: { zh: (p, d, t) => `完成率 ${p}%(${d} / ${t} 已完成)`, en: (p, d, t) => `${p}% complete (${d} / ${t} done)` },
  audio_group_heading: { zh: '依 SWE2 / SWE3 / SWE5 / Bug 分類', en: 'By SWE2 / SWE3 / SWE5 / Bug category' },
  audio_group_desc: { zh: 'summary 中含有「audio」的票,依 Issue Type 為 Bug,或 summary 中的 SWE 標記分類(另有少量未分類的票一併列出,SWE1 不列入統計)。其中 SWE2 只挑出 Label 包含「HighPriDep」的項目,SWE3/SWE5/Bug 不受此限', en: 'Tickets whose summary mentions "audio", categorized by Issue Type = Bug or by the SWE tag in the summary (a small number of uncategorized tickets are also listed; SWE1 is excluded from the count). SWE2 is restricted to items with a "HighPriDep" label; SWE3/SWE5/Bug are not' },
  audio_group_sub: { zh: (notDone, total, done, pct) => `未完成 · 共 ${total} 張,${done} 已完成 (${pct}%)`, en: (notDone, total, done, pct) => `Not done · ${total} total, ${done} done (${pct}%)` },
  audio_list_heading: { zh: 'Audio 票清單(僅未完成)', en: 'Audio ticket list (not-done only)' },
  audio_chip_all: { zh: n => `全部 (${n})`, en: n => `All (${n})` },
  audio_caption: { zh: (n, total) => `共 ${n} 張未完成票 (Audio 未完成總數 ${total} 張)`, en: (n, total) => `${n} not-done tickets shown (out of ${total} not-done Audio tickets total)` },
  audio_group_header_row: { zh: (name, n) => `${name} — 未完成 ${n} 張`, en: (name, n) => `${name} — ${n} not done` },

  pt_round: { zh: (n, src) => `Round ${n} · ${src}`, en: (n, src) => `Round ${n} · ${src}` },
  pt_pass_rate: { zh: 'Pass rate', en: 'Pass rate' },
  pt_fail_rate: { zh: 'Fail rate', en: 'Fail rate' },
  pt_block_rate: { zh: 'Block rate', en: 'Block rate' },
  pt_of: { zh: (n, d) => `${n} / ${d}`, en: (n, d) => `${n} / ${d}` },
  pt_cov_full: { zh: n => `全部 ${n} 題都執行了,沒有 N/A 或未執行`, en: n => `All ${n} cases executed — no N/A, none skipped` },
  pt_cov_part: { zh: (ex, tot, na, ne) => `已執行 ${ex} / ${tot} 題 —— N/A ${na}、未執行 ${ne},這些不列入上面的分母`,
                 en: (ex, tot, na, ne) => `${ex} of ${tot} executed — N/A ${na}, not executed ${ne}; neither is in the rates above` },
  ptc_heading: { zh: '與上一輪比較', en: 'Compared with the previous round' },
  ptc_caption: { zh: '用 Case ID 對齊上一輪和這一輪的測試結果,只看兩輪都有的 case;換新一輪 Excel 後會自動更新。', en: 'Matches each case ID between the previous and the current round, over cases present in both; updates by itself when a new round is uploaded.' },
  ptc_title: { zh: (a, b) => `Round ${a} → Round ${b}`, en: (a, b) => `Round ${a} → Round ${b}` },
  ptc_regress: { zh: '降級(Pass → Fail / Block)', en: 'Regressions (Pass → Fail / Block)' },
  ptc_improve: { zh: '改善(Fail / Block → Pass)', en: 'Fixed (Fail / Block → Pass)' },
  ptc_changed: { zh: '其他結果變化', en: 'Other result changes' },
  ptc_removed: { zh: '這一輪移除的 case', en: 'Cases dropped this round' },
  ptc_added: { zh: '這一輪新增的 case', en: 'Cases new this round' },
  ptc_tile_regress: { zh: '降級', en: 'Regressions' },
  ptc_tile_improve: { zh: '改善', en: 'Fixed' },
  ptc_tile_rate: { zh: '共同 case Pass 率', en: 'Pass rate, common cases' },
  ptc_tile_rate_sub: { zh: n => `兩輪都有的 ${n} 條`, en: n => `${n} cases in both rounds` },
  ptc_tile_scope: { zh: '範圍變化', en: 'Scope change' },
  ptc_tile_scope_sub: { zh: (r, a) => `移除 ${r} · 新增 ${a}`, en: (r, a) => `${r} dropped · ${a} added` },
  ptc_th_case: { zh: 'Case', en: 'Case' },
  ptc_th_sec: { zh: '分類', en: 'Section' },
  ptc_th_title: { zh: '測試項目', en: 'Test' },
  ptc_th_res: { zh: '結果', en: 'Result' },
  ptc_th_remark: { zh: '備註', en: 'Remark' },
  ptc_th_bug: { zh: 'Bug', en: 'Bug' },
  ptc_none: { zh: '無', en: 'None' },
  pt_denominator: {
    zh: '比率的分母是「已執行」= Pass + Fail + Block。沒跑到的題目不列入分母,否則一個還沒測的段落看起來會像測壞了;覆蓋率分開在每組右上角講。',
    en: 'The rates are over executed cases = Pass + Fail + Block. Cases that were never run stay out of the denominator — otherwise a section nobody has tested yet reads like one that failed. Coverage is stated separately per platform.',
  },
  pt_sections_heading: { zh: '各段落通過率', en: 'Pass rate by test section' },
  pt_sections_caption: { zh: '依通過率由低到高排,最需要看的排在最上面。整段沒有執行的排在最後。',
                         en: 'Worst first — the sections worth looking at are at the top. Sections with nothing executed sort to the end.' },
  pt_lists_heading: { zh: '清單', en: 'Lists' },
  pt_dl_csv: { zh: '⬇ CSV(目前這份)', en: '⬇ CSV (this list)' },
  pt_dl_xlsx: { zh: '⬇ Excel(全部)', en: '⬇ Excel (everything)' },
  pt_dl_done: { zh: n => `已下載 ${n} 列`, en: n => `${n} rows downloaded` },
  pt_dl_empty: { zh: '這份清單是空的', en: 'nothing in this list' },
  pt_dl_failed: { zh: '產生失敗', en: 'could not build the file' },
  pt_x_summary: { zh: '統計摘要', en: 'Summary' },
  pt_x_title: { zh: 'CPAA Pretest 結果', en: 'CPAA pretest results' },
  pt_x_platform: { zh: '平台', en: 'Platform' },
  pt_x_raw: { zh: '原始結果字串', en: 'Result as written' },
  pt_x_from: { zh: '記錄在', en: 'Recorded in' },
  pt_x_tagged: { zh: '實際標到的題數', en: 'Cases tagged' },
  pt_x_stated: { zh: 'BugList 表列題數', en: 'Cases per the sheet' },
  pt_x_comments: { zh: '儀表板留言', en: 'Dashboard comments' },
  pt_x_generated: { zh: '匯出時間', en: 'Exported' },
  pt_x_denominator_note: {
    zh: '通過率的分母是「已執行」= Pass + Fail + Block;N/A 與未執行另計,不列入分母。',
    en: 'Rates are over executed cases = Pass + Fail + Block. N/A and not-executed are counted separately and are not in the denominator.',
  },
  pt_list_cp_name: { zh: 'CP test case', en: 'CP test cases' },
  pt_list_aa_name: { zh: 'AA test case', en: 'AA test cases' },
  pt_list_bug_name: { zh: 'Bug list', en: 'Bug list' },
  pt_list_plain: { zh: (name, n) => `${name}(${n})`, en: (name, n) => `${name} (${n})` },
  pt_list_filtered: { zh: (name, n, tot) => `${name}(${n} / ${tot})`, en: (name, n, tot) => `${name} (${n} of ${tot})` },
  pt_list_cp: { zh: n => `CP test case(${n})`, en: n => `CP test cases (${n})` },
  pt_list_aa: { zh: n => `AA test case(${n})`, en: n => `AA test cases (${n})` },
  pt_list_bug: { zh: n => `Bug list(${n})`, en: n => `Bug list (${n})` },
  pt_list_mis_name: { zh: '狀態不一致', en: 'Status mismatch' },
  pt_list_mis: { zh: n => `狀態不一致(${n})`, en: n => `Status mismatch (${n})` },
  pt_mis_failDone: { zh: 'Case Fail/Block,Bug 已完成', en: 'Case failed, bug done' },
  pt_mis_passOpen: { zh: 'Case Pass,Bug 未完成', en: 'Case passed, bug open' },
  pt_mis_all: { zh: '全部不一致類型', en: 'All mismatch types' },
  pt_th_mis: { zh: '不一致', en: 'Mismatch' },
  pt_th_platform: { zh: '平台', en: 'Platform' },
  pt_x_bugstatus: { zh: 'Bug 狀態', en: 'Bug status' },
  pt_mis_caption: {
    zh: n => `${n} 題 test case 的結果和它掛的 Bug 狀態對不上:① Case 是 Fail/Block,但掛的 Bug 全都已是 Done 類狀態(可能該重測,或 Bug 被關錯);② Case 是 Pass,但掛的 Bug 還沒完成(可能 Bug 該關,或結果填錯)。Bug 狀態是 Jira 匯出資料的 status category;Ready for test 等「處理中」狀態不算完成。不在匯出範圍的 Bug 查不到狀態,不列入判斷;備註寫到 CCR 的(fail 原因是 CCR 設定,不是程式問題)也不列入。`,
    en: n => `${n} test cases whose result disagrees with the bugs they point at: (1) the case is Fail/Block but every linked bug is already in a Done-category status (retest due, or the bug was closed wrongly); (2) the case is Pass but a linked bug is still open (close the bug, or the result is wrong). Bug status is the Jira status category from the export; in-progress statuses such as Ready for test do not count as done. Bugs outside the export have no status and are left out, and so are cases whose remark puts the failure down to the CCR.`,
  },
  pt_all_results: { zh: '全部結果', en: 'All results' },
  pt_all_sections: { zh: '全部段落', en: 'All sections' },
  pt_all_conn: { zh: '全部連線方式', en: 'Wired and wireless' },
  pt_all_src: { zh: '全部平台', en: 'Both platforms' },
  pt_search_case: { zh: '搜尋 case ID / 標題 / bug / 備註 / 測試者', en: 'Search case ID, title, bug, remark or tester' },
  pt_th_section: { zh: '段落', en: 'Section' },
  pt_th_case: { zh: 'Case ID', en: 'Case ID' },
  pt_th_title: { zh: '標題', en: 'Title' },
  pt_th_conn: { zh: '連線', en: 'Link' },
  pt_th_result: { zh: '結果', en: 'Result' },
  pt_th_bug: { zh: 'Bug', en: 'Bug' },
  pt_th_tester: { zh: '測試者', en: 'Tester' },
  pt_th_remark: { zh: '備註', en: 'Remarks' },
  pt_th_src: { zh: '平台', en: 'Platform' },
  pt_src_from: { zh: w => `標題分類而來;這張票被記錄在:${w}`, en: w => `Classified from the title. Recorded in: ${w}` },
  pt_th_cases: { zh: '影響題數', en: 'Cases hit' },
  pt_th_jira: { zh: 'Jira 狀態', en: 'Jira status' },
  pt_th_executed: { zh: '已執行', en: 'Executed' },
  pt_open_bugs: { zh: '未解決 Bug', en: 'Open bugs' },
  pt_cmt_more: { zh: n => `(還有 ${n} 則)`, en: n => `(+${n} more)` },
  pt_trend_heading: { zh: '未解決 Bug 每週趨勢', en: 'Open bugs, week by week' },
  pt_trend_caption: {
    zh: 'CP + AA 合計,兩邊都算的票只算一次;「未解決」的定義跟上面的 Open Bugs 卡片一樣。新開看 Jira 建立日期;淨關閉 = 週初未解決 + 新開 − 週末未解決,所以重開會抵掉關閉,重開比關的多的那週會畫在 0 以下。',
    en: 'CP and AA together, a ticket on both sides counted once; "open" means the same as on the Open bugs tiles above. Opened goes by the Jira created date. Net closed = open at the start + opened − open at the end, so a reopen cancels a close, and a week that reopened more than it closed dips below zero.',
  },
  pt_trend_backfill_note: {
    zh: (d, until) => `${until} 以前的週末數字是 ${d} 用 Jira 狀態歷史回推的(用當天的票清單,之後才補連的票也會算進較早的週);之後是每天自動快照;本週是即時數字,還沒過完。`,
    en: (d, until) => `Week-end figures up to ${until} were reconstructed from Jira's status history on ${d}, over that day's ticket list (a ticket linked later still counts in earlier weeks). After that they come from the daily snapshot; this week is live and not over yet.`,
  },
  pt_trend_opened: { zh: '新開', en: 'Opened' },
  pt_trend_closed: { zh: '淨關閉', en: 'Net closed' },
  pt_trend_open: { zh: '週末未解決', en: 'Open at week end' },
  pt_trend_seg_red: { zh: 'Blocked / To Do / Reopen', en: 'Blocked / To Do / Reopen' },
  pt_trend_seg_yellow: { zh: 'In Progress / Ready for integration', en: 'In Progress / Ready for integration' },
  pt_trend_seg_other: { zh: '其他未結案狀態', en: 'Other open statuses' },
  pt_trend_th_split: { zh: '組成 紅/黃/灰', en: 'Split R/Y/G' },
  pt_trend_split_note: {
    zh: '週末那根直條把「未解決」依當下的 Jira 狀態疊起來:紅 = Blocked / To Do / Reopen(停著沒動),黃 = In Progress / Ready for integration(手上在做，或改好了還沒進 build),灰 = 其他還沒結案的狀態(Need info、Ready for review)。灰色整根的那週表示那天的快照還沒記狀態,只知道總數。',
    en: 'The week-end bar stacks those open tickets by the Jira status each was in at that moment: red = Blocked / To Do / Reopen (not moving), yellow = In Progress or Ready for integration (in hand, or fixed but not yet in a build), grey = any other status that is still open (Need info, Ready for review). An all-grey bar is a week whose snapshot predates the breakdown, so only the total is known.',
  },
  pt_trend_tip_start: { zh: '週初未解決', en: 'Open at start' },
  pt_trend_tip_now: { zh: '目前未解決', en: 'Open now' },
  pt_trend_tip_reopened: { zh: '重開多於關閉', en: 'Reopened, net' },
  pt_trend_src_live: { zh: '即時,本週至今', en: 'live, week so far' },
  pt_trend_src_backfill: { zh: 'Jira 回推', en: 'reconstructed from Jira' },
  pt_trend_src_snapshot: { zh: '每日快照', en: 'daily snapshot' },
  pt_trend_inprogress: { zh: '本週', en: 'so far' },
  pt_trend_table: { zh: '看數字', en: 'Show the numbers' },
  pt_trend_th_week: { zh: '週', en: 'Week' },
  pt_trend_th_range: { zh: '期間', en: 'Dates' },
  pt_trend_th_src: { zh: '來源', en: 'Source' },
  pt_trend_empty: { zh: '還沒有可以畫的資料。', en: 'Nothing to plot yet.' },
  pt_outof: { zh: n => `/ ${n} 張`, en: n => `of ${n}` },
  pt_all_bugs: { zh: '全部 Bug', en: 'Any bug, or none' },
  pt_show_cases: { zh: k => `看 ${k} 卡住的題目`, en: k => `Show the cases ${k} is holding up` },
  pt_show_cases_in: { zh: (k, p) => `看 ${k} 在 ${p} 卡住的題目`, en: (k, p) => `Show the ${p} cases ${k} is holding up` },
  pt_stated: { zh: n => `(表列 ${n})`, en: n => `(sheet says ${n})` },
  pt_stated_hint: {
    zh: 'Excel 的 BugList 自己填的「Affected Case Count」,跟同一份 Excel 裡實際標了這張票的題數對不起來。左邊那個數字是真的標到的、點得進去的;這個是表上寫的。',
    en: 'The BugList column "Affected Case Count" is typed in by hand and does not match the rows tagged with this key in the same workbook. The number on the left is the one you can click through to; this is what the sheet states.',
  },
  pt_bug_any: { zh: '— 有 Bug 單的 —', en: '— cases with a bug —' },
  pt_bug_none: { zh: '— 沒有 Bug 單的 —', en: '— cases with no bug —' },
  pt_bug_open: { zh: '未解決', en: 'Open' },
  pt_bug_done: { zh: '已解決', en: 'Closed' },
  pt_bug_unknown_n: { zh: n => `另有 ${n} 張不在匯出範圍,狀態不明`, en: n => `${n} more outside the export, status unknown` },
  pt_res_ne: { zh: '未執行', en: 'Not run' },
  pt_up_label: { zh: '更新測試結果 Excel:', en: 'Upload new results:' },
  pt_up_btn: { zh: n => `⬆ 上傳 ${n}`, en: n => `⬆ ${n}` },
  pt_up_hint: { zh: '先在瀏覽器裡檢查格式，確認後才存到 GitHub 並重建頁面(需要 🔑 token)', en: 'Checked in your browser first; only saved to GitHub and rebuilt after you confirm (needs the 🔑 token)' },
  pt_up_reading: { zh: n => `正在讀取 ${n}…`, en: n => `Reading ${n}…` },
  pt_up_err_title: { zh: '沒有上傳', en: 'Not uploaded' },
  pt_up_err_ext: { zh: '只接受 .xlsx 檔', en: 'Only .xlsx files are accepted' },
  pt_up_err_size: { zh: mb => `檔案太大(${mb} MB),上限 25 MB`, en: mb => `File too large (${mb} MB); the limit is 25 MB` },
  pt_up_err_browser: { zh: '這個瀏覽器無法在本機解析 xlsx,請改用新版 Chrome 或 Edge', en: 'This browser cannot read xlsx locally — use a current Chrome or Edge' },
  pt_up_err_notxlsx: { zh: '讀不到 xlsx 的內容，檔案可能損壞或不是 Excel 檔', en: 'Could not read the workbook — it may be damaged or not an Excel file' },
  pt_up_err_sheet: { zh: (want, have) => `找不到結果工作表(${want})。這個檔案的工作表是:${have}`, en: (want, have) => `No result sheet (${want}). This file's sheets: ${have}` },
  pt_up_err_header: { zh: (sheet, cols) => `「${sheet}」前 12 列找不到標題列(要同時有 ${cols} 這幾欄)`, en: (sheet, cols) => `No header row in the first 12 rows of "${sheet}" (needs ${cols})` },
  pt_up_err_other: { zh: (picked, other) => `這看起來是 ${other} 的檔案，不是 ${picked}。請改按「上傳 ${other}」`, en: (picked, other) => `This looks like the ${other} workbook, not ${picked} — use the ${other} button` },
  pt_up_err_empty: { zh: sheet => `「${sheet}」標題列下面沒有任何測試項目`, en: sheet => `"${sheet}" has no test cases under its header row` },
  pt_up_check_title: { zh: n => `${n} 新檔案檢查結果`, en: n => `${n}: new workbook check` },
  pt_up_file: { zh: '檔案', en: 'File' },
  pt_up_new: { zh: '新檔案', en: 'New file' },
  pt_up_now: { zh: '頁面目前', en: 'Page now' },
  pt_up_cases: { zh: '題', en: 'cases' },
  pt_up_rate: { zh: '通過率', en: 'pass rate' },
  pt_up_ne_short: { zh: '未執行', en: 'not run' },
  pt_up_save_as: { zh: '存成', en: 'Save as' },
  pt_up_round_same: { zh: n => `會覆蓋目前 Round ${n} 的檔案`, en: n => `Replaces the current Round ${n} file` },
  pt_up_round_higher: { zh: (n, cur) => `頁面會從 Round ${cur} 切換到 Round ${n};Round ${cur} 的檔案會留在 repo`, en: (n, cur) => `The page switches from Round ${cur} to Round ${n}; the Round ${cur} file stays in the repo` },
  pt_up_round_lower: { zh: (n, cur) => `Round ${n} 比目前的 Round ${cur} 小，上傳後頁面仍會顯示 Round ${cur}`, en: (n, cur) => `Round ${n} is below the current Round ${cur}, so the page would keep showing Round ${cur}` },
  pt_up_suspect: { zh: n => `注意：檔名或檔案內容看起來不像 ${n} 的檔案，請再確認一次`, en: n => `Careful: the file name or content does not look like the ${n} workbook` },
  pt_up_other_note: { zh: n => `${n} 的檔案不受影響`, en: n => `The ${n} workbook is untouched` },
  pt_up_confirm: { zh: '確認上傳並更新頁面', en: 'Upload and rebuild' },
  pt_up_cancel: { zh: '取消', en: 'Cancel' },
  pt_up_close: { zh: '關閉', en: 'Close' },
  pt_up_uploading: { zh: '上傳中…', en: 'Uploading…' },
  pt_up_done: { zh: path => `已存到 GitHub(${path})。頁面正在重建，進度在最上方，完成後按「重新載入」`, en: path => `Saved to GitHub (${path}). The page is rebuilding — progress is at the top; reload when it finishes` },
  pt_up_fail: { zh: m => `上傳失敗:${m}`, en: m => `Upload failed: ${m}` },
  pt_th_split: { zh: '分布', en: 'Split' },
  pt_th_pass: { zh: 'Pass', en: 'Pass' },
  pt_bug_caption: {
    zh: n => `${n} 張票:兩份 Excel 的 BugList 合併去重,加上 Jira 上標了 pretest 但兩份 Excel 都沒列到的票。平台是看標題分的(PCTS→AA,Facets→CP,兩者都沒寫的算兩邊都算),滑過去可以看到它實際被記錄在哪。Jira 狀態是從匯出資料查的 —— Excel 只記得當時打了這張票,不會告訴你現在修好了沒。`,
    en: n => `${n} tickets: both workbooks' bug lists merged, plus pretest-labelled Jira tickets neither workbook lists. The platform comes from the title (PCTS → AA, Facets → CP, neither → counted against both); hover a row to see where it was actually recorded. The Jira status is looked up in the export — a workbook only records that a ticket was raised, never whether it is fixed.`,
  },
  pt_bug_unknown: { zh: '不在匯出範圍', en: 'outside the export' },
  pt_cases_caption: { zh: (n, tot) => `顯示 ${n} / ${tot} 題`, en: (n, tot) => `${n} of ${tot} cases` },
  pt_no_cases: { zh: '還沒有測試案例資料 —— 把該輪的 Facets / PCTS 結果 Excel 放進 repo,CI 會自己產生。',
                 en: 'No test-case data yet — drop the Facets / PCTS result workbooks for the round into the repo, and CI picks them up.' },
  pretest_list_heading: { zh: 'Pretest 清單(Bug 票中 title 含「PCTS」或「Facet」)', en: 'Pretest list (Bug tickets whose title contains "PCTS" or "Facet")' },
  pretest_caption: { zh: n => `共 ${n} 張票 (Pretest 總數 ${PRETEST.length} 張)`, en: n => `${n} tickets shown (out of ${PRETEST.length} Pretest tickets total)` },
};

function t(key, ...args) {
  const entry = STRINGS[key];
  if (!entry) return key;
  const v = entry[LANG] ?? entry.zh;
  return typeof v === 'function' ? v(...args) : v;
}

// Display-only translation for a handful of enumerated Chinese values that are
// baked into the data (labelBucket / severity / priority / subFeature). The
// underlying value used for filtering/matching is never changed — only what
// the user sees is swapped per language.
function labelBucketText(v) {
  if (v === 'ASW-R3 (不含CPAA 0830)') return t('label_bucket_asw_r3');
  if (v === '三者皆無') return t('label_bucket_none');
  return v;
}
function severityText(v) {
  return v === '未標示' ? t('severity_unspecified') : v;
}
function subFeatureDisplay(name) {
  return name === '未分類' ? t('uncategorized') : stripGroupPrefix(name);
}

function applyStaticI18n() {
  document.documentElement.lang = LANG === 'zh' ? 'zh-Hant' : 'en';
  document.getElementById('langToggle').textContent = LANG === 'zh' ? '中文 / EN' : 'EN / 中文';
  document.getElementById('headerTitle').textContent = t('headerTitle');
  document.title = t('headerTitle');
  document.getElementById('headerSubtitle').textContent = t('headerSubtitle', DATA.length, BUGS.length);
  document.getElementById('headerUpdatedAt').textContent = t('headerUpdatedAt', UPDATED_AT);
  document.querySelectorAll('[data-i18n-tab]').forEach(el => { el.textContent = t('tab_' + el.dataset.i18nTab); });
  document.querySelectorAll('[data-i18n]').forEach(el => { el.textContent = t(el.dataset.i18n); });
  document.querySelectorAll('[data-i18n-placeholder]').forEach(el => { el.placeholder = t(el.dataset.i18nPlaceholder); });
}

function esc(s) {
  return (s || "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[c]));
}
function statusBadge(rec) {
  if (rec.done) return '<span class="badge done">' + esc(t('status_done')) + '</span>';
  if (rec.statusCategory === 'indeterminate') return '<span class="badge progress">' + esc(rec.status) + '</span>';
  return '<span class="badge todo">' + esc(rec.status) + '</span>';
}
function bugStatusBadge(rec) {
  // Unlike statusBadge, always show the real Jira status text (e.g. "Eng build", "Ready for test",
  // "Monitoring") even for tickets counted as done, instead of collapsing them to a generic "Done" label.
  if (rec.done) return '<span class="badge done">' + esc(rec.status) + '</span>';
  if (rec.statusCategory === 'indeterminate') return '<span class="badge progress">' + esc(rec.status) + '</span>';
  return '<span class="badge todo">' + esc(rec.status) + '</span>';
}
function ticketUrl(key) { return "https://mobiledrivetech.atlassian.net/browse/" + key; }

function jumpToSwe(swe) {
  document.getElementById('missingSweFilter').value = swe || '';
  document.getElementById('missingFeatureFilter').value = '';
  document.getElementById('missingStatusFilter').value = 'not-done';
  document.getElementById('missingSubFeatureFilter').value = '';
  document.getElementById('missingLabelFilter').value = '';
  document.getElementById('missingAssigneeFilter').value = '';
  document.getElementById('missingSearch').value = '';
  renderMissingTable();
  document.getElementById('missingTbody').closest('section.card').scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function renderCompletion() {
  const el = document.getElementById('completionTiles');
  el.innerHTML = '';
  ['SWE2', 'SWE3', 'SWE5'].forEach(swe => {
    const subset = DATA.filter(r => r.swe === swe);
    const done = subset.filter(r => r.done).length;
    const total = subset.length;
    const notDone = total - done;
    const pct = total ? Math.round(done / total * 100) : 0;
    const tile = document.createElement('div');
    tile.className = 'stat-tile stat-tile-clickable';
    tile.innerHTML = `
      <div class="label">${esc(t('swe_completion_label', swe))}</div>
      <div class="value">${notDone}</div>
      <div class="sub">${esc(t('tile_sub', done, total, pct))}</div>
      <div class="meter"><div style="width:${pct}%"></div></div>
    `;
    tile.addEventListener('click', () => jumpToSwe(swe));
    el.appendChild(tile);
  });
  const totalDone = DATA.filter(r => r.done).length;
  const totalNotDone = DATA.length - totalDone;
  const totalPct = DATA.length ? Math.round(totalDone / DATA.length * 100) : 0;
  const tile = document.createElement('div');
  tile.className = 'stat-tile stat-tile-clickable';
  tile.innerHTML = `
    <div class="label">${esc(t('swe_total_label'))}</div>
    <div class="value">${totalNotDone}</div>
    <div class="sub">${esc(t('tile_sub', totalDone, DATA.length, totalPct))}</div>
    <div class="meter"><div style="width:${totalPct}%"></div></div>
  `;
  tile.addEventListener('click', () => jumpToSwe(''));
  el.appendChild(tile);
}

// ---- Trend / health section (Overview page) --------------------------------
// All three charts are hand-rolled (SVG / flex bars) rather than pulled from a
// charting library, so dashboard.html stays a single self-contained file.

function renderLineChartSvg(xLabels, series, dataSets) {
  const W = 760, H = 220, padL = 40, padR = 16, padT = 16, padB = 28;
  const plotW = W - padL - padR, plotH = H - padT - padB;
  let maxY = 1;
  dataSets.forEach(arr => arr.forEach(v => { if (v != null && v > maxY) maxY = v; }));
  maxY = Math.ceil(maxY * 1.15) || 1;
  const n = xLabels.length;
  const xFor = i => padL + (n === 1 ? plotW / 2 : (i / (n - 1)) * plotW);
  const yFor = v => padT + plotH - (v / maxY) * plotH;

  let gridSvg = '';
  const steps = 4;
  for (let s = 0; s <= steps; s++) {
    const v = Math.round(maxY * s / steps);
    const y = yFor(v);
    gridSvg += `<line x1="${padL}" y1="${y}" x2="${W - padR}" y2="${y}" stroke="var(--grid)" stroke-width="1"/>`;
    gridSvg += `<text x="${padL - 6}" y="${y + 4}" text-anchor="end" font-size="10" fill="var(--muted)">${v}</text>`;
  }
  let xLabelSvg = '';
  const labelEvery = Math.max(1, Math.ceil(n / 6));
  xLabels.forEach((d, i) => {
    if (i % labelEvery === 0 || i === n - 1) {
      xLabelSvg += `<text x="${xFor(i)}" y="${H - 8}" text-anchor="middle" font-size="10" fill="var(--muted)">${esc(d.slice(5))}</text>`;
    }
  });

  let linesSvg = '';
  series.forEach((s, si) => {
    const pts = dataSets[si];
    const coords = pts.map((v, i) => (v == null ? null : `${xFor(i)},${yFor(v)}`)).filter(Boolean);
    if (coords.length) {
      linesSvg += `<polyline points="${coords.join(' ')}" fill="none" stroke="${s.color}" stroke-width="2"/>`;
      pts.forEach((v, i) => { if (v != null) linesSvg += `<circle cx="${xFor(i)}" cy="${yFor(v)}" r="2.5" fill="${s.color}"/>`; });
    }
  });

  const legendSvg = series.map(s => `<span style="display:inline-flex; align-items:center; gap:6px; margin-right:16px; font-size:12px; color:var(--text-secondary);"><span style="width:10px; height:10px; border-radius:2px; background:${s.color}; display:inline-block;"></span>${esc(s.label)}</span>`).join('');

  return `
    <div style="margin-bottom:8px;">${legendSvg}</div>
    <svg viewBox="0 0 ${W} ${H}" style="width:100%; height:auto; max-width:${W}px;">
      ${gridSvg}${xLabelSvg}${linesSvg}
    </svg>
  `;
}

const AGE_BUCKETS = [
  { key: '0-7', labelKey: 'aging_0_7', min: 0, max: 7, color: 'var(--good)' },
  { key: '8-14', labelKey: 'aging_8_14', min: 8, max: 14, color: 'var(--warning)' },
  { key: '15-30', labelKey: 'aging_15_30', min: 15, max: 30, color: 'var(--serious)' },
  { key: '30+', labelKey: 'aging_30_plus', min: 31, max: Infinity, color: 'var(--critical)' },
];

// Returns the age-bucket key ('0-7' / '8-14' / '15-30' / '30+') for a ticket's `created`
// date as of right now, or null if there's no usable creation date. Shared by the Stats
// tab's aging chart and the Bug tab's age filter so the two stay in sync.
function ageBucketOf(created) {
  if (!created) return null;
  const days = Math.floor((Date.now() - new Date(created).getTime()) / 86400000);
  if (isNaN(days)) return null;
  const b = AGE_BUCKETS.find(b => days >= b.min && days <= b.max);
  return b ? b.key : AGE_BUCKETS[AGE_BUCKETS.length - 1].key;
}

function isoWeekLabel(date) {
  const d = new Date(Date.UTC(date.getFullYear(), date.getMonth(), date.getDate()));
  const dayNum = (d.getUTCDay() + 6) % 7;
  d.setUTCDate(d.getUTCDate() - dayNum + 3);
  const firstThursday = new Date(Date.UTC(d.getUTCFullYear(), 0, 4));
  const weekNum = 1 + Math.round(((d - firstThursday) / 86400000 - 3 + ((firstThursday.getUTCDay() + 6) % 7)) / 7);
  return `${d.getUTCFullYear()}-W${String(weekNum).padStart(2, '0')}`;
}

// Whether a ticket's `created` date falls in the current ISO week (Mon-Sun), for the
// Bug tab's "New!" badge next to the Jira key. Reuses isoWeekLabel so "this week" lines
// up with the Stats tab's weekly bug-inflow chart.
function isNewThisWeek(created) {
  if (!created) return false;
  const d = new Date(created);
  if (isNaN(d.getTime())) return false;
  return isoWeekLabel(d) === isoWeekLabel(new Date());
}

// Switches to the Bug tab and filters by age bucket, priority and/or assignee (plus "not done"),
// by driving the Bug panel's own filter <select>s and firing 'change' — the Bug panel's
// own listeners (already attached, since renderBugPanel() runs once at load) do the rest.
// Every other Bug filter is cleared, so the list length matches the number that was
// clicked in the Stats matrix; an empty ageBucketKey / priority / assignee means "don't
// filter on that dimension" (the matrix's Total row and column, or the "all" chip).
function jumpToBugFromStats(ageBucketKey, priority, assignee) {
  const bugTabBtn = document.querySelector('nav.tabs button[data-tab="Bug"]');
  if (bugTabBtn) bugTabBtn.click();
  const set = (id, value) => { const el = document.getElementById(id); if (el) el.value = value; };
  set('bugFeatureFilter', '');
  set('bugSubFeatureFilter', '');
  set('bugTeamFilter', '');
  set('bugAssigneeFilter', assignee || '');
  set('bugSeverityFilter', '');
  set('bugSearch', '');
  set('bugPriorityFilter', priority || '');
  set('bugAgeFilter', ageBucketKey || '');
  set('bugStatusFilter', 'not-done');
  const statusSel = document.getElementById('bugStatusFilter');
  if (statusSel) statusSel.dispatchEvent(new Event('change'));
  document.getElementById('bugTbody').closest('section.card').scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// Switches to the Bug tab and filters to a single assignee (plus "not done"), by
// driving the Bug panel's own filter <select>s and firing 'change' — same pattern as
// jumpToBugFromStats(). Used by the Stats tab's "top assignees by open bug count" chart.
function jumpToBugAssigneeFromStats(assignee) {
  const bugTabBtn = document.querySelector('nav.tabs button[data-tab="Bug"]');
  if (bugTabBtn) bugTabBtn.click();
  const assigneeSel = document.getElementById('bugAssigneeFilter');
  const statusSel = document.getElementById('bugStatusFilter');
  const teamSel = document.getElementById('bugTeamFilter');
  // A leftover team filter would silently hide part of the assignee we just jumped to.
  if (teamSel) teamSel.value = '';
  if (assigneeSel) { assigneeSel.value = assignee || ''; assigneeSel.dispatchEvent(new Event('change')); }
  if (statusSel) { statusSel.value = 'not-done'; statusSel.dispatchEvent(new Event('change')); }
  document.getElementById('bugTbody').closest('section.card').scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// --- Editable "Project Overview" block at the top of the Stats tab ---------
// Content (development_status / certification_status / risk) is baked into
// dashboard.html at build time from overview_notes.json (same pattern as
// HISTORY) as a fallback, but on every load/tab-visit the page also fetches
// the file live from raw.githubusercontent.com (the repo is public, so no
// auth needed to read) — this is what makes a save visible to every viewer
// within moments, without waiting for the next Actions rebuild. Saving from
// the browser writes overview_notes.json straight to GitHub via the Contents
// API using a token the editor supplies (stored only in their own browser's
// localStorage), then best-effort kicks off a workflow_dispatch so the
// baked-in fallback in dashboard.html eventually catches up too.
const GITHUB_REPO = 'marzlo/CPAA_Dash';
const GITHUB_NOTES_PATH = 'overview_notes.json';
const GITHUB_RAW_NOTES_URL = `https://raw.githubusercontent.com/${GITHUB_REPO}/main/${GITHUB_NOTES_PATH}`;
let overviewNotesEditing = false;

// Laid out as a 2x2 grid, so the order here is reading order:
//   row 1: Development status | Risk (Internal)
//   row 2: Certification status | Risk (External)
// Each row pairs a status with the risks that threaten it.
function overviewNotesColumns() {
  return [
    { key: 'development_status', label: t('notes_dev_heading') },
    { key: 'risk_internal', label: t('notes_risk_internal_heading') },
    { key: 'certification_status', label: t('notes_cert_heading') },
    { key: 'risk', label: t('notes_risk_heading') },
  ];
}

// Parses newline-separated text into a nested bullet tree using indentation
// (Tab or 2 spaces per level), so legacy notes can express
// sub-points instead of only a single flat list.
function parseIndentedLines(raw) {
  const rows = (raw || '').split('\n')
    .map(l => l.replace(/\t/g, '  '))
    .map(l => {
      const m = l.match(/^( *)(.*)$/);
      return { level: Math.floor(m[1].length / 2), text: m[2].trim() };
    })
    .filter(r => r.text);
  const root = { text: '', children: [] };
  const stack = [{ level: -1, node: root }];
  rows.forEach(r => {
    while (stack.length > 1 && stack[stack.length - 1].level >= r.level) stack.pop();
    const parent = stack[stack.length - 1].node;
    const node = { text: r.text, children: [] };
    parent.children.push(node);
    stack.push({ level: r.level, node });
  });
  return root;
}

function renderNoteTree(node) {
  if (!node.children.length) return '';
  return `<ul>${node.children.map(c => `<li>${esc(c.text)}${renderNoteTree(c)}</li>`).join('')}</ul>`;
}

// Older notes are plain text indented with Tab, but people
// also paste formatted blocks straight out of a mail/wiki editor, which arrive as a
// single line of HTML. Escaping that shows raw <ul><li> tags on the page, so anything
// that looks like markup is rendered instead — through a strict allowlist, because the
// dashboard is public and notes are written by whoever holds the edit token.
const NOTES_ALLOWED_TAGS = { UL: 1, OL: 1, LI: 1, BR: 1, P: 1, DIV: 1, SPAN: 1, B: 1, STRONG: 1,
                             I: 1, EM: 1, U: 1, S: 1, A: 1, CODE: 1, SMALL: 1, IMG: 1 };
// These are removed outright — keeping their text would dump code onto the page.
const NOTES_DROPPED_TAGS = { SCRIPT: 1, STYLE: 1, IFRAME: 1, OBJECT: 1, EMBED: 1, NOSCRIPT: 1, TEMPLATE: 1, LINK: 1, META: 1 };
// execCommand('underline') with styleWithCSS on emits `text-decoration-line`, not the
// `text-decoration` shorthand — so the longhands have to be here too, or the underline
// is quietly dropped the moment the note is saved.
const NOTES_ALLOWED_STYLE = /^(color|background-color|font-weight|font-style|text-decoration(-line|-color|-style|-thickness)?|width|height|max-width)$/;
// Sizes only ever come from the image resizer, so they stay plain numbers — no calc(),
// no var(), nothing that could reach outside the note.
const NOTES_SIZE_VALUE = /^\s*(auto|\d{1,4}(\.\d+)?(px|%))\s*$/i;

function looksLikeNotesHtml(raw) {
  return /<(ul|ol|li|br|p|div|span|b|strong|i|em|u|a|img)\b[^>]*>/i.test(raw || '');
}

// Keeps the allowed tags, drops every other tag but keeps its text, and strips all
// attributes except a short style allowlist and http(s) hrefs — so no scripts, no
// event handlers, no javascript: links, no remote content.
function sanitizeNotesHtml(raw) {
  const doc = new DOMParser().parseFromString('<div id="notes-root">' + raw + '</div>', 'text/html');
  const root = doc.getElementById('notes-root');
  const walk = node => {
    [...node.childNodes].forEach(child => {
      if (child.nodeType === Node.TEXT_NODE) return;
      if (child.nodeType !== Node.ELEMENT_NODE) { child.remove(); return; }
      if (NOTES_DROPPED_TAGS[child.tagName]) { child.remove(); return; }
      // Some browsers still emit <font color> for execCommand('foreColor'); keep the
      // colour by rewriting it as a span before the allowlist drops the tag.
      if (child.tagName === 'FONT') {
        const span = doc.createElement('span');
        const colour = child.getAttribute('color');
        if (colour) span.setAttribute('style', 'color: ' + colour);
        while (child.firstChild) span.appendChild(child.firstChild);
        child.replaceWith(span);
        child = span;
      }
      if (!NOTES_ALLOWED_TAGS[child.tagName]) {
        child.replaceWith(doc.createTextNode(child.textContent || ''));
        return;
      }
      [...child.attributes].forEach(attr => {
        const name = attr.name.toLowerCase();
        if (name === 'style') {
          const safe = attr.value.split(';').map(d => d.trim()).filter(d => {
            const prop = (d.split(':')[0] || '').trim().toLowerCase();
            if (!NOTES_ALLOWED_STYLE.test(prop)) return false;
            if (/^(width|height|max-width)$/.test(prop) && !NOTES_SIZE_VALUE.test(d.slice(d.indexOf(':') + 1))) return false;
            return !/url\s*\(|expression/i.test(d);
          }).join('; ');
          if (safe) child.setAttribute('style', safe); else child.removeAttribute('style');
        } else if (name === 'href' && child.tagName === 'A' && /^https?:\/\//i.test(attr.value)) {
          child.setAttribute('target', '_blank');
          child.setAttribute('rel', 'noopener noreferrer');
        } else if (child.tagName === 'IMG' && name === 'src') {
          // A pasted screenshot arrives as a blob: URL that dies with the tab, so only
          // a self-contained data: image or a real https: one is worth keeping.
          if (!/^(data:image\/(png|jpeg|gif|webp);base64,|https:\/\/)/i.test(attr.value)) child.remove();
        } else if (child.tagName === 'IMG' && name === 'alt') {
          /* keep */
        } else {
          child.removeAttribute(attr.name);
        }
      });
      walk(child);
    });
  };
  walk(root);
  return root.innerHTML;
}

// Pasted screenshots arrive as blobs that vanish when the tab closes, so they are
// inlined as data: URIs instead. A raw 4K screenshot is several MB and would then be
// baked into dashboard.html for every visitor, so it is scaled down and re-encoded
// first — WebP where the browser has it, JPEG otherwise.
const NOTES_IMG_MAX_EDGE = 1400;
const NOTES_IMG_MAX_BYTES = 1500000;    // per image, after re-encoding
const NOTES_BODY_MAX_BYTES = 3000000;   // whole note — guards the page weight

function notesImageToDataUrl(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onerror = () => reject(new Error('read failed'));
    reader.onload = () => {
      const img = new Image();
      img.onerror = () => reject(new Error('decode failed'));
      img.onload = () => {
        const scale = Math.min(1, NOTES_IMG_MAX_EDGE / Math.max(img.width, img.height));
        const w = Math.max(1, Math.round(img.width * scale));
        const h = Math.max(1, Math.round(img.height * scale));
        const canvas = document.createElement('canvas');
        canvas.width = w;
        canvas.height = h;
        canvas.getContext('2d').drawImage(img, 0, 0, w, h);
        let out = '';
        try { out = canvas.toDataURL('image/webp', 0.85); } catch (e) { out = ''; }
        if (!/^data:image\/webp/.test(out)) out = canvas.toDataURL('image/jpeg', 0.85);
        // A small original (an icon, a already-compressed jpg) can beat the re-encode.
        if (scale === 1 && typeof reader.result === 'string' && reader.result.length < out.length) out = reader.result;
        resolve(out);
      };
      img.src = reader.result;
    };
    reader.readAsDataURL(file);
  });
}

// Inlined images make a note heavy, and the note is baked into dashboard.html for
// every visitor — so refuse to save one that would blow the page up, and say by how
// much rather than failing silently at the API.
function notesTooBig(totalChars) {
  if (totalChars <= NOTES_BODY_MAX_BYTES) return false;
  alert(t('notes_body_too_big', (totalChars / 1000000).toFixed(1)));
  return true;
}

// Turns bare http(s) URLs sitting in text into real links, without touching text that
// is already inside an <a> (or inside code).
function linkifyNotes(html) {
  const doc = new DOMParser().parseFromString('<div id="linkify-root">' + html + '</div>', 'text/html');
  const root = doc.getElementById('linkify-root');
  const walker = doc.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  const targets = [];
  while (walker.nextNode()) {
    const node = walker.currentNode;
    if (node.parentElement.closest('a, code')) continue;
    if (/https?:\/\/[^\s<]+/.test(node.nodeValue)) targets.push(node);
  }
  targets.forEach(node => {
    const frag = doc.createDocumentFragment();
    let last = 0;
    const re = /https?:\/\/[^\s<]+/g;
    let m;
    while ((m = re.exec(node.nodeValue))) {
      if (m.index > last) frag.appendChild(doc.createTextNode(node.nodeValue.slice(last, m.index)));
      // Trailing punctuation usually belongs to the sentence, not the URL.
      const trimmed = m[0].replace(/[),.;:]+$/, '');
      const a = doc.createElement('a');
      a.href = trimmed; a.target = '_blank'; a.rel = 'noopener noreferrer';
      a.textContent = trimmed;
      frag.appendChild(a);
      if (m[0].length > trimmed.length) frag.appendChild(doc.createTextNode(m[0].slice(trimmed.length)));
      last = m.index + m[0].length;
    }
    if (last < node.nodeValue.length) frag.appendChild(doc.createTextNode(node.nodeValue.slice(last)));
    node.replaceWith(frag);
  });
  return root.innerHTML;
}

// --- Notes colours vs. the theme -------------------------------------------------
// A note is written once but read in both themes. Text pasted out of a mail client or
// a wiki brings its own inline colour along — usually near-black, which simply
// disappears against the dark background — and even a deliberately picked colour (a
// red "Mitigation plan") can be too dark to read there. The stored HTML is never
// touched: the colours are adapted on the way to the screen, re-adapted when the theme
// is toggled, and the author's original is kept on the element so a note that goes
// through the editor comes back out unchanged.
const NOTES_COLOR_CTX = (() => {
  try { return document.createElement('canvas').getContext('2d'); } catch (e) { return null; }
})();
const NOTES_COLOR_CACHE = new Map();

// Resolves anything CSS accepts — #abc, rgb(), 'black', 'windowtext' — to [r,g,b].
// A canvas keeps its previous fillStyle when handed something invalid, so setting it
// twice from different starting points is what tells a real colour from a typo.
function notesParseColor(value) {
  const key = String(value == null ? '' : value).trim().toLowerCase();
  if (!key || key === 'inherit' || key === 'currentcolor' || key === 'transparent') return null;
  if (NOTES_COLOR_CACHE.has(key)) return NOTES_COLOR_CACHE.get(key);
  let out = null;
  if (NOTES_COLOR_CTX) {
    try {
      NOTES_COLOR_CTX.fillStyle = '#000000';
      NOTES_COLOR_CTX.fillStyle = key;
      const first = NOTES_COLOR_CTX.fillStyle;
      NOTES_COLOR_CTX.fillStyle = '#ffffff';
      NOTES_COLOR_CTX.fillStyle = key;
      if (first === NOTES_COLOR_CTX.fillStyle) {
        let m = /^#([0-9a-f]{6})$/i.exec(first);
        if (m) {
          out = [0, 2, 4].map(i => parseInt(m[1].slice(i, i + 2), 16));
        } else if ((m = /^rgba?\(([^)]+)\)$/i.exec(first))) {
          const p = m[1].split(/[\s,\/]+/).filter(Boolean).map(parseFloat);
          if (p.length >= 3 && p.slice(0, 3).every(n => !isNaN(n)) && !(p.length > 3 && p[3] === 0)) {
            out = p.slice(0, 3);
          }
        }
      }
    } catch (e) { out = null; }
  }
  NOTES_COLOR_CACHE.set(key, out);
  return out;
}

function notesLum(rgb) {
  const f = c => { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); };
  return 0.2126 * f(rgb[0]) + 0.7152 * f(rgb[1]) + 0.0722 * f(rgb[2]);
}
function notesContrast(a, b) {
  const l1 = notesLum(a), l2 = notesLum(b);
  return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
}
// Black, white and every grey between them carry no meaning of their own — whoever
// typed them meant "normal text", so they give way to the theme's own colour.
function notesIsNeutral(rgb) {
  return Math.max(rgb[0], rgb[1], rgb[2]) - Math.min(rgb[0], rgb[1], rgb[2]) <= 32;
}
function notesRgbToHsl(rgb) {
  const r = rgb[0] / 255, g = rgb[1] / 255, b = rgb[2] / 255;
  const max = Math.max(r, g, b), min = Math.min(r, g, b), l = (max + min) / 2;
  if (max === min) return [0, 0, l];
  const d = max - min;
  const s = l > 0.5 ? d / (2 - max - min) : d / (max + min);
  let h;
  if (max === r) h = ((g - b) / d + (g < b ? 6 : 0)) / 6;
  else if (max === g) h = ((b - r) / d + 2) / 6;
  else h = ((r - g) / d + 4) / 6;
  return [h, s, l];
}
function notesHslToRgb(h, s, l) {
  if (!s) { const v = l * 255; return [v, v, v]; }
  const q = l < 0.5 ? l * (1 + s) : l + s - l * s;
  const p = 2 * l - q;
  const chan = tc => {
    if (tc < 0) tc += 1;
    if (tc > 1) tc -= 1;
    if (tc < 1 / 6) return p + (q - p) * 6 * tc;
    if (tc < 1 / 2) return q;
    if (tc < 2 / 3) return p + (q - p) * (2 / 3 - tc) * 6;
    return p;
  };
  return [chan(h + 1 / 3) * 255, chan(h) * 255, chan(h - 1 / 3) * 255];
}
function notesRgbCss(rgb) {
  return 'rgb(' + rgb.map(n => Math.max(0, Math.min(255, Math.round(n)))).join(', ') + ')';
}

// Keeps the hue the author picked and moves only its lightness, until it reads against
// whatever it actually sits on.
function notesReadableColor(rgb, against) {
  const TARGET = 4.5;
  if (notesContrast(rgb, against) >= TARGET) return notesRgbCss(rgb);
  const hsl = notesRgbToHsl(rgb);
  const lighten = notesLum(against) < 0.4;
  // Fully saturated ink glares on a dark background, so lift the lightness and take a
  // little of the saturation off with it.
  const sat = lighten ? Math.min(hsl[1], 0.75) : hsl[1];
  let best = rgb, bestC = notesContrast(rgb, against);
  for (let i = 1; i <= 25; i++) {
    const nl = lighten ? Math.min(1, hsl[2] + i * 0.04) : Math.max(0, hsl[2] - i * 0.04);
    const cand = notesHslToRgb(hsl[0], sat, nl);
    const c = notesContrast(cand, against);
    if (c > bestC) { bestC = c; best = cand; }
    if (c >= TARGET) return notesRgbCss(cand);
  }
  return notesRgbCss(best);
}

// Read off the page rather than off data-theme, so it stays right whichever way the
// theme was decided — the toggle, the OS setting, or a future third option.
function notesPageBg() {
  for (const el of [document.body, document.documentElement]) {
    const c = el && notesParseColor(getComputedStyle(el).backgroundColor);
    if (c) return c;
  }
  return [255, 255, 255];
}

function adaptNotesColors(root, pageBg) {
  root.querySelectorAll('[style]').forEach(el => {
    // data-nc-fg holds what the author wrote, data-nc-fg-out what this function last
    // painted over it. On a first visit the two are set together; on a later one, a
    // value that no longer matches what we painted means somebody has edited it since
    // (the colour toolbar writes straight onto an existing span), and THAT edit is the
    // new original. Without this check, re-adapting — or saving — would quietly put
    // the old colour back and the edit would look like it never happened.
    if (el.dataset.ncFg === undefined || el.style.color !== el.dataset.ncFgOut) {
      el.dataset.ncFg = el.style.color || '';
    }
    if (el.dataset.ncBg === undefined || el.style.backgroundColor !== el.dataset.ncBgOut) {
      el.dataset.ncBg = el.style.backgroundColor || '';
    }
    const fg = notesParseColor(el.dataset.ncFg);
    const bg = notesParseColor(el.dataset.ncBg);
    let onBg = null;
    if (el.dataset.ncBg) {
      // A pasted white (or black) block behind the text is the other half of the same
      // problem; the theme's own background already does that job.
      if (!bg || notesIsNeutral(bg)) el.style.backgroundColor = '';
      else { el.style.backgroundColor = el.dataset.ncBg; onBg = bg; }
    }
    if (fg) {
      if (notesIsNeutral(fg) && !onBg) el.style.color = '';
      else el.style.color = notesReadableColor(fg, onBg || pageBg);
    } else if (onBg) {
      // A highlight the author kept, with no ink colour of its own: inherited light
      // text on a light highlight would vanish.
      el.style.color = notesLum(onBg) > 0.45 ? '#15171a' : '#f2f4f7';
    }
    // Read back rather than storing what we meant to set: the CSSOM normalises the
    // value, and the comparison above only works against the normalised form.
    el.dataset.ncFgOut = el.style.color;
    el.dataset.ncBgOut = el.style.backgroundColor;
  });
}

// Re-run after every notes render and whenever the theme changes.
function applyNotesTheme() {
  const bg = notesPageBg();
  document.querySelectorAll('.notes-html, .notes-editor').forEach(el => adaptNotesColors(el, bg));
}

// The editor shows the adapted colours too, so what goes back to GitHub is read from a
// copy with the author's originals put back: the theme someone happened to be in must
// not rewrite their note.
function notesEditorHtml(ed) {
  if (!ed) return '';
  const clone = ed.cloneNode(true);
  clone.querySelectorAll('[data-nc-fg], [data-nc-bg]').forEach(el => {
    // Only undo what the theme itself painted. A value that has moved on since is the
    // author's own edit and must be saved as it stands.
    if (el.dataset.ncFg !== undefined && el.style.color === el.dataset.ncFgOut) {
      el.style.color = el.dataset.ncFg;
    }
    if (el.dataset.ncBg !== undefined && el.style.backgroundColor === el.dataset.ncBgOut) {
      el.style.backgroundColor = el.dataset.ncBg;
    }
  });
  return sanitizeNotesHtml(clone.innerHTML).trim();
}

function renderIndentedList(raw) {
  if (looksLikeNotesHtml(raw)) {
    const html = linkifyNotes(sanitizeNotesHtml(raw));
    return html.trim() ? `<div class="notes-html">${html}</div>` : null;
  }
  const tree = parseIndentedLines(raw);
  if (!tree.children.length) return null;
  return `<div class="notes-html">${linkifyNotes(renderNoteTree(tree))}</div>`;
}

// Legacy notes are plain text with Tab indentation; the editor is HTML, so convert on
// the way in rather than making people retype anything.
function notesValueToHtml(raw) {
  if (!raw) return '';
  if (looksLikeNotesHtml(raw)) return sanitizeNotesHtml(raw);
  const tree = parseIndentedLines(raw);
  return tree.children.length ? renderNoteTree(tree) : '';
}

// --- Rich-text editing for the notes ------------------------------------------
// The notes are stored as HTML, so they are edited as HTML too: a contenteditable
// box plus a small toolbar, rather than making people type tags. execCommand is
// deprecated but is still the only cross-browser way to do this without pulling in
// an editor library (the page must stay a single self-contained file).
const NOTES_COLORS = [
  { key: 'green', value: 'rgb(12, 163, 12)', labelKey: 'notes_tb_color_green' },
  { key: 'red', value: 'rgb(208, 59, 59)', labelKey: 'notes_tb_color_red' },
  { key: 'orange', value: 'rgb(235, 104, 52)', labelKey: 'notes_tb_color_orange' },
];

function notesToolbarHtml(id = 'notesToolbar') {
  const b = (cmd, label, titleKey) =>
    `<button type="button" data-cmd="${cmd}" title="${esc(t(titleKey))}">${label}</button>`;
  const swatches = NOTES_COLORS.map(c =>
    `<button type="button" class="swatch" data-color="${c.value}" style="background:${c.value}" title="${esc(t(c.labelKey))}"></button>`).join('');
  return `<div class="notes-toolbar"${id ? ` id="${id}"` : ''}>
    ${b('bold', '<b>B</b>', 'notes_tb_bold')}
    ${b('italic', '<i>I</i>', 'notes_tb_italic')}
    ${b('underline', '<u>U</u>', 'notes_tb_underline')}
    <span class="sep"></span>
    ${swatches}
    <button type="button" data-color="none" title="${esc(t('notes_tb_color_none'))}">A̶</button>
    <span class="sep"></span>
    ${b('insertUnorderedList', '&#8226;&#8195;', 'notes_tb_bullet')}
    ${b('outdent', '&#8676;', 'notes_tb_outdent')}
    ${b('indent', '&#8677;', 'notes_tb_indent')}
    <span class="sep"></span>
    <button type="button" data-action="link" title="${esc(t('notes_tb_link'))}">&#128279;</button>
    <button type="button" data-action="unlink" title="${esc(t('notes_tb_unlink'))}">${esc(t('notes_tb_unlink'))}</button>
    ${b('removeFormat', esc(t('notes_tb_clear')), 'notes_tb_clear')}
  </div>`;
}

let notesActiveEditor = null;

// execCommand acts on the current selection, and clicking a toolbar button moves
// focus away from the editor — so the button is applied to the editor that was last
// focused, and focus is handed back afterwards.
function withNotesEditor(fn) {
  const ed = notesActiveEditor || document.querySelector('.notes-editor');
  if (!ed) return;
  ed.focus();
  try { document.execCommand('styleWithCSS', false, true); } catch (e) { /* not supported */ }
  fn(ed);
}

// "Clear colour" has to remove the colour rather than paint a fixed one, or the text
// would stop following the light/dark theme. Paint a sentinel, then strip it.
function clearNotesColor(ed) {
  const SENTINEL = 'rgb(1, 2, 3)';
  document.execCommand('foreColor', false, SENTINEL);
  ed.querySelectorAll('[style*="rgb(1, 2, 3)"]').forEach(el => {
    el.style.removeProperty('color');
    if (!el.getAttribute('style')) el.removeAttribute('style');
    if (el.tagName === 'SPAN' && !el.attributes.length) el.replaceWith(...el.childNodes);
  });
}

// --- Resizing a pasted image ---------------------------------------------------
// Clicking an image in the editor opens a small panel under it: presets, a slider, and
// a delete button. The panel lives on <body> rather than inside the editor, so it never
// ends up in the saved HTML; the size is written as an inline width percentage, which
// keeps the image responsive on a narrow screen instead of pinning it to a pixel width.
let notesImgPanel = null;
let notesImgHandle = null;
let notesImgTarget = null;

function hideNotesImageTools() {
  if (notesImgPanel) notesImgPanel.hidden = true;
  if (notesImgHandle) notesImgHandle.hidden = true;
  if (notesImgTarget) notesImgTarget.classList.remove('img-selected');
  notesImgTarget = null;
}

function notesImageWidthPct(img, ed) {
  const declared = (img.style.width || '').trim();
  if (declared.endsWith('%')) return Math.round(parseFloat(declared));
  const avail = ed.clientWidth || 1;
  return Math.max(5, Math.min(100, Math.round(img.getBoundingClientRect().width / avail * 100)));
}

// The panel sits under the image and the drag handle on its bottom-right corner; both
// are body-positioned, so they follow the image as it resizes or the page scrolls.
function positionNotesImageTools() {
  if (!notesImgTarget || !notesImgPanel || notesImgPanel.hidden) return;
  const r = notesImgTarget.getBoundingClientRect();
  notesImgPanel.style.top = (r.bottom + window.scrollY + 12) + 'px';
  notesImgPanel.style.left = (r.left + window.scrollX) + 'px';
  if (notesImgHandle) {
    notesImgHandle.style.top = (r.bottom + window.scrollY - 8) + 'px';
    notesImgHandle.style.left = (r.right + window.scrollX - 8) + 'px';
  }
}

function syncNotesImagePanel(pct) {
  if (!notesImgPanel) return;
  notesImgPanel.querySelector('#notesImgRange').value = pct;
  notesImgPanel.querySelector('#notesImgVal').textContent = pct + '%';
}

// Width is stored as a percentage of the editor, not a pixel count, so the image still
// shrinks with the column on a narrow screen instead of overflowing it.
function setNotesImageWidth(pct) {
  if (!notesImgTarget) return;
  notesImgTarget.style.width = pct + '%';
  notesImgTarget.style.height = 'auto';
  syncNotesImagePanel(pct);
  positionNotesImageTools();
}

function buildNotesImagePanel() {
  const panel = document.createElement('div');
  panel.className = 'img-tools';
  panel.id = 'notesImgTools';
  panel.hidden = true;
  panel.innerHTML =
    `<span class="lbl">${esc(t('notes_img_size'))}</span>` +
    [25, 50, 75, 100].map(n => `<button type="button" class="btn small" data-pct="${n}">${n}%</button>`).join('') +
    `<input type="range" id="notesImgRange" min="5" max="100" step="1" aria-label="${esc(t('notes_img_size'))}">` +
    `<span class="val" id="notesImgVal"></span>` +
    `<button type="button" class="btn small" data-img-del>${esc(t('notes_img_delete'))}</button>`;
  // mousedown would blur the editor and drop the caret before the click lands.
  panel.addEventListener('mousedown', e => { if (e.target.tagName !== 'INPUT') e.preventDefault(); });
  panel.addEventListener('click', e => {
    const preset = e.target.closest('[data-pct]');
    if (preset) { setNotesImageWidth(+preset.dataset.pct); return; }
    if (e.target.closest('[data-img-del]') && notesImgTarget) {
      const img = notesImgTarget;
      hideNotesImageTools();
      img.remove();
    }
  });
  panel.querySelector('#notesImgRange').addEventListener('input', e => setNotesImageWidth(+e.target.value));
  document.body.appendChild(panel);
  return panel;
}

function buildNotesImageHandle() {
  const handle = document.createElement('div');
  handle.className = 'img-handle';
  handle.id = 'notesImgHandle';
  handle.title = t('notes_img_drag');
  handle.hidden = true;
  handle.addEventListener('pointerdown', e => {
    if (!notesImgTarget) return;
    e.preventDefault();                       // don't start a text selection
    const img = notesImgTarget;
    const ed = img.closest('.notes-editor');
    const r = img.getBoundingClientRect();
    const startX = e.clientX, startY = e.clientY;
    const startW = r.width, startH = r.height;
    const aspect = startH ? startW / startH : 1;
    const avail = (ed && ed.clientWidth) || startW || 1;
    handle.setPointerCapture(e.pointerId);
    handle.classList.add('dragging');
    // Average the width the horizontal and the vertical movement each imply, so the
    // handle answers to a diagonal drag rather than only to sideways motion.
    const move = ev => {
      const fromX = startW + (ev.clientX - startX);
      const fromY = (startH + (ev.clientY - startY)) * aspect;
      const pct = Math.max(5, Math.min(100, Math.round((fromX + fromY) / 2 / avail * 100)));
      setNotesImageWidth(pct);
    };
    const up = () => {
      handle.classList.remove('dragging');
      try { handle.releasePointerCapture(e.pointerId); } catch (err) { /* already released */ }
      handle.removeEventListener('pointermove', move);
      handle.removeEventListener('pointerup', up);
      handle.removeEventListener('pointercancel', up);
    };
    handle.addEventListener('pointermove', move);
    handle.addEventListener('pointerup', up);
    handle.addEventListener('pointercancel', up);
  });
  document.body.appendChild(handle);
  return handle;
}

function selectNotesImage(img, ed) {
  if (!notesImgPanel) notesImgPanel = buildNotesImagePanel();
  if (!notesImgHandle) notesImgHandle = buildNotesImageHandle();
  if (notesImgTarget && notesImgTarget !== img) notesImgTarget.classList.remove('img-selected');
  notesImgTarget = img;
  img.classList.add('img-selected');
  syncNotesImagePanel(notesImageWidthPct(img, ed));
  notesImgPanel.hidden = false;
  notesImgHandle.hidden = false;
  positionNotesImageTools();
}

document.addEventListener('click', e => {
  if (e.target.closest('.img-tools') || e.target.closest('.img-handle') || e.target.closest('.notes-editor img')) return;
  hideNotesImageTools();
});
window.addEventListener('resize', hideNotesImageTools);
window.addEventListener('scroll', positionNotesImageTools, { passive: true });

function attachNotesEditor(ed) {
  ed.addEventListener('click', e => {
    const img = e.target.closest('img');
    if (img && ed.contains(img)) selectNotesImage(img, ed);
  });
  ed.addEventListener('focus', () => { notesActiveEditor = ed; });
  // Tab indents inside lists instead of leaving the field.
  ed.addEventListener('keydown', e => {
    if (e.key !== 'Tab') return;
    e.preventDefault();
    document.execCommand(e.shiftKey ? 'outdent' : 'indent');
  });
  // Paste through the same allowlist the renderer uses, so Word/Outlook/Confluence
  // markup arrives as plain bullets, colours and links — not a wall of mso styles.
  ed.addEventListener('paste', e => {
    // A screenshot on the clipboard comes through as a file, not as markup.
    const files = [...(e.clipboardData.files || [])].filter(f => /^image\//.test(f.type));
    if (files.length) {
      e.preventDefault();
      notesActiveEditor = ed;
      files.forEach(file => {
        notesImageToDataUrl(file).then(url => {
          if (url.length > NOTES_IMG_MAX_BYTES) { alert(t('notes_img_too_big')); return; }
          ed.focus();
          document.execCommand('insertHTML', false, `<img src="${esc(url)}" alt="">`);
        }).catch(() => alert(t('notes_img_failed')));
      });
      return;
    }
    const html = e.clipboardData.getData('text/html');
    const text = e.clipboardData.getData('text/plain');
    if (!html && !text) return;
    e.preventDefault();
    const clean = html ? sanitizeNotesHtml(html) : esc(text).replace(/\n/g, '<br>');
    document.execCommand('insertHTML', false, clean);
  });
}

function runNotesToolbarButton(btn) {
  if (btn.dataset.cmd) { withNotesEditor(() => document.execCommand(btn.dataset.cmd)); return; }
  if (btn.dataset.color) {
    withNotesEditor(ed => btn.dataset.color === 'none'
      ? clearNotesColor(ed)
      : document.execCommand('foreColor', false, btn.dataset.color));
    return;
  }
  if (btn.dataset.action === 'link') {
    const url = (prompt(t('notes_link_prompt'), 'https://') || '').trim();
    if (/^https?:\/\//i.test(url)) withNotesEditor(() => document.execCommand('createLink', false, url));
    return;
  }
  if (btn.dataset.action === 'unlink') withNotesEditor(() => document.execCommand('unlink'));
}

function wireNotesToolbar(id = 'notesToolbar') {
  const bar = document.getElementById(id);
  if (!bar) return;
  bar.addEventListener('mousedown', e => e.preventDefault()); // keep the caret in the editor
  bar.addEventListener('click', e => {
    const btn = e.target.closest('button');
    if (btn) runNotesToolbarButton(btn);
  });
}

// For a panel that holds one toolbar per note: wired once on a container that survives
// redraws, so the toolbars themselves can be rebuilt freely.
function wireNotesToolbarsIn(root) {
  if (!root || root.dataset.notesTbWired) return;
  root.dataset.notesTbWired = '1';
  // Without this the click would move focus out of the editor first and execCommand
  // would have nothing selected to act on.
  root.addEventListener('mousedown', e => { if (e.target.closest('.notes-toolbar')) e.preventDefault(); });
  root.addEventListener('click', e => {
    const bar = e.target.closest('.notes-toolbar');
    if (!bar) return;
    const btn = e.target.closest('button');
    if (btn) runNotesToolbarButton(btn);
  });
}

function renderOverviewNotesBlock() {
  hideNotesImageTools();
  const metaEl = document.getElementById('overviewNotesMeta');
  const gridEl = document.getElementById('overviewNotesGrid');
  const editBtn = document.getElementById('overviewNotesEditBtn');
  const saveBtn = document.getElementById('overviewNotesSaveBtn');
  const cols = overviewNotesColumns();

  metaEl.textContent = OVERVIEW_NOTES.updated_at
    ? t('notes_meta', OVERVIEW_NOTES.updated_at, OVERVIEW_NOTES.updated_by || t('notes_meta_unknown'))
    : t('notes_meta_never');

  if (overviewNotesEditing) {
    gridEl.innerHTML = notesToolbarHtml() + cols.map(c => `
      <div class="notes-col">
        <h3>${esc(c.label)}</h3>
        <div class="notes-editor" contenteditable="true" data-key="${c.key}">${notesValueToHtml(OVERVIEW_NOTES[c.key])}</div>
      </div>
    `).join('') + `<p class="caption" style="grid-column:1/-1; margin:8px 0 0;">${esc(t('notes_indent_hint'))}</p>`;
    notesActiveEditor = null;
    gridEl.querySelectorAll('.notes-editor[data-key]').forEach(attachNotesEditor);
    wireNotesToolbar();
    editBtn.textContent = t('cancel_button');
    saveBtn.textContent = t('save_button');
    saveBtn.hidden = false;
  } else {
    gridEl.innerHTML = cols.map(c => {
      const body = renderIndentedList(OVERVIEW_NOTES[c.key]) || `<div class="notes-empty">${esc(t('notes_empty'))}</div>`;
      return `<div class="notes-col"><h3>${esc(c.label)}</h3>${body}</div>`;
    }).join('');
    editBtn.textContent = t('edit_button');
    saveBtn.hidden = true;
  }
  applyNotesTheme();
}

// Fetches the latest overview_notes.json straight from GitHub (bypassing the
// Actions/Pages rebuild delay entirely) and re-renders if nothing is being
// edited right now. Safe to call repeatedly; silently keeps the baked-in
// fallback on any failure (offline, blocked network, local file:// testing).
// --- Per-tab free-text notes -----------------------------------------------------
// The project overview on the Stats tab is a multi-column block in overview_notes.json;
// these are single boxes, one per tab, each in its own file. Separate files matter:
// two people editing the Bug and Audio notes at the same time then commit to different
// paths instead of racing for the same one. Everything else — the toolbar, the HTML
// sanitizer, the token — is shared with the overview notes.
function makeTabNotes(cfg) {
  const rawUrl = `https://raw.githubusercontent.com/${GITHUB_REPO}/main/${cfg.path}`;
  const notes = Object.assign({ updated_at: null, updated_by: null, body: '' }, cfg.initial || {});
  let editing = false;
  const el = suffix => document.getElementById(cfg.id + suffix);

  function render() {
    const box = el('Box');
    if (!box) return;   // the tab hasn't been rendered yet
    hideNotesImageTools();
    el('Meta').textContent = notes.updated_at
      ? t('notes_meta', notes.updated_at, notes.updated_by || t('notes_meta_unknown'))
      : t('notes_meta_never');
    if (editing) {
      box.innerHTML = notesToolbarHtml() +
        `<div class="notes-editor" contenteditable="true" data-key="body">${notesValueToHtml(notes.body)}</div>` +
        `<p class="caption" style="margin:8px 0 0;">${esc(t('notes_indent_hint'))}</p>`;
      notesActiveEditor = null;
      box.querySelectorAll('.notes-editor[data-key]').forEach(attachNotesEditor);
      wireNotesToolbar();
      el('EditBtn').textContent = t('cancel_button');
      el('SaveBtn').textContent = t('save_button');
      el('SaveBtn').hidden = false;
    } else {
      box.innerHTML = renderIndentedList(notes.body) || `<div class="notes-empty">${esc(t('notes_empty'))}</div>`;
      el('EditBtn').textContent = t('edit_button');
      el('SaveBtn').hidden = true;
    }
    applyNotesTheme();
  }

  async function refresh() {
    try {
      const resp = await fetch(rawUrl + '?t=' + Date.now(), { cache: 'no-store' });
      if (!resp.ok) return;
      const fresh = await resp.json();
      if (fresh && typeof fresh === 'object') {
        Object.assign(notes, fresh);
        if (!editing) render();
      }
    } catch (e) { /* offline, blocked network, or file:// testing — keep the baked-in copy */ }
  }

  async function save() {
    const token = getGithubToken(false);
    if (!token) return;
    const ed = el('Box').querySelector('.notes-editor[data-key="body"]');
    const html = notesEditorHtml(ed);
    const who = (prompt(t('notes_name_prompt'), notes.updated_by || '') || notes.updated_by || '').trim();
    const payload = {
      updated_at: new Date().toISOString(),
      updated_by: who,
      body: html === '<br>' ? '' : html,
    };
    if (notesTooBig(payload.body.length)) return;
    const saveBtn = el('SaveBtn');
    saveBtn.disabled = true;
    saveBtn.textContent = t('saving_button');
    try {
      const apiBase = `https://api.github.com/repos/${GITHUB_REPO}/contents/${cfg.path}`;
      const getResp = await fetch(apiBase, { headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' } });
      let sha;
      if (getResp.ok) {
        sha = (await getResp.json()).sha;
      } else if (getResp.status !== 404) {
        throw new Error(ghErr('GET', getResp.status));
      }
      const b64 = btoa(unescape(encodeURIComponent(JSON.stringify(payload, null, 2))));
      const putResp = await fetch(apiBase, {
        method: 'PUT',
        headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json', 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: cfg.commitMessage, content: b64, sha, branch: 'main' }),
      });
      if (!putResp.ok) {
        const errBody = await putResp.text();
        throw new Error(ghErr('PUT', putResp.status, errBody.slice(0, 200)));
      }
      try {
        await fetch(`https://api.github.com/repos/${GITHUB_REPO}/actions/workflows/refresh-dashboard.yml/dispatches`, {
          method: 'POST',
          headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json', 'Content-Type': 'application/json' },
          body: JSON.stringify({ ref: 'main' }),
        });
      } catch (e) { /* commit already succeeded — a manual/scheduled run will pick it up */ }
      Object.assign(notes, payload);
      editing = false;
      render();
      alert(t('notes_saved_msg'));
    } catch (err) {
      alert(t('notes_save_error', String((err && err.message) || err)));
    } finally {
      saveBtn.disabled = false;
      saveBtn.textContent = t('save_button');
    }
  }

  return {
    // Card markup for the tab's innerHTML; mount() wires it once that HTML is in place.
    cardHtml() {
      return `
    <section class="card">
      <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:12px; flex-wrap:wrap;">
        <div>
          <h2 style="margin:0;">${esc(t(cfg.headingKey))}</h2>
          <p class="caption" id="${cfg.id}Meta" style="margin:4px 0 0;"></p>
        </div>
        <div style="display:flex; gap:8px; align-items:center;" id="${cfg.id}Btns">
          <button type="button" class="btn small" id="${cfg.id}TokenBtn" title="${esc(t('notes_change_token'))}">🔑</button>
          <button type="button" class="btn" id="${cfg.id}EditBtn"></button>
          <button type="button" class="btn primary" id="${cfg.id}SaveBtn" hidden></button>
        </div>
      </div>
      ${cfg.extra ? `<div class="chips notes-view" id="${cfg.id}View">
        <button type="button" class="chip" data-notes-view="notes">${esc(t(cfg.extra.notesLabelKey))}</button>
        <button type="button" class="chip" data-notes-view="extra">${esc(t(cfg.extra.labelKey))}</button>
      </div>` : ''}
      <p class="caption" id="${cfg.id}Caption">${esc(t(cfg.captionKey))}</p>
      <div id="${cfg.id}Box"></div>
      ${cfg.extra ? `<div id="${cfg.id}Extra" hidden></div>` : ''}
    </section>`;
    },
    mount() {
      editing = false;
      render();
      el('EditBtn').addEventListener('click', () => { editing = !editing; render(); });
      el('SaveBtn').addEventListener('click', save);
      el('TokenBtn').addEventListener('click', () => getGithubToken(true));
      if (cfg.extra) {
        // A second view under the same title (the Pretest card's grouped bug list).
        // The notes editor stays alive underneath, so switching away mid-edit loses
        // nothing; only the notes' own buttons are hidden while the other view shows.
        const viewKey = 'cpaaNotesView:' + cfg.id;
        let view = 'notes';
        try { if (localStorage.getItem(viewKey) === 'extra') view = 'extra'; } catch (e) { /* no storage */ }
        let extraMounted = false;
        const applyView = () => {
          const extra = view === 'extra';
          el('Box').hidden = extra;
          el('Caption').hidden = extra;
          el('Btns').style.display = extra ? 'none' : 'flex';
          el('Extra').hidden = !extra;
          el('View').querySelectorAll('[data-notes-view]').forEach(b =>
            b.classList.toggle('active', b.dataset.notesView === view));
          if (extra && !extraMounted) { extraMounted = true; cfg.extra.mount(el('Extra')); }
        };
        el('View').addEventListener('click', e => {
          const b = e.target.closest('[data-notes-view]');
          if (!b) return;
          view = b.dataset.notesView;
          try { localStorage.setItem(viewKey, view); } catch (e2) { /* no storage */ }
          applyView();
        });
        applyView();
      }
      // Pick up anything someone else saved since this page was built.
      refresh();
    },
  };
}

const AUDIO_TAB_NOTES = makeTabNotes({
  id: 'audioNotes', path: 'audio_notes.json', initial: RAW.audio_notes,
  headingKey: 'audio_notes_heading', captionKey: 'audio_notes_caption',
  commitMessage: 'Update audio notes via dashboard',
});

const PRETEST_TAB_NOTES = makeTabNotes({
  id: 'ptNotes', path: 'pretest_notes.json', initial: RAW.pretest_notes,
  headingKey: 'pt_notes_heading', captionKey: 'pt_notes_caption',
  commitMessage: 'Update pretest bug notes via dashboard',
  extra: { notesLabelKey: 'pt_view_notes', labelKey: 'pt_view_group', mount: box => ptGroupMount(box) },
});

const BUG_TAB_NOTES = makeTabNotes({
  id: 'bugNotes', path: 'bug_notes.json', initial: RAW.bug_notes,
  headingKey: 'bug_notes_heading', captionKey: 'bug_notes_caption',
  commitMessage: 'Update bug notes via dashboard',
  extra: { notesLabelKey: 'pt_view_notes', labelKey: 'pt_view_group', mount: box => ptGroupMount(box, 'bug') },
});

async function refreshOverviewNotesFromGithub() {
  try {
    const resp = await fetch(GITHUB_RAW_NOTES_URL + '?t=' + Date.now(), { cache: 'no-store' });
    if (!resp.ok) return;
    const fresh = await resp.json();
    if (fresh && typeof fresh === 'object') {
      Object.assign(OVERVIEW_NOTES, fresh);
      if (!overviewNotesEditing) renderOverviewNotesBlock();
    }
  } catch (e) { /* offline, blocked network, or file:// testing — keep the baked-in fallback */ }
}

function getGithubToken(forcePrompt) {
  let token = null;
  try { token = localStorage.getItem('cpaaDashboardGhToken'); } catch (e) { /* localStorage unavailable */ }
  if (!token || forcePrompt) {
    const entered = prompt(t('notes_token_prompt'), '');
    if (entered && entered.trim()) {
      token = entered.trim();
      try { localStorage.setItem('cpaaDashboardGhToken', token); } catch (e) { /* localStorage unavailable */ }
    } else if (!token) {
      return null;
    }
  }
  return token;
}

async function saveOverviewNotes() {
  const token = getGithubToken(false);
  if (!token) return;

  const draft = {};
  document.querySelectorAll('#overviewNotesGrid .notes-editor[data-key]').forEach(ed => {
    const html = notesEditorHtml(ed);
    draft[ed.dataset.key] = html === '<br>' ? '' : html;
  });
  const who = (prompt(t('notes_name_prompt'), OVERVIEW_NOTES.updated_by || '') || OVERVIEW_NOTES.updated_by || '').trim();

  // Built from the column list rather than a fixed set of keys, so adding a column
  // above is all it takes for its content to be saved too.
  const payload = { updated_at: new Date().toISOString(), updated_by: who };
  overviewNotesColumns().forEach(c => { payload[c.key] = draft[c.key] || ''; });
  if (notesTooBig(overviewNotesColumns().reduce((n, c) => n + payload[c.key].length, 0))) return;

  const saveBtn = document.getElementById('overviewNotesSaveBtn');
  saveBtn.disabled = true;
  saveBtn.textContent = t('saving_button');
  try {
    const apiBase = `https://api.github.com/repos/${GITHUB_REPO}/contents/${GITHUB_NOTES_PATH}`;
    const getResp = await fetch(apiBase, { headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' } });
    let sha;
    if (getResp.ok) {
      sha = (await getResp.json()).sha;
    } else if (getResp.status !== 404) {
      throw new Error(ghErr('GET', getResp.status));
    }
    const contentStr = JSON.stringify(payload, null, 2);
    const b64 = btoa(unescape(encodeURIComponent(contentStr)));
    const putResp = await fetch(apiBase, {
      method: 'PUT',
      headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json', 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: 'Update overview notes via dashboard', content: b64, sha, branch: 'main' }),
    });
    if (!putResp.ok) {
      const errBody = await putResp.text();
      throw new Error(ghErr('PUT', putResp.status, errBody.slice(0, 200)));
    }
    try {
      await fetch(`https://api.github.com/repos/${GITHUB_REPO}/actions/workflows/refresh-dashboard.yml/dispatches`, {
        method: 'POST',
        headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json', 'Content-Type': 'application/json' },
        body: JSON.stringify({ ref: 'main' }),
      });
    } catch (e) { /* commit already succeeded — a manual/scheduled run will pick it up */ }

    Object.assign(OVERVIEW_NOTES, payload);
    overviewNotesEditing = false;
    renderOverviewNotesBlock();
    alert(t('notes_saved_msg'));
  } catch (err) {
    alert(t('notes_save_error', String((err && err.message) || err)));
  } finally {
    saveBtn.disabled = false;
    saveBtn.textContent = t('save_button');
  }
}

// --- "Refresh latest data": dispatch the workflow, then follow it ---------------
// GitHub gives no push notification, so progress is polled: first the workflow's run
// list (to find the run this click created), then that run's jobs, whose steps are the
// only real progress signal available. Everything is best-effort — if polling is
// blocked (token without Actions read, rate limit), the dispatch itself still stands
// and the strip says so rather than pretending the update failed.
const REFRESH_WORKFLOW = 'refresh-dashboard.yml';
const REFRESH_POLL_MS = 5000;
const REFRESH_MAX_MS = 10 * 60 * 1000;
let refreshElapsedTimer = null;

function ghHeaders(token) {
  return { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' };
}

function formatElapsed(ms) {
  const total = Math.max(0, Math.round(ms / 1000));
  const m = Math.floor(total / 60), sec = total % 60;
  return m ? `${m}:${String(sec).padStart(2, '0')}` : `${sec}s`;
}

function showRefreshStatus(text, { percent = null, state = '', actions = [] } = {}) {
  const box = document.getElementById('refreshStatus');
  const bar = document.getElementById('refreshProgressBar');
  const track = document.getElementById('refreshProgress');
  const actionsEl = document.getElementById('refreshStatusActions');
  box.hidden = false;
  box.className = 'refresh-status' + (state ? ' ' + state : '');
  document.getElementById('refreshStatusText').textContent = text;
  // A null percent means "we know it's working but not how far along" — the bar
  // animates instead of sitting at a fake number.
  track.classList.toggle('indeterminate', percent === null);
  bar.style.width = percent === null ? '35%' : Math.round(percent) + '%';
  actionsEl.innerHTML = '';
  actions.forEach(a => {
    const el = document.createElement(a.href ? 'a' : 'button');
    if (a.href) { el.href = a.href; el.target = '_blank'; el.rel = 'noopener noreferrer'; }
    else { el.type = 'button'; el.className = 'btn small'; el.addEventListener('click', a.onClick); }
    el.textContent = a.label;
    actionsEl.appendChild(el);
  });
}

function startRefreshElapsed(startedAt) {
  stopRefreshElapsed();
  const tick = () => {
    document.getElementById('refreshStatusElapsed').textContent =
      t('refresh_elapsed', formatElapsed(Date.now() - startedAt));
  };
  tick();
  refreshElapsedTimer = setInterval(tick, 1000);
}

function stopRefreshElapsed() {
  if (refreshElapsedTimer) { clearInterval(refreshElapsedTimer); refreshElapsedTimer = null; }
}

// Finds the run this click produced: the newest workflow_dispatch run created at or
// after the moment we dispatched (minus a few seconds of clock skew).
async function findRefreshRun(token, dispatchedAt) {
  const url = `https://api.github.com/repos/${GITHUB_REPO}/actions/workflows/${REFRESH_WORKFLOW}/runs?event=workflow_dispatch&per_page=5`;
  const resp = await fetch(url, { headers: ghHeaders(token), cache: 'no-store' });
  if (!resp.ok) throw new Error('runs ' + resp.status);
  const data = await resp.json();
  return (data.workflow_runs || []).find(r => new Date(r.created_at).getTime() >= dispatchedAt - 15000) || null;
}

// Step counts across the run's jobs. The deploy job only appears once build finishes,
// so the totals grow mid-run; the bar is capped at 95% until the run really completes
// to avoid showing 100% while work is still queued.
async function readRunProgress(token, runId) {
  const resp = await fetch(`https://api.github.com/repos/${GITHUB_REPO}/actions/runs/${runId}/jobs`, { headers: ghHeaders(token), cache: 'no-store' });
  if (!resp.ok) throw new Error('jobs ' + resp.status);
  const data = await resp.json();
  const jobs = data.jobs || [];
  let done = 0, total = 0, current = null;
  jobs.forEach(job => {
    const steps = job.steps || [];
    total += steps.length;
    steps.forEach(st => {
      if (st.status === 'completed') done++;
      else if (st.status === 'in_progress' && !current) current = { job: job.name, step: st.name };
    });
    if (!current && job.status === 'in_progress') current = { job: job.name, step: '' };
  });
  return { done, total, current };
}

async function trackRefreshRun(token, dispatchedAt) {
  const deadline = dispatchedAt + REFRESH_MAX_MS;
  let run = null;
  while (Date.now() < deadline) {
    await new Promise(r => setTimeout(r, REFRESH_POLL_MS));
    if (!run) {
      run = await findRefreshRun(token, dispatchedAt);
      if (!run) { showRefreshStatus(t('refresh_step_waiting'), { percent: null }); continue; }
    } else {
      const resp = await fetch(`https://api.github.com/repos/${GITHUB_REPO}/actions/runs/${run.id}`, { headers: ghHeaders(token), cache: 'no-store' });
      if (!resp.ok) throw new Error('run ' + resp.status);
      run = await resp.json();
    }
    const viewAction = { label: t('refresh_view_run'), href: run.html_url };

    if (run.status === 'completed') {
      stopRefreshElapsed();
      if (run.conclusion === 'success') {
        showRefreshStatus(t('refresh_step_done'), { percent: 100, state: 'done', actions: [
          { label: t('refresh_reload_button'), onClick: () => location.reload() }, viewAction,
        ] });
      } else {
        showRefreshStatus(t('refresh_step_failed', run.conclusion || '?'), { percent: 100, state: 'failed', actions: [viewAction] });
      }
      return;
    }

    if (run.status === 'queued' || run.status === 'pending' || run.status === 'waiting') {
      showRefreshStatus(t('refresh_step_queued'), { percent: null, actions: [viewAction] });
      continue;
    }

    const progress = await readRunProgress(token, run.id);
    const pct = progress.total ? Math.min(95, progress.done / progress.total * 100) : null;
    const label = progress.current ? (progress.current.step || progress.current.job) : '';
    showRefreshStatus(t('refresh_step_running', label, progress.done, progress.total), { percent: pct, actions: [viewAction] });
  }
  stopRefreshElapsed();
  showRefreshStatus(t('refresh_step_timeout'), { percent: null, state: 'failed', actions: [
    { label: t('refresh_view_run'), href: `https://github.com/${GITHUB_REPO}/actions/workflows/${REFRESH_WORKFLOW}` },
  ] });
}

async function refreshLatestData() {
  const token = getGithubToken(false);
  if (!token) return;
  if (!confirm(t('refresh_data_confirm'))) return;
  await runRefreshWorkflow(token);
}

// Dispatch the refresh workflow and follow it in the strip at the top of the page.
// Shared by the header button and the Pretest workbook upload.
async function runRefreshWorkflow(token) {
  const btn = document.getElementById('refreshDataBtn');
  if (btn) { btn.disabled = true; btn.textContent = t('refreshing_data_button'); }
  const startedAt = Date.now();
  startRefreshElapsed(startedAt);
  showRefreshStatus(t('refresh_step_dispatching'), { percent: null });
  try {
    const resp = await fetch(`https://api.github.com/repos/${GITHUB_REPO}/actions/workflows/${REFRESH_WORKFLOW}/dispatches`, {
      method: 'POST',
      headers: { ...ghHeaders(token), 'Content-Type': 'application/json' },
      body: JSON.stringify({ ref: 'main' }),
    });
    if (!resp.ok) {
      const errBody = await resp.text();
      throw new Error(resp.status + ': ' + errBody.slice(0, 200));
    }
    showRefreshStatus(t('refresh_step_waiting'), { percent: null });
    try {
      await trackRefreshRun(token, startedAt);
    } catch (pollErr) {
      // The update itself is running; only the progress read failed.
      stopRefreshElapsed();
      showRefreshStatus(t('refresh_step_poll_error', String((pollErr && pollErr.message) || pollErr)), {
        percent: null, actions: [{ label: t('refresh_view_run'), href: `https://github.com/${GITHUB_REPO}/actions/workflows/${REFRESH_WORKFLOW}` }],
      });
    }
  } catch (err) {
    stopRefreshElapsed();
    showRefreshStatus(t('refresh_data_error', String((err && err.message) || err)), { percent: 100, state: 'failed' });
  } finally {
    if (btn) { btn.disabled = false; btn.textContent = t('refresh_data_button'); }
  }
}

// --- Audio 系統學習手冊 -------------------------------------------------------
// Ported from a standalone page: its sidebar and sticky header are dropped, every
// class and id is prefixed (ag-) and its whole stylesheet is scoped under .aguide,
// so it can sit inside a dashboard card without either side leaking into the other.
// Its own palette keys off the same data-theme attribute the dashboard sets, so it
// follows the light/dark switch too.
const AUDIO_GUIDE_HTML = `
<div class="aguide-nav"><a href="#ag-why">為什麼</a>
    <a href="#ag-architecture">架構</a>
    <a href="#ag-components">元件</a>
    <a href="#ag-scenarios">情境</a>
    <a href="#ag-ducking-focus">Ducking/Focus</a>
    <a href="#ag-issues">爭議清單</a>
    <a href="#ag-status">進度</a>
    <a href="#ag-glossary">詞彙</a></div>
<section class="ag-hero" id="ag-top">
      <div class="ag-eyebrow">R1L-R · Audio Management · SYSAD + CPAA Analysis</div>
      <h1>把 Audio 系統的「骨架」跟「現在卡在哪」放在一起看</h1>
      <p class="ag-sub">
        這份手冊把兩份文件揉在一起：一份是 SYS3_CFTS019 的系統架構設計（SYSAD），告訴你聲音訊號在硬體與軟體之間怎麼流動；
        另一份是 CPAA analysis from Audio Team，記錄著 China/CP 團隊實際問了什麼、MD 跟 TS 怎麼回應、現在卡在誰身上。
        先懂架構，再看問題，你就會發現大部分問題其實都指向架構圖上的同一兩個節點。
      </p>
      <div class="ag-tags">
        <span class="ag-tag">Qualcomm SA6155</span>
        <span class="ag-tag">Android Automotive OS 14</span>
        <span class="ag-tag">CarPlay / Android Auto</span>
        <span class="ag-tag">VCPU Gateway</span>
        <span class="ag-tag">30 個現行問題</span>
      </div>
    </section>

    <section id="ag-why">
      <div class="ag-eyebrow">01 — 讀法</div>
      <h2>為什麼從架構＋問題切入</h2>
      <p class="ag-lede">兩份文件各自的角色不一樣，合起來看才有意義。</p>
      <div class="ag-grid2">
        <div class="ag-card">
          <h4 style="color:var(--accent); font-size:14.5px; margin-bottom:8px;">架構文件回答「應該怎麼運作」</h4>
          <p style="color:var(--muted); font-size:13.8px;">SYSAD 定義了 R1L-R 在 SA6155 + AAOS14 上，聲音從 App 一路走到喇叭要經過哪些軟硬體節點、每個節點的職責與介面是什麼、誰跟誰有相依關係。這是「設計上」的樣子。</p>
        </div>
        <div class="ag-card">
          <h4 style="color:var(--amber); font-size:14.5px; margin-bottom:8px;">問題清單回答「實際上卡在哪」</h4>
          <p style="color:var(--muted); font-size:13.8px;">CPAA analysis 記錄的是 China/CP 團隊在把 CarPlay/Android Auto 接上這套架構時，實際遇到的落差、疑問與待確認事項——大部分都能對應回架構圖上的某個節點或某條介面。</p>
        </div>
      </div>
    </section>

    <section id="ag-architecture">
      <div class="ag-eyebrow">02 — 骨架</div>
      <h2>系統架構總覽</h2>
      <p class="ag-lede">
        R1L-R 的音訊架構跑在 Qualcomm SA6155、Android Automotive OS 14 上。主要訊號鏈是一條由上而下的軟體→硬體管線；
        VCPU 則是獨立於這條鏈之外、負責跟車輛網路溝通的「旁路」，在系統還沒開機完成時也能單獨讓喇叭發出聲音。
      </p>

      <div class="ag-arch-wrap">
        <div class="ag-arch-chain">
          <div class="ag-arch-box ag-sw"><div class="ag-t">Applications</div><div class="ag-d">媒體播放、導航、CarPlay／Android Auto、系統提示 — 只透過標準 API 發出請求，不直接碰硬體</div></div>
          <div class="ag-arrow-down">↓ AudioManager / CarAudioManager</div>
          <div class="ag-arch-box ag-sw"><div class="ag-t">Framework（Java）</div><div class="ag-d">AudioManager、CarAudioService — 決定 focus 歸屬、音量群組、車輛情境優先權</div></div>
          <div class="ag-arrow-down">↓ Binder IPC</div>
          <div class="ag-arch-box ag-sw"><div class="ag-t">Framework（Native）</div><div class="ag-d">AudioFlinger、AudioPolicyService、VolumeShaper — 混音、路由、ramp up/down、ducking、mute</div></div>
          <div class="ag-arrow-down">↓ HIDL</div>
          <div class="ag-arch-box ag-sw"><div class="ag-t">Extended Audio HAL</div><div class="ag-d">Android 框架與 DSP／Tuner／Amplifier 之間的硬體抽象層，也是 VHAL 資訊的出入口</div></div>
          <div class="ag-arrow-down">↓ Qualcomm audio driver</div>
          <div class="ag-arch-box ag-sw"><div class="ag-t">ADSP（DSP 子系統）</div><div class="ag-d">即時訊號處理：EQ、DRC、SCV、ECNR、多聲道混音，輸出穩定 PCM</div></div>
          <div class="ag-arrow-down">↓ TDM</div>
          <div class="ag-arch-box ag-hw"><div class="ag-t">Tuner</div><div class="ag-d">數位轉類比(DAC)、音訊路由、也是 Chime 提示音產生的中樞，可獨立於 Android 框架運作</div></div>
          <div class="ag-arrow-down">↓ 類比訊號</div>
          <div class="ag-arch-box ag-hw"><div class="ag-t">Internal Amplifier</div><div class="ag-d">內建放大器，I²C 控制，含過溫／短路保護</div></div>
          <div class="ag-arrow-down">↓</div>
          <div class="ag-amp-row">
            <div class="ag-arch-box ag-hw"><div class="ag-t">External Booster AMP</div><div class="ag-d">I²C 控制，多聲道升壓</div></div>
            <div class="ag-arch-box ag-hw"><div class="ag-t">External CAN AMP</div><div class="ag-d">CAN 控制，也負責 Chime 音效產生</div></div>
          </div>
          <div class="ag-arrow-down">↓</div>
          <div class="ag-arch-box ag-hw"><div class="ag-t">車輛喇叭 Speakers</div><div class="ag-d"></div></div>
        </div>

        <div class="ag-vcpu-box">
          <div class="ag-t">VCPU（車輛閘道）</div>
          <p style="font-size:12.5px; color:var(--muted); margin-bottom:10px;">不做訊號處理／混音／路由，只做協調與控制：</p>
          <ul>
            <li>開機早期直接觸發 Tuner／外接 CAN 放大器發出安全提示音（Android 框架還沒起來也能響）</li>
            <li>透過 I²C 控制內建/Booster 放大器（音量、mute、故障監控）</li>
            <li>透過 CAN 控制外接 CAN 放大器</li>
            <li>透過 SPI 把電源狀態、診斷資訊回傳給 SoC，並經 VHAL 曝露給 Android 系統</li>
            <li>電源狀態（OFF/ACC/RUN/SUSPEND）的協調中心</li>
          </ul>
        </div>
      </div>
    </section>

    <section id="ag-components">
      <div class="ag-eyebrow">03 — 逐一拆解</div>
      <h2>元件深入拆解</h2>
      <p class="ag-lede">每個節點在架構文件裡都有自己的需求、驗證方式與風險說明，點開看細節。重用度普遍是「部分重用」（50%），因為喇叭配置、增益、聲學調校每台車都不同。</p>

      <details class="ag-comp">
        <summary><span>Framework（Java）</span><span class="ag-id">SYSAD-FWK-JAVA</span></summary>
        <div class="ag-body">
          <div class="ag-row"><b>做什麼：</b>提供 AudioManager / CarAudioManager 等標準 API，管理 audio focus 仲裁、音量群組、車輛情境優先權，並透過 VHAL 取得車輛狀態（點火、放大器是否存在等）。</div>
          <div class="ag-row"><b>往下依賴：</b>Framework-Native（Binder IPC / JNI）。</div>
          <div class="ag-row"><b>常見風險：</b>Binder IPC 阻塞會延遲控制指令；focus 仲裁邏輯錯誤會造成非預期的音訊中斷或重疊。</div>
        </div>
      </details>

      <details class="ag-comp">
        <summary><span>Framework（Native）</span><span class="ag-id">SYSAD-FWK-NATIVE</span></summary>
        <div class="ag-body">
          <div class="ag-row"><b>做什麼：</b>AudioFlinger 做混音與播放；AudioPolicyService 做裝置路由與仲裁；VolumeShaper 實作 ramp up/down、ducking、mute 的平滑過渡。</div>
          <div class="ag-row"><b>為什麼重要：</b>CPAA 問題清單裡九成的 Ducking 爭議，最終都會落回這一層的設定（duckAudio、排除清單、focus 判斷）。</div>
          <div class="ag-row"><b>常見風險：</b>VolumeShaper 參數配置錯誤會造成不正確的 ramp 時序或可聽見的雜音；高 CPU 負載會影響即時混音表現。</div>
        </div>
      </details>

      <details class="ag-comp">
        <summary><span>Extended Audio HAL</span><span class="ag-id">SYSAD-EXT-AUDIOHAL</span></summary>
        <div class="ag-body">
          <div class="ag-row"><b>做什麼：</b>Android 音訊框架與 Qualcomm audio driver 之間的抽象層，負責音訊裝置列舉、路由設定、DSP 參數配置，並透過 VHAL 與 VCPU 交換車輛相關資訊。</div>
          <div class="ag-row"><b>不做什麼：</b>不直接跟放大器硬體對話——放大器控制一律經由 VCPU 閘道。</div>
          <div class="ag-row"><b>常見風險：</b>與 ADSP 溝通失敗會中斷音訊串流；電源狀態切換處理不當會造成爆音或延遲出聲。</div>
        </div>
      </details>

      <details class="ag-comp">
        <summary><span>ADSP（DSP 子系統）</span><span class="ag-id">SYSAD-ADSP</span></summary>
        <div class="ag-body">
          <div class="ag-row"><b>做什麼：</b>即時執行 EQ、Balance/Fade、SCV、ECNR/NS 等聲音後製，透過 TDM 把處理好的 PCM 傳給 Tuner。整合在 SA6155 SoC 內。</div>
          <div class="ag-row"><b>對應到問題：</b>ECNR 主題的 5 個問題幾乎都圍繞這裡——ECNR 同一時間只能配置一種情境，是 Mic 並行擷取限制的根本原因（見第 18 項）。</div>
          <div class="ag-row"><b>常見風險：</b>與 Tuner 的 TDM 時脈不同步會造成音訊瑕疵；處理負載過高會增加延遲或緩衝區欠載。</div>
        </div>
      </details>

      <details class="ag-comp">
        <summary><span>Tuner</span><span class="ag-id">SYSAD-TUNER</span></summary>
        <div class="ag-body">
          <div class="ag-row"><b>做什麼：</b>接收 DSP 的多聲道 PCM，做數位轉類比，並負責 chime 提示音的內部音調產生——這讓開機早期（Android 框架還沒就緒）也能靠 VCPU 直接觸發響鈴。也可支援收音機 RF 接收。</div>
          <div class="ag-row"><b>控制介面：</b>SPI/I²C，來自 SoC 與 VCPU。</div>
          <div class="ag-row"><b>常見風險：</b>電源時序不對會造成靜音、爆音或延遲出聲；VCPU 控制通訊失敗會讓早期安全提示音發不出來。</div>
        </div>
      </details>

      <details class="ag-comp">
        <summary><span>Internal Amplifier</span><span class="ag-id">SYSAD-INTERNAL-AMP</span></summary>
        <div class="ag-body">
          <div class="ag-row"><b>做什麼：</b>接收 Tuner 的類比輸出並放大以驅動喇叭；I²C 支援音量、mute、聲道啟用、故障監控設定。</div>
          <div class="ag-row"><b>常見風險：</b>I²C 輪詢造成故障偵測延遲；PCB layout 不佳會有 EMI 干擾；I²C 通訊失敗會遺失放大器設定或診斷可見性。</div>
        </div>
      </details>

      <details class="ag-comp">
        <summary><span>External CAN Amplifier</span><span class="ag-id">SYSAD-EXT-CAN-AMP</span></summary>
        <div class="ag-body">
          <div class="ag-row"><b>做什麼：</b>多聲道放大，並負責 chime 音效產生、EQ、Fade/Balance、mute 等後製，經由 CAN 與 VCPU 溝通配置與診斷。</div>
          <div class="ag-row"><b>對應到問題：</b>Aux 120/121 的歸屬（第 8 項）跟這裡的 AudioSourceClassifier 設定有關。</div>
        </div>
      </details>

      <details class="ag-comp">
        <summary><span>External Booster Amplifier</span><span class="ag-id">SYSAD-EXT-BSTR-AMP</span></summary>
        <div class="ag-body">
          <div class="ag-row"><b>做什麼：</b>與 CAN 版本類似，但走 I²C 控制介面，不含 chime 產生功能。</div>
        </div>
      </details>

      <details class="ag-comp">
        <summary><span>VCPU（車輛閘道）</span><span class="ag-id">SYSAD-VCPU</span></summary>
        <div class="ag-body">
          <div class="ag-row"><b>做什麼：</b>車輛網路與資訊娛樂系統之間的閘道，負責電源狀態訊號、放大器配置轉發（I²C/CAN）、診斷通訊，並在開機早期獨立觸發安全提示音。</div>
          <div class="ag-row"><b>刻意不做：</b>不做任何訊號處理、混音或路由，這些完全交給 SoC 音訊框架與 DSP。</div>
          <div class="ag-row"><b>對應到問題：</b>第 5、8、18 項的「等待 Harman 依賴」幾乎都指向 VCPU 這一側的設定還沒到位。重用率標示為 0%（R1L 沒有 VHAL 整合，這是全新設計）。</div>
        </div>
      </details>
    </section>

    <section id="ag-scenarios">
      <div class="ag-eyebrow">04 — 動態行為</div>
      <h2>六種訊號情境</h2>
      <p class="ag-lede">架構文件用六張循序圖描述音訊系統在不同情境下的行為，這裡用文字流程重現重點，方便跟上面的架構圖對照。</p>

      <div class="ag-scenario">
        <div class="ag-name">① 一般播放路徑（Normal Audio Playback）</div>
        <div class="ag-flow">
          <span class="ag-step">App</span><span class="ag-sep">→</span><span class="ag-step">Framework-Java</span><span class="ag-sep">→</span>
          <span class="ag-step">Framework-Native</span><span class="ag-sep">→</span><span class="ag-step">Audio HAL</span><span class="ag-sep">→</span>
          <span class="ag-step">ADSP</span><span class="ag-sep">→</span><span class="ag-step">Tuner</span><span class="ag-sep">→</span>
          <span class="ag-step">Internal AMP</span><span class="ag-sep">→</span><span class="ag-step">(Booster/CAN AMP)</span><span class="ag-sep">→</span>
          <span class="ag-step">喇叭</span>
        </div>
        <p>最基本的訊號鏈，走完整條軟體→硬體管線。</p>
      </div>

      <div class="ag-scenario">
        <div class="ag-name">② 開機早期提示音（Boot-Time / Early Chime via VCPU）</div>
        <div class="ag-flow">
          <span class="ag-step">VCPU（chime trigger）</span><span class="ag-sep">→</span><span class="ag-step">Tuner（音調產生）</span><span class="ag-sep">→</span>
          <span class="ag-step">Internal AMP</span><span class="ag-sep">→</span><span class="ag-step">喇叭</span>
        </div>
        <p>完全繞過 SoC 與 Android 框架——這就是安全提示音能在系統開機完成「之前」就發出聲音的原因。</p>
      </div>

      <div class="ag-scenario">
        <div class="ag-name">③ 優先提示音／降音蓋過媒體（Priority Chime / Ducking Over Media）</div>
        <p>媒體播放中出現更高優先權的提示音時，AudioFlinger／VolumeShaper 會對 Media 執行降音（duck），提示音播完後再回復——這正是問題清單裡 Ducking 主題（第 7–15 項）在爭論「哪些情境算、哪些不算」的行為。</p>
      </div>

      <div class="ag-scenario">
        <div class="ag-name">④ SOS／緊急通話音訊路徑</div>
        <p>緊急通話音訊會取得最高優先權的 focus，透過既有訊號鏈路由，同時其餘來源依仲裁矩陣被降音或靜音。</p>
      </div>

      <div class="ag-scenario">
        <div class="ag-name">⑤ 放大器故障 → 限流／靜音 → 復原（AMP Fault → Limp/Mute → Recovery）</div>
        <p>放大器偵測到過溫、短路等故障時回報診斷狀態，系統進入保護模式（mute 或限功率），故障排除後依流程復原——這條路徑仰賴 VCPU 的 I²C/CAN 診斷通訊要可靠。</p>
      </div>

      <div class="ag-scenario">
        <div class="ag-name">⑥ 待機 → 喚醒（Suspend → Resume）</div>
        <p>電源狀態轉換（OFF/ACC/RUN/SUSPEND）由 VCPU 協調，各節點需要在正確時序內完成喚醒，避免爆音、靜音或音訊延遲出現。</p>
      </div>
    </section>

    <section id="ag-ducking-focus">
      <div class="ag-eyebrow">05 — 最多爭議的地方</div>
      <h2>Ducking／Focus 核心概念先搞懂</h2>
      <p class="ag-lede">CPAA 問題清單裡 Ducking 佔了 9 項、是最大宗，原因是這裡牽涉好幾個容易搞混的概念。搞懂這四組概念，第 7–15 項幾乎都能一次看懂。</p>
      <div class="ag-concept">
        <div class="ag-card">
          <h4>MBA 不需要自己的 Focus</h4>
          <p>Main Buffered Audio（CARPLAY_MAIN_BUFFERED_AUDIO）不會單獨申請 audio source focus，而是跟著 Main Audio 走；獨立播放時借用 CarPlay Media 的 SourceId。原因很直接：兩者在設定檔裡本來就指向同一條 bus0_media_out、同一個 volume group 0，分開處理不會改變任何行為。</p>
        </div>
        <div class="ag-card">
          <h4>duckAudio 是「依 zone/reason」，不是「依頻道」</h4>
          <p>setDuck(zoneId, reason, duration, volLevel) 判斷的是情境，不是綁定某個頻道。但設定檔裡有一份「降音例外清單」，只要不在清單上就會被降音。以前清單漏列了 Media 以外的來源，追查後確認 CarPlay 電話/鈴聲/經典 Siri 本來就有各自的 bus、也不在例外清單裡，早就可以被降音，唯獨 CarPlay Navi 是刻意排除的例外。</p>
        </div>
        <div class="ag-card">
          <h4>Alternate 一律 Mix，降不降音看手機端指令</h4>
          <p>Alternate 音訊永遠跟主音訊混音（mix），絕不會 pause 掉主音訊；是否降音完全由手機端主動送出的 duckAudio 請求決定。這代表 MIX_NODUCK（Harman 設定）是對的行為，不需要改成 MIX_DUCK（那樣會變成自動降音，不是想要的效果）。</p>
        </div>
        <div class="ag-card">
          <h4>新 API：requestDuck / requestUnduck</h4>
          <p>雙方已同意把 audioSourceId 從介面拿掉，改成 requestDuck(durationMs, volumeLevelDb) 與 requestUnduck() 兩個參數，貼齊 CarPlay 規格。這是全新介面，不影響現有功能。復原走事件驅動：Projection 斷線／崩潰會觸發 binderDied 自動 unduck，不需要額外的逾時或 isDucking 查詢介面。</p>
        </div>
      </div>
    </section>

    <section id="ag-issues">
      <div class="ag-eyebrow">06 — 現況</div>
      <h2>CPAA 稽核問題地圖</h2>
      <p class="ag-lede">
        以下依主題整理 China/CP 團隊目前提出、MD／TS 正在處理中的 30 個問題（其中 24 項是內部整理的結構化拆解，另外 6 項 Android Auto 問題是額外追加的）。
        每張卡片點開可以看到：對方在問什麼、目前的結論或卡點在哪裡。
      </p>

      <div class="ag-stat-bar">
        <div class="ag-stat"><div class="ag-n" style="color:var(--good);">18</div><div class="ag-l">TS 已接受 / 結案</div></div>
        <div class="ag-stat"><div class="ag-n" style="color:var(--amber);">7</div><div class="ag-l">等待 MD 回饋</div></div>
        <div class="ag-stat"><div class="ag-n" style="color:var(--blue);">2</div><div class="ag-l">程式碼已完成，等 Build/PR</div></div>
        <div class="ag-stat"><div class="ag-n" style="color:var(--red);">3</div><div class="ag-l">卡在 Harman 依賴</div></div>
        <div class="ag-stat"><div class="ag-n">30</div><div class="ag-l">總計項目</div></div>
      </div>

      <!-- Audio Link -->
      <div class="ag-topic-block">
        <div class="ag-topic-head"><h3>Audio Link</h3><span class="ag-count">2 項</span></div>
        <p class="ag-topic-note">音訊路由表本身的參數確認，以及 Android Auto 那 6 個子項的統整入口。</p>

        <details class="ag-issue">
          <summary><span class="ag-num">01</span><span class="ag-ask">Audio Link 訊號表與參數是否理解正確？</span><span class="ag-pill ag-amber">等待 MD 回饋</span></summary>
          <div class="ag-body">
            CP 想確認整張 Audio Link 路由表跟所用參數是否都被正確理解。目前實際卡點是：在 R6 build 上，CarPlay 電話／鈴聲／經典 Siri／替代音訊完全沒有聲音（回傳 -895），但同樣的參數在 R5 build 上是正常的；其他 CarPlay 音訊路徑（媒體、eSiri、Siri、alternate、alert）都正常。FW 團隊正在追查 R6 的迴歸原因。
            <div class="ag-jira">Jira: NR1LT-3385</div>
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">02</span><span class="ag-ask">AndroidAuto 表格裡 6 個「需澄清」項目要不要修改？</span><span class="ag-pill ag-good">TS 已接受</span></summary>
          <div class="ag-body">
            這 6 個子項其實就是下方 Android Auto 主題的第 25–30 項，這裡只是統整入口。AA VR（語音辨識）已在 0921 完成驗證。
            <div class="ag-jira">Jira: NR1LT-3329 / NR1LT-3330</div>
          </div>
        </details>
      </div>

      <!-- Audio Focus -->
      <div class="ag-topic-block">
        <div class="ag-topic-head"><h3>Audio Focus</h3><span class="ag-count">2 項</span></div>
        <p class="ag-topic-note">誰需要獨立申請 focus、以及新舊仲裁矩陣能不能整份提供。</p>

        <details class="ag-issue">
          <summary><span class="ag-num">03</span><span class="ag-ask">MBA 是否真的需要獨立的 audio source focus？</span><span class="ag-pill ag-good">TS 已接受</span></summary>
          <div class="ag-body">
            結論：不需要。MBA 跟著 Main Audio 走，獨立播放時借用 CarPlay Media 的 SourceId 即可——因為兩者最終都指向同一條 bus0_media_out、同一個 volume group 0，分開處理不會改變行為。App 端也提出一個延伸疑問：如果 focus 這樣動態選擇，但 CARPLAY_BUFFERED_AUDIO 又設計成永遠走 media 路徑，兩種設計會不會互相衝突？這點還需要 FW 進一步確認。
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">04</span><span class="ag-ask">能否提供新舊音訊仲裁矩陣，供比對認證影響？</span><span class="ag-pill ag-good">TS 已接受</span></summary>
          <div class="ag-body">
            MD 立場：完整的 36×36 仲裁矩陣（AudioStateMachine）屬於 MD 服務範疇，沒辦法整份釋出；但可以匯出成可讀的表格供比對，個別疑問也可以逐案回覆。目前雙方已就這個做法達成共識。
          </div>
        </details>
      </div>

      <!-- Resource Management -->
      <div class="ag-topic-block">
        <div class="ag-topic-head"><h3>Resource Management</h3><span class="ag-count">2 項</span></div>
        <p class="ag-topic-note">Aux Out 與 Main Buffered Audio 的 focus 歸屬處理。</p>

        <details class="ag-issue">
          <summary><span class="ag-num">05</span><span class="ag-ask">Aux Out 的 focus 能否直接沿用 Alternate Audio 的邏輯？</span><span class="ag-pill ag-red">等待 Harman</span></summary>
          <div class="ag-body">
            結論：邏輯可以沿用，但要先等 Harman 定義好 AUX 音源與對應 bus，才能真正接上。目前卡在等待 Harman 釋出 AUX 相關設定。
            <div class="ag-jira">Jira: NR1LT-2860</div>
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">06</span><span class="ag-ask">MBA 能否完全不做特殊的 SourceId 處理？</span><span class="ag-pill ag-good">TS 已接受</span></summary>
          <div class="ag-body">
            結論與第 3 項一致：MBA 不需要獨立 focus，也不需要特殊的 SourceId 處理，直接沿用 Main Audio 或 CarPlay Media 即可，因為配置上兩者本來就指向同一個 bus／volume group。
          </div>
        </details>
      </div>

      <!-- Ducking -->
      <div class="ag-topic-block">
        <div class="ag-topic-head"><h3>Ducking</h3><span class="ag-count">9 項 — 最大宗</span></div>
        <p class="ag-topic-note">建議先讀上方「Ducking／Focus 核心概念」再看這裡的細項。</p>

        <details class="ag-issue">
          <summary><span class="ag-num">07</span><span class="ag-ask">系統是否已支援 Main Audio 整體的降音，不只 Media 頻道？</span><span class="ag-pill ag-good">已結案</span></summary>
          <div class="ag-body">
            確認 CarPlay 電話／鈴聲／經典 Siri 各自都有獨立 bus、也都不在降音例外清單上，本來就可以被降音；唯獨 CarPlay Navi 是刻意排除的例外。不需要改 Harman 設定或 App 端邏輯。
            <div class="ag-jira">Jira: NR1LT-4791 / NR1LT-2881</div>
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">08</span><span class="ag-ask">Aux 120/121 這兩個編號還有沒有在用？</span><span class="ag-pill ag-red">等待 Harman</span></summary>
          <div class="ag-body">
            確認 120（AuxOut）要保留給 eSiri 輸出用，121（AuxIn）已確認不需要。目前兩者都還沒對應到 Harman 的實際 bus，等 Harman 定義好 AUX 音源後才能正式接上、並把 121 從 AudioSourceClassifier.INFO2 移除。
            <div class="ag-jira">Jira: NR1LT-2860</div>
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">09</span><span class="ag-ask">F6 ACTION_WAIT 對 Projection client 端代表什麼？</span><span class="ag-pill ag-good">TS 已接受</span></summary>
          <div class="ag-body">
            ACTION_WAIT 對應「延後直到更高優先權來源釋放」，不是拒絕（拒絕是另一個值 ACTION_DENY）。Client 應該耐心等待後續 callback，不要當作失敗重試。
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">10</span><span class="ag-ask">CarPlay App 能否明確指定 Alternate 的路由？</span><span class="ag-pill ag-good">TS 已接受</span></summary>
          <div class="ag-body">
            Alternate routing 的設定屬於車機端負責，MD 會提供對應的 volume group、car_audio_configuration.xml 與 context mapping，不需要 CPAA 自己去判斷。
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">11</span><span class="ag-ask">Alternate 跟 CarPlay Navi 需要不同行為嗎？</span><span class="ag-pill ag-good">TS 已接受</span></summary>
          <div class="ag-body">
            確認 CarPlay Navi 是 Alternate 的子集，兩者共用同一條 bus13_carplay_navi_out 與同一個 stream（CP_NAVI），一個 AudioSource 沒辦法承載兩種降音行為，除非 Harman 額外定義第二個 AudioSource／bus，否則沒有分開處理的空間。也沒找到 R10 規範要求兩者必須不同。因為 SetupRequest 跟 duckAudio 兩個命令時序很接近、間隔不保證，App 端目前也無法可靠分辨這兩種情境。
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">12</span><span class="ag-ask">Harman MIX_DUCK 的改動能否提前跟 Phase 1 並行？</span><span class="ag-pill ag-good">已結案</span></summary>
          <div class="ag-body">
            確認目前的 MIX_NODUCK 是對的：代表 Alternate 啟用時 HAL 不會自動降音，降音改由手機端主動送出的 duckAudio 觸發。MIX_DUCK 會變成自動降音，不是想要的行為，因此不需要改 Harman 設定。
            <div class="ag-jira">Jira: NR1LT-4791 / NR1LT-2881</div>
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">13</span><span class="ag-ask">Pause vs Mix：Alternate 該混音還是暫停主音訊？</span><span class="ag-pill ag-blue">程式碼已完成，等 Build</span></summary>
          <div class="ag-body">
            結論：Alternate 一律跟主音訊混音、絕不 pause；是否降音只看手機端有沒有送出 duckAudio。MD 將提供新的 duck/unduck 介面；原本用來區分情境的 source ID 68/69 因為時序無法可靠分辨，建議只保留一個（68，NODUCK 結尾）。狀態：程式碼已完成，等待 engineering build 與 PR（卡在 VPN 問題）。
            <div class="ag-jira">Jira: NR1LT-2860 / NR1LT-4791 / NR1LT-2881</div>
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">14</span><span class="ag-ask">Unduck 的 timeout 該從哪裡算？Projection crash 怎麼處理？</span><span class="ag-pill ag-good">已結案</span></summary>
          <div class="ag-body">
            澄清 durationMs 是 duck/fade 動作本身的持續時間，不是 timeout 概念。復原是事件驅動的：binderDied 會在 Projection 終止時觸發 unduck，session 中斷／斷線也會清除降音狀態；不需要額外的 isDucking 查詢介面。MBA 會跟著 Main Audio 一起被降音（共用 bus0_media_out／Volume Group 0）。
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">15</span><span class="ag-ask">requestDuck 的簽章要不要拿掉 audioSourceId？</span><span class="ag-pill ag-blue">程式碼已完成，等 Build</span></summary>
          <div class="ag-body">
            雙方同意改為 requestDuck(durationMs, volumeLevelDb) 與 requestUnduck()，拿掉 audioSourceId，貼齊 CarPlay 規格只有兩個參數的設計。這是全新 API，不影響既有功能，AudioManagement 會依呼叫端自行推導 zone 與 reason。狀態：程式碼已完成，等待 engineering build 與 PR。
            <div class="ag-jira">Jira: NR1LT-4791 / NR1LT-2881</div>
          </div>
        </details>
      </div>

      <!-- Volume -->
      <div class="ag-topic-block">
        <div class="ag-topic-head"><h3>Volume</h3><span class="ag-count">2 項</span></div>
        <p class="ag-topic-note">MBA 音量跟隨行為、以及 App 端邏輯是否延續舊案。</p>

        <details class="ag-issue">
          <summary><span class="ag-num">16</span><span class="ag-ask">MBA 跟 Main Audio 混音時，音量該怎麼跟著走？</span><span class="ag-pill ag-amber">等待確認影響範圍</span></summary>
          <div class="ag-body">
            Harman 確認 MBA 音量本來就會跟著同類型的 Main Audio 走（MBA media 跟 Main Audio media、MBA VR 跟 Main Audio VR），且這個設定已在其他專案通過 CarPlay 認證，不需要改設定。雙方同意接受現況（MBA 固定在 media bus 上），但保留未來若有認證或車廠需求時，請 Harman 支援調整的空間。
            <div class="ag-jira">Jira: NR1LT-2860</div>
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">17</span><span class="ag-ask">App 端維持跟舊案一致的做法夠嗎？</span><span class="ag-pill ag-good">已結案</span></summary>
          <div class="ag-body">
            Focus 邏輯完全比照舊實作（用 Source ID 申請），加上新的 duck 指令；5 個不同取樣率的電話 bus 合併成 48kHz 一條；MBA 44.1kHz→48kHz 的轉換交給 App 端做（延遲較低，可精準到 35ms）；eSiri 上行維持 setDeviceId 指定裝置，其他上行只用 setInputPreset；錄音取樣率支援 24k/16k/48k，轉換都在 App 端完成。
          </div>
        </details>
      </div>

      <!-- Mic -->
      <div class="ag-topic-block">
        <div class="ag-topic-head"><h3>Mic</h3><span class="ag-count">1 項</span></div>
        <details class="ag-issue">
          <summary><span class="ag-num">18</span><span class="ag-ask">eSiri、經典 Siri、CarPlay 電話、eCall 等麥克風使用者能否同時擷取？</span><span class="ag-pill ag-red">等待 Harman</span></summary>
          <div class="ag-body">
            確認唯一真的會同時出現的情境是 eSiri + CarPlay 電話。雖然 Android 14 本身允許多個音訊串流同時開啟，但真正的限制在 ECNR——ECNR 同一時間只能針對一種情境配置，Harman 確認通話中無法重新配置 ECNR，因此就算兩個串流都開，第二個也只會收到靜音而非真正可用的並行擷取。麥克風目前仍是單一資源、以優先權方式輪替使用。eSiri 的完整範圍仍待 MD 與 Harman 進一步討論。
            <div class="ag-jira">Jira: NR1LT-2860 / NR1LT-593</div>
          </div>
        </details>
      </div>

      <!-- ECNR -->
      <div class="ag-topic-block">
        <div class="ag-topic-head"><h3>ECNR</h3><span class="ag-count">5 項</span></div>
        <p class="ag-topic-note">回音消除／降噪的介面、鈴聲導航是否啟用、以及 eSiri 新增後的參數配置。</p>

        <details class="ag-issue">
          <summary><span class="ag-num">19</span><span class="ag-ask">目前 ECNR 情境使用的介面與參數是否正確？</span><span class="ag-pill ag-good">TS 已接受</span></summary>
          <div class="ag-body">
            確認目前 review 過的介面與參數跟現況、觀察到的 Siri 流程一致。ECNR 參數由 MD 與 Harman 負責，CarPlay App 端只需要關注 bus id，不需要處理 ECNR 本身。
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">20</span><span class="ag-ask">CarPlay 鈴聲／Navi 到底會不會啟用 ECNR？</span><span class="ag-pill ag-amber">等待 MD 回饋</span></summary>
          <div class="ag-body">
            確認鈴聲與導航確實不需要 ECNR；文件中提到的 SSE_CP_Ring.scd／SSE_CP_Navi.scd 其實是測試用的暫定占位檔名，並不存在，會從流程文件移除。但有個相關發現：這兩條 bus 在還沒先啟用對應音源前打開會沒有聲音（跟回音消除無關，是音訊路徑還沒接通的問題），這部分還在跟 Harman 協調中。
            <div class="ag-jira">Jira: NR1LT-2860 / NR1LT-593</div>
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">21</span><span class="ag-ask">新加入的 eSiri，ECNR 該用哪些參數？</span><span class="ag-pill ag-amber">等待 MD 回饋</span></summary>
          <div class="ag-body">
            目前 eSiri 流程使用 SSE_CP_Siri.scd 搭配 Siri_WIFI_UL/Siri_WIFI_DL 情境，eSiri 上行對應 bus8_esiri_ul_in、16kHz。詳細參數可提供，但收尾動作跟第 20 項一樣，卡在兩個占位 scd 檔的處理進度。
            <div class="ag-jira">Jira: NR1LT-2860</div>
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">22</span><span class="ag-ask">CP 端保留的 SCD 副本是否多餘、能否刪除？</span><span class="ag-pill ag-good">TS 已接受</span></summary>
          <div class="ag-body">
            確認 SCD 檔已隨系統映像檔完整整合，且依變體（variant）不同內容也不同；App 只需要透過 API 傳檔名，由 HAL 自己載入對應版本，完全不需要 App 端自己放 SCD 檔——CP 端保留的副本等於是多餘、甚至可能對不上正確版本，應該刪除。
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">23</span><span class="ag-ask">Apple 新增的 updateVocoderInfo() 需要新的 App→FW→HAL 介面嗎？</span><span class="ag-pill ag-amber">等待確認</span></summary>
          <div class="ag-body">
            Harman 確認 ECNR 在通話中無法重新啟動，取樣率在通話一開始就固定；vocoder 中途改變時，App 端只需重新取樣到那個固定值即可（呼應 Volume 主題已有的 App 端 SRC 做法）。FaceTime 專屬 SCD 只給 FaceTime 用，因此不需要新增介面。但實際上這個參數是否真的需要往下傳給 ECNR，還要再跟 Cerence 與 Harman 進一步確認。
            <div class="ag-jira">Jira: NR1LT-2860 / NR1LT-593</div>
          </div>
        </details>
      </div>

      <!-- Performance -->
      <div class="ag-topic-block">
        <div class="ag-topic-head"><h3>Performance</h3><span class="ag-count">1 項</span></div>
        <details class="ag-issue">
          <summary><span class="ag-num">24</span><span class="ag-ask">100ms Setup/Teardown 與全程無爆音要求，系統準備好了嗎？</span><span class="ag-pill ag-good">TS 已接受</span></summary>
          <div class="ag-body">
            CarPlay 音源已有專屬防爆音處理（16ms ramp，非預設的 50/25ms 淡入淡出）；量測顯示 DSP 從 setup request 到就緒約需 40–65ms，在 100ms 預算內。兩個待辦：內部 setup timeout 目前設在 250ms（遠高於 Apple 的 100ms 要求），需要調整；Teardown 時間尚未量測，會針對新的 100ms 要求做特性化。全生命週期的無爆音／無吃字驗證屬於台架測試工作，留到認證階段進行。
          </div>
        </details>
      </div>

      <!-- Android Auto -->
      <div class="ag-topic-block">
        <div class="ag-topic-head"><h3>Android Auto</h3><span class="ag-count">6 項</span></div>
        <p class="ag-topic-note">語音辨識（VR）錄音的擷取路徑、focus 處理，以及幾個「舊案怎麼做、為什麼要改」的追問。</p>

        <details class="ag-issue">
          <summary><span class="ag-num">25</span><span class="ag-ask">AUDIOFOCUS_LOSS_TRANSIENT 跟某行 log 是否真的相關？</span><span class="ag-pill ag-good">TS 已接受</span></summary>
          <div class="ag-body">
            澄清「interrupt AA, media focus loss return」這行 log 跟 AA VR 錄音問題無關；真正要處理的是 AUDIOFOCUS_LOSS_TRANSIENT 分支——要在對應方法中加上跟現有 AUDIOFOCUS_LOSS 分支類似的提早 return，避免暫時性的媒體 focus 遺失中斷正在進行的 AA 語音。判斷依據改用 AA 的語音狀態（而非不可靠的 causeAudioId）。TS 已確認自家程式碼中對應的狀態旗標，會加上這個提早 return。
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">26</span><span class="ag-ask">AA VR 上行的擷取來源參數該用什麼？</span><span class="ag-pill ag-amber">等待 MD 回饋</span></summary>
          <div class="ag-body">
            Harman 確認 AA VR 上行需要用 AAudio（而非 Java 的 AudioRecord），因為擷取表指定這條路徑是 1ch/16kHz、低延遲、AAudio 介面，原因是降低延遲與抖動；擷取參數本身不變（等同 VOICE_RECOGNITION、16kHz mono、不指定裝置），範圍只限 AA VR 上行，其餘 AA 功能仍維持 Java AudioTrack。App 端則反映：現行實作與前代都在 Java layer，改成 native 需要大幅改動，且沒查到明確要求 AA VR 錄音一定要低延遲的認證條款，希望能提供依據。
            <div class="ag-jira">Jira: NR1LT-3329 / NR1LT-3330</div>
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">27</span><span class="ag-ask">改用 AAudio 等於方案變更，為什麼不能留在 Java layer？</span><span class="ag-pill ag-amber">等待 MD 回饋</span></summary>
          <div class="ag-body">
            與第 26 項為同一議題的延伸提問。AAudio 需求來自 Harman 的擷取表規格，並非 MD 自訂；App 端持保留態度，等待更明確的低延遲認證依據。
            <div class="ag-jira">Jira: NR1LT-3329 / NR1LT-3330</div>
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">28</span><span class="ag-ask">VR 結束時停止 asp，是否需要修改？</span><span class="ag-pill ag-good">TS 已接受</span></summary>
          <div class="ag-body">
            CP 表示可以接受現行做法，不需要修改，維持現狀。
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">29</span><span class="ag-ask">要求修改 AA 內部邏輯的理由是什麼？能否先忽略？</span><span class="ag-pill ag-good">TS 已接受，暫緩</span></summary>
          <div class="ag-body">
            修改理由不是臆測，是實測到的 focus 洩漏——量到 8 次 VR focus 請求卻只有 3 次釋放，原因是特定函式在狀態旗標已為 false 時會跳過釋放，但平台當下可能仍持有 focus，導致該次釋放永遠不會發生。沒被釋放的 VR 來源會一直佔用最高優先權，音量鍵與仲裁行為都會跟著跑掉；這不只影響 Android Auto，CarPlay 的鈴聲／通話也有一樣的狀況。這是獨立於錄音問題之外、可以之後再修的項目，暫時維持現狀，待進一步指示。
          </div>
        </details>

        <details class="ag-issue">
          <summary><span class="ag-num">30</span><span class="ag-ask">舊案就是這樣做，改動的具體 bug 或設計依據是什麼？</span><span class="ag-pill ag-good">TS 已接受，暫緩</span></summary>
          <div class="ag-body">
            可以先維持現行實作，但這個項目要保持開啟、不要關閉。量測顯示麥克風請求到第一次讀取之間約有 290ms 間隔，每次辨識開頭都會被切掉一小段，預期會在延遲與生命週期驗證階段重新浮現。留一個待確認問題：目前的輪詢迴圈是否是在等待語音助理播放完畢的狀態訊號——如果是，修法應該是改用那個狀態訊號，而不是拿掉固定的 sleep。
          </div>
        </details>
      </div>
    </section>

    <section id="ag-status">
      <div class="ag-eyebrow">07 — 一眼看懂</div>
      <h2>目前整體進度</h2>
      <p class="ag-lede">30 個問題目前的分布狀態。「TS 已接受」不代表已經在車上驗證完成，只代表雙方對「該怎麼做」已有共識，多數還要等實際 build／測試收斂。</p>
      <div class="ag-card">
        <div style="display:flex; flex-direction:column; gap:10px;">
          <div style="display:flex; align-items:center; gap:12px;">
            <div style="width:150px; font-size:13px; color:var(--muted);">TS 已接受 / 結案</div>
            <div style="flex:1; background:var(--panel-2); border-radius:6px; overflow:hidden; height:20px;">
              <div style="width:60%; height:100%; background:var(--good);"></div>
            </div>
            <div class="ag-mono" style="width:30px; font-size:13px;">18</div>
          </div>
          <div style="display:flex; align-items:center; gap:12px;">
            <div style="width:150px; font-size:13px; color:var(--muted);">等待 MD 回饋</div>
            <div style="flex:1; background:var(--panel-2); border-radius:6px; overflow:hidden; height:20px;">
              <div style="width:23%; height:100%; background:var(--amber);"></div>
            </div>
            <div class="ag-mono" style="width:30px; font-size:13px;">7</div>
          </div>
          <div style="display:flex; align-items:center; gap:12px;">
            <div style="width:150px; font-size:13px; color:var(--muted);">卡在 Harman 依賴</div>
            <div style="flex:1; background:var(--panel-2); border-radius:6px; overflow:hidden; height:20px;">
              <div style="width:10%; height:100%; background:var(--red);"></div>
            </div>
            <div class="ag-mono" style="width:30px; font-size:13px;">3</div>
          </div>
          <div style="display:flex; align-items:center; gap:12px;">
            <div style="width:150px; font-size:13px; color:var(--muted);">程式碼完成／等 Build</div>
            <div style="flex:1; background:var(--panel-2); border-radius:6px; overflow:hidden; height:20px;">
              <div style="width:7%; height:100%; background:var(--blue);"></div>
            </div>
            <div class="ag-mono" style="width:30px; font-size:13px;">2</div>
          </div>
        </div>
      </div>
    </section>

    <section id="ag-glossary">
      <div class="ag-eyebrow">08 — 備查</div>
      <h2>縮寫詞彙表</h2>
      <p class="ag-lede">摘自架構文件 3.1 節，看不懂縮寫時回來查。</p>
      <div class="ag-gloss">
        <div class="ag-g"><b>SOC</b> System on Chip</div>
        <div class="ag-g"><b>AMP</b> Amplifier</div>
        <div class="ag-g"><b>HFP</b> Hands-Free Profile</div>
        <div class="ag-g"><b>PCM</b> Pulse Code Modulation</div>
        <div class="ag-g"><b>DSP</b> Digital Signal Processor</div>
        <div class="ag-g"><b>ETH</b> Ethernet</div>
        <div class="ag-g"><b>BT</b> Bluetooth</div>
        <div class="ag-g"><b>EQ</b> Equalization</div>
        <div class="ag-g"><b>A2B</b> Automotive Audio Bus</div>
        <div class="ag-g"><b>A2DP</b> Advanced Audio Distribution Profile</div>
        <div class="ag-g"><b>ADSP</b> Audio Digital Signal Processor</div>
        <div class="ag-g"><b>AEC</b> Acoustic Echo Cancellation</div>
        <div class="ag-g"><b>ANC</b> Active Noise Cancellation</div>
        <div class="ag-g"><b>DAC</b> Digital-to-Analog Converter</div>
        <div class="ag-g"><b>ECNR</b> Echo Cancellation and Noise Reduction</div>
        <div class="ag-g"><b>ENT</b> Entertainment</div>
        <div class="ag-g"><b>HAL</b> Hardware Abstraction Layer</div>
        <div class="ag-g"><b>HMI</b> Human Machine Interface</div>
        <div class="ag-g"><b>I2C</b> Inter-Integrated Circuit</div>
        <div class="ag-g"><b>I2S</b> Inter-IC Sound</div>
        <div class="ag-g"><b>TDM</b> Time Division Multiplexing</div>
        <div class="ag-g"><b>VCPU</b> Vehicle Control Processing Unit</div>
        <div class="ag-g"><b>DRC</b> Dynamic Range Control</div>
        <div class="ag-g"><b>SCV</b> Speed Controlled Volume</div>
        <div class="ag-g"><b>VHAL</b> Vehicle Hardware Abstraction Layer</div>
        <div class="ag-g"><b>SYSAD</b> System Architectural Design</div>
        <div class="ag-g"><b>SYSRS</b> System Requirements</div>
        <div class="ag-g"><b>MBA</b> Main Buffered Audio</div>
      </div>
    </section>
`;

// --- 問題處理經驗 -------------------------------------------------------------
// Hand-written post-mortems for issues whose root cause is settled. They live in
// this list rather than in a separate document so they ship with the dashboard and
// need no login to read; add a new entry by prepending an object here. Entries are
// collapsed by default — this card is reference material, not a daily number.
const ISSUE_NOTES = [
  {
    id: 'cold-boot-replaced-by-str',
    date: '2026-12-22',
    title: '冷啟動測試改用熱啟動代替:實驗室同意,ICS power down 不用再追 Harman',
    html: `
      <p class="issue-lead">玉飛和和碩 AA 實驗室溝通後的結論:這個專案可以按照<b>「不支援冷啟動」</b>過台架,
      冷啟動的用例<b>用熱啟動(STR)代替測試</b>。
      依據是我們的實車要<b>八天</b>才會從 STR 進入深度睡眠。
      所以冷啟動這題不再追蹤,ICS power down(<a href="https://mobiledrivetech.atlassian.net/browse/NR1LT-7747" target="_blank" rel="noopener">NR1LT-7747</a>)也從 Harman dependency 移除。</p>

      <h4>為什麼原本卡在這裡</h4>
      <ul>
        <li>AA pretest ST0 要用腳本自動做 100 次冷啟動,原本要靠 ICS power down 才做得到,而這個功能 Harman 還沒實作。</li>
        <li>改用手動斷電,實驗室能接受但不建議:要提 ER,還要先拍完整一輪測試的影片上傳;中間出一次問題就要重測,預留的三週大概率不夠。</li>
      </ul>

      <h4>換成熱啟動之後,仍然要滿足的條件</h4>
      <div class="issue-table-wrap">
        <table class="issue-table">
          <thead><tr><th>對象</th><th>條件</th><th>備註</th></tr></thead>
          <tbody>
            <tr>
              <td>台架</td>
              <td>必須能<b>直接進入 STR</b></td>
              <td>要解決目前得先拔出 TBM 的手順問題</td>
            </tr>
            <tr>
              <td>實車</td>
              <td>必須能<b>直接進入 STR</b></td>
              <td>最近的實車認證項是 CP Location,<b>要在這個節點前解決</b></td>
            </tr>
            <tr>
              <td>從 STR 恢復</td>
              <td><b>不能顯示開機動畫</b></td>
              <td></td>
            </tr>
            <tr>
              <td>台架 CAN TEST 腳本</td>
              <td>冷、熱啟動的間隔時間要<b>保留差異</b></td>
              <td>冷啟動雖然也用熱啟動測,但從 IGN OFF 開始的停留時間要更久一點</td>
            </tr>
          </tbody>
        </table>
      </div>

      <p><b>不用追的是冷啟動,不是 STR。</b>IGN OFF 後 CAN 不休眠的問題(<a href="https://mobiledrivetech.atlassian.net/browse/NR1LB-284" target="_blank" rel="noopener">NR1LB-284</a>)仍要繼續追,
      因為進不了 STR,熱啟動也測不了。</p>
    `,
  },
  {
    id: 'cerence-cr1-scope-gap',
    date: '2026-11-09',
    title: 'Cerence 合約漏算 Enhanced Siri 與第二次認證的 ITU-T,補一張 CR1 要 $75,100',
    html: `
      <p class="issue-lead">MDT(Mobile Drive Netherlands B.V.)與 Cerence 談 Stellantis R1 Low – Refresh
      的 ECNR/SSE 合約時,SOW#1 漏掉兩塊:<b>Enhanced Siri(via Push-to-Talk)的調校與認證</b>,
      以及<b>第二次認證(Launch 2)同樣需要完整 SSE 調校 + ITU-T 量測</b>,不是只把第一次的結果再送一次。
      補回來就是 <code>CR1 to SOW#1</code>,追加 <b>$75,100 USD</b>(2026-07-16 起草,2026-10-07 定稿)。</p>

      <h4>追加的錢花在哪</h4>
      <div class="issue-table-wrap">
        <table class="issue-table">
          <thead><tr><th>Work Package</th><th>內容</th><th>費用</th></tr></thead>
          <tbody>
            <tr>
              <td>WP3</td>
              <td><b>Launch 2 完整 SSE 調校 + CarPlay 認證</b>:BT-HF ITU-T P.1100/P.1110 量測與調校、
              CarPlay USB+WiFi Tel P.1100 / P.1110 / SWB P.1120、FaceTime 主觀測試、
              報告與參數交付、barge-in 錄音與訊號分析<span class="issue-chip stop">這一項就佔 86%</span></td>
              <td>$64,300</td>
            </tr>
            <tr><td>WP1</td><td>Enhanced Siri(PTT)— Launch 1,內建擴大機</td><td>$3,600</td></tr>
            <tr><td>WP2</td><td>Enhanced Siri(PTT)— Launch 1,外接擴大機</td><td>$3,600</td></tr>
            <tr><td>WP4</td><td>Enhanced Siri(PTT)— Launch 2,內建擴大機</td><td>$3,600</td></tr>
            <tr><td>合計</td><td>Enhanced Siri 三次共 $10,800;第二次認證 $64,300</td><td><b>$75,100</b></td></tr>
          </tbody>
        </table>
      </div>

      <p><b>比例本身就是教訓:</b>大家討論時盯著「Enhanced Siri 有沒有包含」,
      但真正貴的是「第二次認證要重做一次完整調校與 ITU-T」—— 一條沒人提的假設,
      價格是 Enhanced Siri 三次加起來的六倍。</p>

      <h4>下次跟音訊供應商簽約,這幾條要逐條問到白紙黑字</h4>
      <div class="issue-table-wrap">
        <table class="issue-table">
          <thead><tr><th>要問的</th><th>為什麼</th></tr></thead>
          <tbody>
            <tr>
              <td>認證幾次</td>
              <td>launch 數 × 車型 × 擴大機配置,每一種組合都是<b>獨立一次調校</b>。
              CR 2.6 明寫:additional vehicles 與 external amplifier variants 要分開調校(分開收費)</td>
            </tr>
            <tr>
              <td>每次都含 ITU-T 嗎</td>
              <td>第二次認證不是「重送報告」。P.1100 / P.1110 / P.1120 的量測與調校會整套再做一次</td>
            </tr>
            <tr>
              <td>use case 逐條列</td>
              <td>Enhanced Siri(PTT)、CarPlay Siri、Siri Eyes Free、Android Auto VR、FaceTime、
              3rd Party VR、ECALL…<b>沒列進表格的就不在範圍</b>。Enhanced Siri 正是這樣掉出去的</td>
            </tr>
            <tr>
              <td>語言數</td>
              <td>Enhanced Siri 認證要做 VAD <b>9 種語言</b>、KWD <b>2 種</b>(en-US、es-ES)。
              加拿大法語/墨西哥西語/英式英語/葡語雖然 R1 Low Refresh 有支援,但不在 Apple KWD 要求內 —— 語言數直接是成本</td>
            </tr>
            <tr>
              <td>誰出車、誰付運費</td>
              <td>調校地點是 Cerence 位於 Farmington Hills, Michigan 的 Car Lab,
              <b>車輛運送與差旅由 MDT 負擔</b>;改到我方場地則場地與設備要符合其 checklist</td>
            </tr>
            <tr>
              <td>前置通知要多久</td>
              <td>同一份文件有兩種說法:2.4 與 6.3 TBC 寫<b>至少 3 個月</b>,M8 卻寫<b>至少 8 週</b>。
              排 Launch 2 之前要先問哪一個算數<span class="issue-chip start">待確認</span></td>
            </tr>
            <tr>
              <td>自己調可不可以</td>
              <td>不行。2.4 最後一句:<b>車輛若非由 Cerence 調校與驗證,Cerence 不保證能通過 ITU-T</b>。
              沒有「我們自己調完、請你出報告」這條便宜路</td>
            </tr>
            <tr>
              <td>哪些明確不含</td>
              <td>本 CR <b>不含 APQM 測試</b>(2.5);support <b>不含 update/upgrade</b>,
              額外支援要<b>另開 SOW</b>(6.5);任何加項都要書面變更單(第 8 章)</td>
            </tr>
            <tr>
              <td>測不過誰付錢</td>
              <td>驗收期 3 週、最多 3 次修正循環;歸責於 Cerence 時重測免費,
              且 7(h) 明文把 tuning / ITU-T / CarPlay 認證工作留在 7(g) 之下 —— 這條有爭取到,要留著當下次的範本</td>
            </tr>
          </tbody>
        </table>
      </div>

      <h4>留這則的用意</h4>
      <p>這跟下面那則「Enhanced Siri 當初在 SYS2 沒寫清楚」是<b>同一個源頭</b>:
      Enhanced Siri 在需求階段沒被當成一個獨立項目,於是下游每一層都各付一次代價 ——
      SYS2 要重拆三條需求、Harman 要開 CR、Cerence 這邊是 $75,100。
      <b>需求階段少寫一行,合約階段是用錢補的。</b>
      所以談約時的動作很單純:把 use case 清單、認證次數、每次的測試項目,
      逼成一張表附在 SOW 裡,而不是寫在往來信件中。</p>

      <p class="issue-lead">來源:<i>CR1 to SOW#1 Between Mobile Drive Netherlands B.V. and Cerence for
      ECNR Software for Stellantis R1 Low - Refresh</i>(v0.5,2026-10-07,Cerence ID19917),
      母約 MPSA 2026-05-06。</p>
    `,
  },
  {
    id: 'esiri-sys2-underspecified',
    date: '2026-10-19',
    title: 'Enhanced Siri 當初在 SYS2 沒寫清楚,現在拆成三條新需求重談',
    html: `
      <p class="issue-lead">Harman ↔ MDT 的 CP/AA 認證音訊需求(RAR)對齊,走到 2026-10-19 這一版,
      <b>Enhanced Siri(e-Siri)相關的未決項目被整包抽出來,重新拆成三條專屬需求</b>
      <code>NEW-eSiri-01 / 02 / 03</code> 另外談。這是 Harman 提的,MDT 接受。</p>

      <p>會走到這一步的原因不是技術難,是<b>當初 SYS2 對 Enhanced Siri 的描述不夠明確</b> ——
      需求邊界沒定義清楚,雙方各自照自己的理解往下做,等到認證階段要逐條對齊時,
      散在各處的歧義一次爆出來,只能停下來重新定義。</p>

      <h4>2026-10-19 這一版改了什麼</h4>
      <div class="issue-table-wrap">
        <table class="issue-table">
          <thead><tr><th>項目</th><th>內容</th></tr></thead>
          <tbody>
            <tr>
              <td>Column C</td>
              <td>雙方已有共識的條目,更新成議定後的需求文字</td>
            </tr>
            <tr>
              <td>Enhanced Siri</td>
              <td>原本散落的未決項目,整併成 <code>NEW-eSiri-01/02/03</code> 三條獨立需求<span class="issue-chip start">待討論</span></td>
            </tr>
            <tr>
              <td>Column G</td>
              <td>MDT 這次的意見(MDT Comments 2026.10.19),與 Column F 的舊意見分開放</td>
            </tr>
          </tbody>
        </table>
      </div>

      <h4>那份 Excel 的顏色怎麼讀</h4>
      <div class="issue-table-wrap">
        <table class="issue-table">
          <thead><tr><th>顏色</th><th>狀態</th></tr></thead>
          <tbody>
            <tr><td>白</td><td>雙方已同意</td></tr>
            <tr><td>紅</td><td>Out of Scope</td></tr>
            <tr><td>黃</td><td>討論中(NRL-392361)</td></tr>
            <tr><td>綠</td><td>本次新增待討論(NEW-eSiri-01/02/03)</td></tr>
          </tbody>
        </table>
      </div>

      <h4>留這則的用意</h4>
      <p><b>需求在 SYS2 階段就要想清楚,否則之後反覆會很花時間。</b>
      Enhanced Siri 這條線從 SYS2 沒定義清楚,一路拖到認證期才要重新拆條目對齊,
      中間所有基於各自理解做掉的東西都要重新確認。下次寫 SYS2 遇到
      「這段行為邊界好像有兩種讀法」的時候,當場問清楚比留到認證期便宜得多。</p>

      <p class="issue-lead">對應信件:<i>Re: Harman - MDT discussion related to audio requirements for CP/AA cert</i>
      (JesseCHHuang,2026-10-19,附件 <code>Harman_RAR_MDT_feedback_20261019.xlsx</code>)。</p>
    `,
  },
  {
    id: 'bench-import-tariff',
    date: '2026-10-06',
    title: '認證測試台進口中國:29% 關稅砍不掉,能動的只有發票怎麼開',
    html: `
      <p class="issue-lead">認證測試台從美國直送中國,關稅 <b>29%</b>,第一批(1st launch)總成本到 <b>RMB 250K</b>。
      我們查過繞道:美國 ➔ 台灣 ➔ 中國。<b>行不通</b> —— 關稅看的是<b>原產地</b>,只要原產地是美國,從哪裡中轉都一樣。
      所以路線不是槓桿,<b>申報價值的拆法</b>才是:同一台機器,發票開「整台總價」和開「零組件個別價值」,稅基差很多。</p>

      <h4>三件已經確認的事</h4>
      <div class="issue-table-wrap">
        <table class="issue-table">
          <thead><tr><th>項目</th><th>現況</th><th>影響</th></tr></thead>
          <tbody>
            <tr>
              <td>關稅稅率</td>
              <td>美國直送中國,稅率 29%</td>
              <td>第一批總成本 RMB 250K</td>
            </tr>
            <tr>
              <td>發票開立方式</td>
              <td>目前標示整台測試台的總價值(total bench value)</td>
              <td>稅基拉高,關稅跟著高</td>
            </tr>
            <tr>
              <td>轉運路線</td>
              <td>美國 ➔ 台灣 ➔ 中國<span class="issue-chip stop">已排除</span></td>
              <td>原產地仍是美國,稅率不變,只多運費</td>
            </tr>
          </tbody>
        </table>
      </div>

      <h4>海關目前卡在補件</h4>
      <p>報關類別為<b>試驗台</b>,海關要求補傳隨附單證電子數據,說明商品的<b>結構、功能、原理、完整工作過程</b>,
      並附客觀的產品資料(產品手冊、含網址的官網商品介紹等)。</p>
      <ul>
        <li>海關編號 <code>090220261000072789</code></li>
        <li>回執號 <code>202600009100507527</code></li>
      </ul>

      <h4>待辦</h4>
      <div class="issue-table-wrap">
        <table class="issue-table">
          <thead><tr><th>狀態</th><th>事項</th><th>備註</th></tr></thead>
          <tbody>
            <tr>
              <td><span class="issue-chip start">進行中</span></td>
              <td>補傳海關隨附單證</td>
              <td>結構／功能／原理說明、完整工作過程表述、產品手冊與官網介紹(含網址)</td>
            </tr>
            <tr>
              <td><span class="issue-chip start">下次發貨</span></td>
              <td>發票改列零組件個別價值(parts value)</td>
              <td>取代整台總價(total bench value),目的是降低稅基</td>
            </tr>
            <tr>
              <td><span class="issue-chip stop">已結案</span></td>
              <td>評估美國 ➔ 台灣 ➔ 中國轉運</td>
              <td>無法,原產地是美國,中轉不改變稅率</td>
            </tr>
          </tbody>
        </table>
      </div>

      <p>下次再遇到同類問題,先確認的順序是:<b>原產地 ➔ 申報品名與稅則 ➔ 發票的拆法</b>。
      路線和運費是最後才調的,因為它動不到稅率。</p>
    `,
  },
  {
    id: 'carplay-src-placement',
    date: '2026-09-17',
    title: 'CarPlay 採樣率不統一:SRC 放在 Plugin,底層就不用切 Audio Path',
    html: `
      <p class="issue-lead">CarPlay 會送進 44.1／32／16／8 kHz,而 ADSP 只想固定跑 48 kHz。
      問題不是「要不要做 SRC」,而是<b>誰來做</b> —— 同一段轉換放在 Plugin、放在 AudioFlinger、或讓 DSP 依採樣率切 Audio Path,
      後果差很多:一個多一段 buffer,一個多一次通路切換。Harman 在 Qualcomm 平台的統一做法是
      <b>把 SRC 放進 CarPlay Plugin 的 audio callback</b>,底層一律固定採樣率。</p>

      <h4>建議架構</h4>
      <figure class="issue-figure">
        <svg viewBox="0 0 780 222" role="img" aria-label="CarPlay 的 Media 44.1 kHz 與通話的 8、16、32 kHz 都先在 Plugin 內做 SRC,轉成 Audio Path 要求的採樣率再進 Audio HAL;Media 之後走固定 48 kHz 的 ADSP 與 bus0,通話則維持一條固定採樣率的 Audio Path">
          <defs>
            <marker id="in-src-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"></path></marker>
            <marker id="in-src-a2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#1a8b86"></path></marker>
          </defs>

          <text x="8" y="50" font-size="10.5" fill="currentColor" opacity=".6">MEDIA</text>
          <rect x="8" y="62" width="110" height="30" rx="4" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-opacity=".3"></rect>
          <text x="63" y="81" text-anchor="middle" font-size="11.5" fill="currentColor">44.1 kHz</text>
          <line x1="122" y1="77" x2="152" y2="77" stroke="currentColor" stroke-width="1.4" marker-end="url(#in-src-a)"></line>

          <text x="8" y="130" font-size="10.5" fill="currentColor" opacity=".6">通話 (VOCODER)</text>
          <rect x="8" y="142" width="110" height="30" rx="4" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-opacity=".3"></rect>
          <text x="63" y="161" text-anchor="middle" font-size="11.5" fill="currentColor">8 / 16 / 32 kHz</text>
          <line x1="122" y1="157" x2="152" y2="157" stroke="currentColor" stroke-width="1.4" marker-start="url(#in-src-a)" marker-end="url(#in-src-a)"></line>

          <rect x="158" y="62" width="145" height="110" rx="6" fill="#1a8b86" fill-opacity=".12" stroke="#1a8b86" stroke-width="1.6"></rect>
          <text x="230" y="112" text-anchor="middle" font-size="12.5" fill="currentColor">CarPlay Plugin</text>
          <text x="230" y="130" text-anchor="middle" font-size="11" fill="#1a8b86">SRC in audio callback</text>

          <text x="335" y="68" text-anchor="middle" font-size="10.5" fill="#1a8b86">48 kHz</text>
          <line x1="307" y1="77" x2="362" y2="77" stroke="#1a8b86" stroke-width="1.6" marker-end="url(#in-src-a2)"></line>
          <text x="335" y="148" text-anchor="middle" font-size="10.5" fill="#1a8b86">path rate</text>
          <line x1="307" y1="157" x2="362" y2="157" stroke="#1a8b86" stroke-width="1.6" marker-start="url(#in-src-a2)" marker-end="url(#in-src-a2)"></line>

          <rect x="368" y="62" width="110" height="110" rx="6" fill="none" stroke="currentColor" stroke-opacity=".45"></rect>
          <text x="423" y="122" text-anchor="middle" font-size="12.5" fill="currentColor">Audio HAL</text>

          <line x1="482" y1="77" x2="512" y2="77" stroke="currentColor" stroke-width="1.4" marker-end="url(#in-src-a)"></line>
          <line x1="482" y1="157" x2="512" y2="157" stroke="currentColor" stroke-width="1.4" marker-start="url(#in-src-a)" marker-end="url(#in-src-a)"></line>

          <rect x="518" y="54" width="110" height="46" rx="6" fill="none" stroke="currentColor" stroke-opacity=".45"></rect>
          <text x="573" y="73" text-anchor="middle" font-size="12.5" fill="currentColor">ADSP</text>
          <text x="573" y="90" text-anchor="middle" font-size="11" fill="currentColor" opacity=".7">固定 48 kHz</text>
          <line x1="632" y1="77" x2="662" y2="77" stroke="currentColor" stroke-width="1.4" marker-end="url(#in-src-a)"></line>
          <rect x="668" y="54" width="104" height="46" rx="6" fill="none" stroke="currentColor" stroke-opacity=".45"></rect>
          <text x="720" y="73" text-anchor="middle" font-size="12.5" fill="currentColor">bus0</text>
          <text x="720" y="90" text-anchor="middle" font-size="11" fill="currentColor" opacity=".7">與 USB 共用</text>

          <rect x="518" y="134" width="254" height="46" rx="6" fill="none" stroke="currentColor" stroke-opacity=".45"></rect>
          <text x="645" y="153" text-anchor="middle" font-size="12.5" fill="currentColor">固定採樣率 Audio Path</text>
          <text x="645" y="170" text-anchor="middle" font-size="11" fill="currentColor" opacity=".7">不隨 Vocoder 換率切換</text>

          <text x="390" y="206" text-anchor="middle" font-size="11" fill="#1a8b86">兩條路徑共用一個原則:SRC 一律在 Plugin 完成,底層 Audio Path 不因採樣率改變而切換</text>
        </svg>
        <figcaption>上排是 Media:CarPlay Media 與一般 USB Media 共用 <code>bus0</code>,沒有專用的 MMAP device node,44.1 kHz 在 Plugin 轉成 48 kHz 後全程維持單一採樣率。下排是通話:Vocoder 的 8／16／32 kHz 同樣在 Plugin 收斂,底層只維持少數固定採樣率的 Audio Path。這是 Harman 在 Qualcomm 平台的統一方案,已有其他車載專案經驗。</figcaption>
      </figure>

      <h4>同一個槽位,換人做 SRC 的後果 — 以 Media 44.1 kHz 為例</h4>
      <figure class="issue-figure">
        <svg viewBox="0 0 720 258" role="img" aria-label="三種做法比較:A 由 Plugin 做 SRC,HAL 與 ADSP 都維持 48 kHz;B 由 AudioFlinger 做 SRC,多一段 buffer 與處理延遲;C 由 ADSP 依輸入採樣率切換 Audio Path,切換時造成 audio drop">
          <defs>
            <marker id="in-src-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"></path></marker>
          </defs>
          <text x="0" y="18" font-size="10.5" fill="currentColor" opacity=".55">MEDIA</text>
          <text x="114" y="18" text-anchor="middle" font-size="10.5" fill="currentColor" opacity=".6">輸入</text>
          <text x="259" y="18" text-anchor="middle" font-size="10.5" fill="currentColor" opacity=".6">PLUGIN</text>
          <text x="434" y="18" text-anchor="middle" font-size="10.5" fill="currentColor" opacity=".6">HAL / AUDIOFLINGER</text>
          <text x="624" y="18" text-anchor="middle" font-size="10.5" fill="currentColor" opacity=".6">ADSP</text>
          <line x1="64" y1="24" x2="704" y2="24" stroke="currentColor" stroke-opacity=".2" stroke-dasharray="3 4"></line>

          <text x="56" y="55" text-anchor="end" font-size="11" fill="#1a8b86">A 採用</text>
          <rect x="64" y="32" width="100" height="40" rx="5" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-opacity=".3"></rect>
          <text x="114" y="57" text-anchor="middle" font-size="11" fill="currentColor">44.1 kHz</text>
          <line x1="168" y1="52" x2="190" y2="52" stroke="currentColor" stroke-width="1.3" marker-end="url(#in-src-b)"></line>
          <rect x="194" y="32" width="130" height="40" rx="5" fill="#1a8b86" fill-opacity=".12" stroke="#1a8b86" stroke-width="1.6"></rect>
          <text x="259" y="49" text-anchor="middle" font-size="11.5" fill="currentColor">SRC</text>
          <text x="259" y="64" text-anchor="middle" font-size="11" fill="#1a8b86">→ 48 kHz</text>
          <line x1="328" y1="52" x2="350" y2="52" stroke="currentColor" stroke-width="1.3" marker-end="url(#in-src-b)"></line>
          <rect x="354" y="32" width="160" height="40" rx="5" fill="none" stroke="currentColor" stroke-opacity=".45"></rect>
          <text x="434" y="57" text-anchor="middle" font-size="11.5" fill="currentColor">Audio HAL</text>
          <line x1="518" y1="52" x2="540" y2="52" stroke="currentColor" stroke-width="1.3" marker-end="url(#in-src-b)"></line>
          <rect x="544" y="32" width="160" height="40" rx="5" fill="none" stroke="currentColor" stroke-opacity=".45"></rect>
          <text x="624" y="57" text-anchor="middle" font-size="11.5" fill="currentColor">固定 48 kHz</text>
          <text x="259" y="90" text-anchor="middle" font-size="10.5" fill="#1a8b86">與 callback 同一執行流程,無額外 thread switching</text>

          <text x="56" y="133" text-anchor="end" font-size="11" fill="currentColor" opacity=".7">B 不採用</text>
          <rect x="64" y="110" width="100" height="40" rx="5" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-opacity=".3"></rect>
          <text x="114" y="135" text-anchor="middle" font-size="11" fill="currentColor">44.1 kHz</text>
          <line x1="168" y1="130" x2="190" y2="130" stroke="currentColor" stroke-width="1.3" marker-end="url(#in-src-b)"></line>
          <rect x="194" y="110" width="130" height="40" rx="5" fill="none" stroke="currentColor" stroke-opacity=".3" stroke-dasharray="4 4"></rect>
          <text x="259" y="135" text-anchor="middle" font-size="11" fill="currentColor" opacity=".55">直通</text>
          <line x1="328" y1="130" x2="350" y2="130" stroke="currentColor" stroke-width="1.3" marker-end="url(#in-src-b)"></line>
          <rect x="354" y="110" width="160" height="40" rx="5" fill="#cf4a3e" fill-opacity=".1" stroke="#cf4a3e" stroke-width="1.6"></rect>
          <text x="434" y="127" text-anchor="middle" font-size="11.5" fill="currentColor">AudioFlinger SRC</text>
          <text x="434" y="142" text-anchor="middle" font-size="10.5" fill="#cf4a3e">系統服務內</text>
          <line x1="518" y1="130" x2="540" y2="130" stroke="currentColor" stroke-width="1.3" marker-end="url(#in-src-b)"></line>
          <rect x="544" y="110" width="160" height="40" rx="5" fill="none" stroke="currentColor" stroke-opacity=".45"></rect>
          <text x="624" y="135" text-anchor="middle" font-size="11.5" fill="currentColor">固定 48 kHz</text>
          <text x="434" y="168" text-anchor="middle" font-size="10.5" fill="#cf4a3e">多一段 buffer／處理延遲 → 35 ms 認證風險</text>

          <text x="56" y="211" text-anchor="end" font-size="11" fill="currentColor" opacity=".7">C 不採用</text>
          <rect x="64" y="188" width="100" height="40" rx="5" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-opacity=".3"></rect>
          <text x="114" y="213" text-anchor="middle" font-size="11" fill="currentColor">44.1 kHz</text>
          <line x1="168" y1="208" x2="190" y2="208" stroke="currentColor" stroke-width="1.3" marker-end="url(#in-src-b)"></line>
          <rect x="194" y="188" width="130" height="40" rx="5" fill="none" stroke="currentColor" stroke-opacity=".3" stroke-dasharray="4 4"></rect>
          <text x="259" y="213" text-anchor="middle" font-size="11" fill="currentColor" opacity=".55">直通</text>
          <line x1="328" y1="208" x2="350" y2="208" stroke="currentColor" stroke-width="1.3" marker-end="url(#in-src-b)"></line>
          <rect x="354" y="188" width="160" height="40" rx="5" fill="none" stroke="currentColor" stroke-opacity=".3" stroke-dasharray="4 4"></rect>
          <text x="434" y="213" text-anchor="middle" font-size="11" fill="currentColor" opacity=".55">直通</text>
          <line x1="518" y1="208" x2="540" y2="208" stroke="currentColor" stroke-width="1.3" marker-end="url(#in-src-b)"></line>
          <rect x="544" y="188" width="160" height="40" rx="5" fill="#cf4a3e" fill-opacity=".1" stroke="#cf4a3e" stroke-width="1.6"></rect>
          <text x="624" y="205" text-anchor="middle" font-size="11.5" fill="currentColor">依輸入切 Path</text>
          <text x="624" y="220" text-anchor="middle" font-size="10.5" fill="#cf4a3e">44.1 / 48 kHz</text>
          <text x="624" y="246" text-anchor="middle" font-size="10.5" fill="#cf4a3e">動態切 Audio Path → audio drop</text>
        </svg>
        <figcaption>差異不在有沒有 SRC,而在它落在哪一層。實作上是用 Android／AOSP 的 <code>libaudioflinger</code>／<code>AudioResampler</code> 相關能力,在應用程式的 audio callback thread 裡直接 resample;因為與資料 callback 同一執行流程,沒有額外的 thread switching,但仍需控制 buffer 數量及處理時間。</figcaption>
      </figure>

      <h4>通話 Uplink —— 換率被擋在 Plugin 這一層</h4>
      <figure class="issue-figure">
        <svg viewBox="-34 0 734 190" role="img" aria-label="通話期間 Vocoder 採樣率由 8 kHz 變到 16 kHz 再到 32 kHz,Plugin 的 SRC 比率跟著調整,但 bus 與 Audio Path 維持同一條固定採樣率通路,全程沒有切換,因此不會產生 audio drop">
          <text x="-34" y="16" font-size="10.5" fill="currentColor" opacity=".55">UPLINK</text>
          <text x="388" y="16" text-anchor="middle" font-size="10.5" fill="currentColor" opacity=".6">通話時間 →</text>
          <line x1="289" y1="24" x2="289" y2="112" stroke="#cf4a3e" stroke-opacity=".55" stroke-dasharray="4 4"></line>
          <line x1="455" y1="24" x2="455" y2="112" stroke="#cf4a3e" stroke-opacity=".55" stroke-dasharray="4 4"></line>
          <text x="289" y="20" text-anchor="middle" font-size="10" fill="#cf4a3e">換率</text>
          <text x="455" y="20" text-anchor="middle" font-size="10" fill="#cf4a3e">換率</text>

          <text x="74" y="52" text-anchor="end" font-size="11" fill="currentColor" opacity=".8">Vocoder</text>
          <rect x="86" y="32" width="200" height="26" rx="4" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-opacity=".3"></rect>
          <text x="186" y="49" text-anchor="middle" font-size="11" fill="currentColor">8 kHz</text>
          <rect x="292" y="32" width="160" height="26" rx="4" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-opacity=".3"></rect>
          <text x="372" y="49" text-anchor="middle" font-size="11" fill="currentColor">16 kHz</text>
          <rect x="458" y="32" width="232" height="26" rx="4" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-opacity=".3"></rect>
          <text x="574" y="49" text-anchor="middle" font-size="11" fill="currentColor">32 kHz</text>

          <text x="74" y="94" text-anchor="end" font-size="11" fill="#1a8b86">Plugin SRC</text>
          <rect x="86" y="74" width="200" height="26" rx="4" fill="#1a8b86" fill-opacity=".12" stroke="#1a8b86"></rect>
          <text x="186" y="91" text-anchor="middle" font-size="11" fill="#1a8b86">8 ↔ path rate</text>
          <rect x="292" y="74" width="160" height="26" rx="4" fill="#1a8b86" fill-opacity=".12" stroke="#1a8b86"></rect>
          <text x="372" y="91" text-anchor="middle" font-size="11" fill="#1a8b86">16 ↔ path rate</text>
          <rect x="458" y="74" width="232" height="26" rx="4" fill="#1a8b86" fill-opacity=".12" stroke="#1a8b86"></rect>
          <text x="574" y="91" text-anchor="middle" font-size="11" fill="#1a8b86">32 ↔ path rate</text>

          <text x="74" y="138" text-anchor="end" font-size="11" fill="currentColor" opacity=".8">Bus／Audio Path</text>
          <rect x="86" y="116" width="604" height="30" rx="4" fill="#2e8b57" fill-opacity=".1" stroke="#2e8b57"></rect>
          <text x="388" y="136" text-anchor="middle" font-size="11.5" fill="currentColor">同一條固定採樣率 Audio Path,全程不切換</text>

          <text x="388" y="172" text-anchor="middle" font-size="11" fill="#2e8b57">換率只停在 Plugin 這一層 → 不會有 audio drop</text>
        </svg>
        <figcaption>兩條紅色虛線是通話中 Vocoder 改變採樣率的時刻;它們穿過 Vocoder 與 Plugin 兩列,卻沒有往下切到 bus／Audio Path。Harman 不會為每一種輸入採樣率建立獨立 Audio Path,而是只維持少數固定採樣率的 Audio Path,由 Plugin 負責 8↔16 kHz、16↔32 kHz 等轉換。</figcaption>
      </figure>

      <h4>認證與待確認事項</h4>
      <div class="issue-table-wrap">
        <table class="issue-table">
          <thead><tr><th>項目</th><th>現況</th><th>說明／待確認</th></tr></thead>
          <tbody>
            <tr>
              <td>44.1 → 48 kHz 轉換</td>
              <td>預期無影響</td>
              <td>CarPlay 認證主要驗證 44.1 kHz 能否播放、Latency、Audio Job 與聲學表現,通常不會檢查 ADSP 內部是否原生運作於 44.1 kHz。</td>
            </tr>
            <tr>
              <td>Downlink latency</td>
              <td class="verdict-miss">貼近上限</td>
              <td>目前實測已貼近 <b>35 ms</b> requirement;若改由 AudioFlinger 做 SRC,可能增加 buffer 或處理延遲,帶來認證風險。</td>
            </tr>
            <tr>
              <td>通話 SRC 演算法</td>
              <td class="verdict-extra">待確認</td>
              <td>需確認是否有通過 ITU‑T P.1100／P.1110、Apple MFi／CarPlay 的量產經驗。</td>
            </tr>
            <tr>
              <td>Harman 佐證資料</td>
              <td class="verdict-extra">無法提供</td>
              <td>因保密不能提供其他專案報告,需改以既有實績佐證。</td>
            </tr>
          </tbody>
        </table>
      </div>

      <h4>一句話結論</h4>
      <p>採用「Audio Path／ADSP 固定採樣率,CarPlay Plugin 在 callback 中做 SRC」的方案;好處是不需切換底層通路、可避免 audio drop,但必須特別驗證 resampler 的音質、buffer 與 latency 是否符合認證要求。</p>
      <p style="color:var(--muted); font-size:12px;">來源:<a href="https://app.notion.com/p/SRC-issue-3d61c7f3357e8056b0dbcee22fb537a4?pvs=21" target="_blank" rel="noopener noreferrer">SRC issue · Notion</a></p>
    `,
  },
  {
    id: 'wireless-aa-reconnect',
    date: '2026-09-15',
    title: '三題 PCTS 無線 AA 失敗,是同一個決策放錯了地方',
    tickets: [
      { key: 'NR1LT-4306', note: 'WPC55' },
      { key: 'NR1LT-4165', note: 'WPC20' },
      { key: 'NR1LT-4811', note: 'WPC131' },
    ],
    html: `
      <p class="issue-lead">「要不要自動重連無線 AA」目前由 <b>DMS 依自己記住的上次連線狀態</b>決定;
      而 PCTS 判定依據的是 <b>WPP 協定事件與 error code</b>,那些狀態只有 SmartProjection 看得到。
      決策放在看不到協定的那一層,行為就只能用猜的 —— 於是同一個錯誤往兩個方向跑出來:<b>該連的時候沒連</b>,<b>不該連的時候連了</b>。</p>

      <h4>三個測項各自在測什麼</h4>
      <div class="issue-table-wrap">
        <table class="issue-table">
          <thead><tr><th>測項</th><th>測試情境</th><th>判定條件</th><th>這次的失敗</th></tr></thead>
          <tbody>
            <tr>
              <td>WPC20</td>
              <td>刪除車機與手機兩邊的藍牙配對紀錄 → 重新配對 → 手機跳出提示時點「OK」</td>
              <td>手機連上車機 RFCOMM 後,必須在 <b>1100ms 內</b>拿到車機的 WiFi AP 資訊;手機回報 <code>INSTRUCT_USER_TO_CHECK_THE_PHONE</code> 時,車機<b>不得</b>自行重連</td>
              <td class="verdict-extra">車機搶先重連,手機的 WifiStartRequest 被回 ALREADY_STARTED</td>
            </tr>
            <tr>
              <td>WPC55</td>
              <td>已配對的手機,以 WPP(Wireless Projection Protocol)建立連線:RFCOMM → 車機 WiFi AP → TCP socket → <code>onReadyForProjection</code></td>
              <td>車機收到能力通知後,必須在 <b>1100ms 內</b>主動發起無線 AA(<code>WIFI_REQUEST_START</code> / StartProjection);手機不會再給使用者第二次機會觸發</td>
              <td class="verdict-miss">車機沒有發起,手機等滿 1100ms 後放棄</td>
            </tr>
            <tr>
              <td>WPC131</td>
              <td>連線中由<b>使用者主動</b>中斷(手機送 ByeBye),之後 WPP 重新連上</td>
              <td>原文:<i>HU should not send wifi start request with reason AUTO_LAUNCH to MD after disconnection with ByeBye request followed by a WPP reconnection</i> —— 重連後車機<b>不得</b>再以 AUTO_LAUNCH 發起投影</td>
              <td class="verdict-extra">車機在使用者說「不要」之後約 2 秒又自己連回去</td>
            </tr>
          </tbody>
        </table>
      </div>
      <p>三項共同的前提是 <b>1100ms</b> 這個時間窗與「誰有權發起連線」的歸屬:WPC20／131 要求車機<b>不准</b>主動連,WPC55 要求車機<b>必須</b>主動連。同一套判斷邏輯要同時滿足兩邊,才會暴露出決策放錯層的問題。</p>

      <h4>決策歸屬</h4>
      <figure class="issue-figure">
        <svg viewBox="0 0 760 300" role="img" aria-label="現況是 DMS 依 lastMode 記憶自行決定重連,協定事件停在 SmartProjection;方案是 SmartProjection 依 WPP 事件判斷後呼叫 requestWirelessAaAutoReconnect 由 DMS 執行">
          <defs>
            <marker id="in-ow-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"></path></marker>
            <marker id="in-ow-dms" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#c9781f"></path></marker>
            <marker id="in-ow-ok" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#2e8b57"></path></marker>
          </defs>
          <text x="8" y="16" font-size="12" font-weight="600" fill="currentColor">現況</text>
          <text x="400" y="16" font-size="12" font-weight="600" fill="#2e8b57">方案</text>
          <line x1="370" y1="0" x2="370" y2="300" stroke="currentColor" stroke-opacity=".18" stroke-dasharray="3 4"></line>

          <rect x="8" y="34" width="150" height="40" rx="6" fill="none" stroke="currentColor" stroke-opacity=".45"></rect>
          <text x="83" y="59" text-anchor="middle" font-size="12.5" fill="currentColor">手機 (MD)</text>
          <line x1="83" y1="74" x2="83" y2="112" stroke="currentColor" stroke-width="1.4" marker-end="url(#in-ow-ink)"></line>
          <text x="92" y="97" font-size="11" fill="currentColor" opacity=".75">WPP 事件</text>
          <rect x="8" y="112" width="150" height="54" rx="6" fill="#1a8b86" fill-opacity=".12" stroke="#1a8b86"></rect>
          <text x="83" y="133" text-anchor="middle" font-size="12.5" font-weight="600" fill="#1a8b86">SmartProjection</text>
          <text x="83" y="150" text-anchor="middle" font-size="11" fill="#1a8b86">看得到協定狀態</text>
          <text x="83" y="186" text-anchor="middle" font-size="11" fill="currentColor" opacity=".55">事件到此為止</text>
          <line x1="66" y1="190" x2="100" y2="198" stroke="#cf4a3e" stroke-width="1.6"></line>
          <line x1="100" y1="190" x2="66" y2="198" stroke="#cf4a3e" stroke-width="1.6"></line>

          <rect x="200" y="112" width="150" height="54" rx="6" fill="#c9781f" fill-opacity=".14" stroke="#c9781f"></rect>
          <text x="275" y="133" text-anchor="middle" font-size="12.5" font-weight="600" fill="#c9781f">DMS</text>
          <text x="275" y="150" text-anchor="middle" font-size="11" fill="#c9781f">只憑 lastMode 記憶</text>
          <line x1="275" y1="112" x2="275" y2="80" stroke="#c9781f" stroke-width="1.4" marker-end="url(#in-ow-dms)"></line>
          <rect x="200" y="42" width="150" height="34" rx="6" fill="none" stroke="#c9781f" stroke-dasharray="4 3"></rect>
          <text x="275" y="63" text-anchor="middle" font-size="11.5" fill="#c9781f">自行決定重連</text>
          <line x1="275" y1="166" x2="275" y2="212" stroke="#c9781f" stroke-width="1.4" marker-end="url(#in-ow-dms)"></line>
          <rect x="182" y="212" width="186" height="40" rx="6" fill="none" stroke="#cf4a3e"></rect>
          <text x="275" y="237" text-anchor="middle" font-size="12" fill="#cf4a3e">時機與規範對不上</text>

          <rect x="400" y="34" width="150" height="40" rx="6" fill="none" stroke="currentColor" stroke-opacity=".45"></rect>
          <text x="475" y="59" text-anchor="middle" font-size="12.5" fill="currentColor">手機 (MD)</text>
          <line x1="475" y1="74" x2="475" y2="112" stroke="currentColor" stroke-width="1.4" marker-end="url(#in-ow-ink)"></line>
          <text x="484" y="97" font-size="11" fill="currentColor" opacity=".75">WPP 事件</text>
          <rect x="386" y="112" width="136" height="54" rx="6" fill="#1a8b86" fill-opacity=".12" stroke="#1a8b86"></rect>
          <text x="454" y="133" text-anchor="middle" font-size="12.5" font-weight="600" fill="#1a8b86">SmartProjection</text>
          <text x="454" y="150" text-anchor="middle" font-size="11" fill="#1a8b86">判斷該不該重連</text>
          <line x1="522" y1="139" x2="606" y2="139" stroke="#2e8b57" stroke-width="1.6" marker-end="url(#in-ow-ok)"></line>
          <text x="564" y="131" text-anchor="middle" font-size="10" fill="#2e8b57">request…()</text>
          <rect x="612" y="112" width="132" height="54" rx="6" fill="#c9781f" fill-opacity=".14" stroke="#c9781f"></rect>
          <text x="678" y="133" text-anchor="middle" font-size="12.5" font-weight="600" fill="#c9781f">DMS</text>
          <text x="678" y="150" text-anchor="middle" font-size="11" fill="#c9781f">只負責執行</text>
          <line x1="678" y1="166" x2="678" y2="212" stroke="#2e8b57" stroke-width="1.4" marker-end="url(#in-ow-ok)"></line>
          <rect x="570" y="212" width="176" height="40" rx="6" fill="none" stroke="#2e8b57"></rect>
          <text x="658" y="237" text-anchor="middle" font-size="12" fill="#2e8b57">時機由協定事件決定</text>
          <text x="400" y="288" font-size="11.5" fill="currentColor" opacity=".6">差別只有一條線:決策留在 SP,DMS 不再自己猜。</text>
        </svg>
        <figcaption>左:WPP 事件送不到做決定的那一層,能不能過測試變成機率問題。右:DMS 收到 <code>requestWirelessAaAutoReconnect()</code> 才動作。</figcaption>
      </figure>

      <h4>WPC55 — 該連卻沒連(逾時 1100ms)</h4>
      <figure class="issue-figure">
        <svg viewBox="0 0 700 300" role="img" aria-label="WPC55 流程:手機 onReadyForProjection 後 SP 設定 wifi_AA capability,但沒有人讓 DMS 發起投影,1100 毫秒後手機判定失敗">
          <defs>
            <marker id="in-c1-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"></path></marker>
            <marker id="in-c1-fail" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#cf4a3e"></path></marker>
          </defs>
          <rect x="20" y="8" width="150" height="28" rx="5" fill="none" stroke="currentColor" stroke-opacity=".4"></rect>
          <text x="95" y="27" text-anchor="middle" font-size="12" fill="currentColor">手機 (MD)</text>
          <rect x="275" y="8" width="150" height="28" rx="5" fill="#1a8b86" fill-opacity=".12" stroke="#1a8b86"></rect>
          <text x="350" y="27" text-anchor="middle" font-size="12" fill="#1a8b86">SmartProjection</text>
          <rect x="530" y="8" width="150" height="28" rx="5" fill="#c9781f" fill-opacity=".14" stroke="#c9781f"></rect>
          <text x="605" y="27" text-anchor="middle" font-size="12" fill="#c9781f">DMS</text>
          <line x1="95" y1="40" x2="95" y2="280" stroke="currentColor" stroke-opacity=".25" stroke-dasharray="3 4"></line>
          <line x1="350" y1="40" x2="350" y2="280" stroke="#1a8b86" stroke-opacity=".4" stroke-dasharray="3 4"></line>
          <line x1="605" y1="40" x2="605" y2="280" stroke="#c9781f" stroke-opacity=".4" stroke-dasharray="3 4"></line>
          <text x="95" y="72" text-anchor="middle" font-size="11" fill="currentColor" opacity=".8">onReadyForProjection</text>
          <line x1="95" y1="80" x2="344" y2="80" stroke="currentColor" stroke-width="1.4" marker-end="url(#in-c1-ink)"></line>
          <text x="478" y="112" text-anchor="middle" font-size="11" fill="#1a8b86">setCapability(wifi_AA)</text>
          <line x1="350" y1="120" x2="599" y2="120" stroke="#1a8b86" stroke-width="1.4" stroke-dasharray="5 4" marker-end="url(#in-c1-ink)"></line>
          <text x="478" y="136" text-anchor="middle" font-size="10.5" fill="currentColor" opacity=".6">經 CMS — capability 已存在,不發 broadcast</text>
          <rect x="474" y="150" width="206" height="44" rx="5" fill="#c9781f" fill-opacity=".12" stroke="#c9781f" stroke-dasharray="4 3"></rect>
          <text x="577" y="168" text-anchor="middle" font-size="11" fill="#c9781f">lastMode 不是 projection</text>
          <text x="577" y="184" text-anchor="middle" font-size="11" fill="#c9781f">→ DMS 不動作</text>
          <text x="222" y="212" text-anchor="middle" font-size="11" fill="#cf4a3e">HUIG 要求:1100ms 內 StartProjection</text>
          <line x1="344" y1="222" x2="101" y2="222" stroke="#cf4a3e" stroke-width="1.4" stroke-dasharray="6 5"></line>
          <text x="222" y="238" text-anchor="middle" font-size="10.5" fill="#cf4a3e" opacity=".85">這條訊息從未送出</text>
          <line x1="95" y1="256" x2="95" y2="272" stroke="#cf4a3e" stroke-width="1.4" marker-end="url(#in-c1-fail)"></line>
          <text x="110" y="270" font-size="11" fill="#cf4a3e">handleOnClientLost → FAIL</text>
        </svg>
        <figcaption>為什麼會偶爾過:DMS 若剛好處在「上次異常斷線、正在重試」的狀態,重連會比 <code>onReadyForProjection</code> 早到,測試就過了;順序反過來就失敗。這是競態,不是環境問題。</figcaption>
      </figure>

      <h4>WPC20 — 不該連卻連了(ALREADY_STARTED)</h4>
      <figure class="issue-figure">
        <svg viewBox="0 0 700 300" role="img" aria-label="WPC20 流程:手機回報請使用者查看手機,DMS 仍自行重連,導致手機後續的 WifiStartRequest 被回覆 already started 而失敗">
          <defs>
            <marker id="in-c2-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"></path></marker>
            <marker id="in-c2-dms" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#c9781f"></path></marker>
            <marker id="in-c2-fail" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#cf4a3e"></path></marker>
          </defs>
          <rect x="20" y="8" width="150" height="28" rx="5" fill="none" stroke="currentColor" stroke-opacity=".4"></rect>
          <text x="95" y="27" text-anchor="middle" font-size="12" fill="currentColor">手機 (MD)</text>
          <rect x="275" y="8" width="150" height="28" rx="5" fill="#1a8b86" fill-opacity=".12" stroke="#1a8b86"></rect>
          <text x="350" y="27" text-anchor="middle" font-size="12" fill="#1a8b86">SmartProjection</text>
          <rect x="530" y="8" width="150" height="28" rx="5" fill="#c9781f" fill-opacity=".14" stroke="#c9781f"></rect>
          <text x="605" y="27" text-anchor="middle" font-size="12" fill="#c9781f">DMS</text>
          <line x1="95" y1="40" x2="95" y2="280" stroke="currentColor" stroke-opacity=".25" stroke-dasharray="3 4"></line>
          <line x1="350" y1="40" x2="350" y2="280" stroke="#1a8b86" stroke-opacity=".4" stroke-dasharray="3 4"></line>
          <line x1="605" y1="40" x2="605" y2="280" stroke="#c9781f" stroke-opacity=".4" stroke-dasharray="3 4"></line>
          <text x="222" y="62" text-anchor="middle" font-size="11" fill="currentColor" opacity=".8">RFCOMM connected → WiFi AP 就緒</text>
          <line x1="95" y1="70" x2="344" y2="70" stroke="currentColor" stroke-width="1.4" marker-end="url(#in-c2-ink)"></line>
          <text x="222" y="98" text-anchor="middle" font-size="11" fill="currentColor" opacity=".8">INSTRUCT_USER_TO_CHECK_THE_PHONE</text>
          <line x1="95" y1="106" x2="344" y2="106" stroke="currentColor" stroke-width="1.4" marker-end="url(#in-c2-ink)"></line>
          <text x="222" y="122" text-anchor="middle" font-size="10.5" fill="#1a8b86">規範:此時車機不得重連</text>
          <text x="478" y="150" text-anchor="middle" font-size="11" fill="#c9781f">autoConnectAndroidAuto</text>
          <line x1="599" y1="158" x2="356" y2="158" stroke="#c9781f" stroke-width="1.6" marker-end="url(#in-c2-dms)"></line>
          <text x="478" y="174" text-anchor="middle" font-size="10.5" fill="#c9781f">DMS 自行發起,約 3 秒後</text>
          <text x="222" y="204" text-anchor="middle" font-size="11" fill="currentColor" opacity=".8">WifiStartRequest</text>
          <line x1="95" y1="212" x2="344" y2="212" stroke="currentColor" stroke-width="1.4" marker-end="url(#in-c2-ink)"></line>
          <text x="222" y="242" text-anchor="middle" font-size="11" fill="#cf4a3e">STATUS_PROJECTION_ALREADY_STARTED</text>
          <line x1="344" y1="250" x2="101" y2="250" stroke="#cf4a3e" stroke-width="1.6" marker-end="url(#in-c2-fail)"></line>
          <text x="222" y="270" text-anchor="middle" font-size="11" fill="#cf4a3e">投影已被車機搶先開啟 → FAIL</text>
        </svg>
        <figcaption>這張票有兩層根因。第一層是 CMS 開 WiFi AP 要 12 秒 —— <code>waitWlanDrvStateStarted()</code> 在等 Linux <code>/dev/wlan</code>,但改用 NXP HAL 後那個節點不會出現,每次白等 10 秒 timeout;該層已修正併入(PR #30 / build #668)。修完後仍 NG,剩下的才是上圖這個共通根因。</figcaption>
      </figure>

      <h4>WPC131 — 不該連卻連了(AUTO_LAUNCH)</h4>
      <figure class="issue-figure">
        <svg viewBox="0 0 700 250" role="img" aria-label="WPC131 流程:手機送出 ByeBye 由使用者主動中斷,SP 通知 DMS 錯誤碼後,DMS 約兩秒後仍重新發起連線而失敗">
          <defs>
            <marker id="in-c3-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"></path></marker>
            <marker id="in-c3-dms" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#c9781f"></path></marker>
          </defs>
          <rect x="20" y="8" width="150" height="28" rx="5" fill="none" stroke="currentColor" stroke-opacity=".4"></rect>
          <text x="95" y="27" text-anchor="middle" font-size="12" fill="currentColor">手機 (MD)</text>
          <rect x="275" y="8" width="150" height="28" rx="5" fill="#1a8b86" fill-opacity=".12" stroke="#1a8b86"></rect>
          <text x="350" y="27" text-anchor="middle" font-size="12" fill="#1a8b86">SmartProjection</text>
          <rect x="530" y="8" width="150" height="28" rx="5" fill="#c9781f" fill-opacity=".14" stroke="#c9781f"></rect>
          <text x="605" y="27" text-anchor="middle" font-size="12" fill="#c9781f">DMS</text>
          <line x1="95" y1="40" x2="95" y2="230" stroke="currentColor" stroke-opacity=".25" stroke-dasharray="3 4"></line>
          <line x1="350" y1="40" x2="350" y2="230" stroke="#1a8b86" stroke-opacity=".4" stroke-dasharray="3 4"></line>
          <line x1="605" y1="40" x2="605" y2="230" stroke="#c9781f" stroke-opacity=".4" stroke-dasharray="3 4"></line>
          <text x="222" y="66" text-anchor="middle" font-size="11" fill="currentColor" opacity=".8">ByeByeRequest — 使用者主動中斷</text>
          <line x1="95" y1="74" x2="344" y2="74" stroke="currentColor" stroke-width="1.4" marker-end="url(#in-c3-ink)"></line>
          <text x="478" y="106" text-anchor="middle" font-size="11" fill="#1a8b86">ERROR_USER_SELECT_DISCONNECT</text>
          <line x1="350" y1="114" x2="599" y2="114" stroke="#1a8b86" stroke-width="1.4" marker-end="url(#in-c3-ink)"></line>
          <text x="478" y="130" text-anchor="middle" font-size="10.5" fill="#1a8b86">規範:收到此碼不得再送 AUTO_LAUNCH</text>
          <text x="478" y="162" text-anchor="middle" font-size="11" fill="#c9781f">listenForWirelessDevice</text>
          <line x1="599" y1="170" x2="356" y2="170" stroke="#c9781f" stroke-width="1.6" marker-end="url(#in-c3-dms)"></line>
          <text x="478" y="186" text-anchor="middle" font-size="10.5" fill="#c9781f">約 2 秒後仍重連</text>
          <rect x="150" y="196" width="400" height="32" rx="5" fill="#cf4a3e" fill-opacity=".12" stroke="#cf4a3e"></rect>
          <text x="350" y="217" text-anchor="middle" font-size="11.5" fill="#cf4a3e">車機在使用者說「不要」之後又自己連回去 → FAIL</text>
        </svg>
        <figcaption>9/14 的聯調 log 顯示這條路徑仍未生效 —— DMS 確實收到了 <code>ERROR_USER_SELECT_DISCONNECT</code>,但還是重連了;WPC20 的抑制分支在 9/11 的 log 裡同樣沒擋住。</figcaption>
      </figure>

      <h4>影響範圍</h4>
      <p>需要車機主動發起(目前不會連):</p>
      <div class="issue-chips">
        <span class="issue-chip start">WPC52</span><span class="issue-chip start">WPC55</span><span class="issue-chip start">WPC62</span><span class="issue-chip start">WPC67</span><span class="issue-chip start">WPC102</span><span class="issue-chip start">WPC107</span><span class="issue-chip start">WPC108</span><span class="issue-chip start">WPC109</span><span class="issue-chip start">WPC110</span><span class="issue-chip start">WPC133</span>
      </div>
      <p>必須不重連(目前會連):</p>
      <div class="issue-chips">
        <span class="issue-chip stop">WPC20</span><span class="issue-chip stop">WPC131</span>
      </div>

      <h4>方案與風險</h4>
      <p>已協議的做法(9/3):新增 <code>IDeviceManagerService.requestWirelessAaAutoReconnect(deviceId)</code>,由 SP 判斷 WPC55／WPC52 的重連條件主動呼叫;DMS 收到 <code>ERROR_USER_SELECT_DISCONNECT</code>、<code>…INSTRUCT_USER_TO_CHECK_THE_PHONE</code> 時不自行重連。</p>
      <ul>
        <li><b>error code 跨 jar 對齊</b>:DMS 端收到 <code>errorCode = [19]</code>,而新的 enum 是手動補在 jar 最後一個位置。兩邊 ordinal 只要不一致,比對就永遠不成立,症狀跟「沒改到」完全一樣。建議改傳字串或明確常數,不要依賴 enum 順序。</li>
        <li><b>黑名單 vs 白名單</b>:逐一列舉「哪些 code 不重連」,每出一個新 case 就要再補一次。既然已有 <code>requestWirelessAaAutoReconnect()</code>,把 DMS 預設改成 WPP 流程中一律不自動重連,12 個 case 一次收斂。</li>
      </ul>
    `,
  },
];

// --- Watchlist ↔ Bug list cross-check --------------------------------------------
// Two Jira filters that deliberately stay apart: the watchlist holds the STLA /
// customer-facing tickets we own, the Bug list holds ThunderSoft's. The question is
// always "has someone already raised this on the other side?", so the two are matched
// by text rather than merged.
//
// The matching runs here, in the browser, on every page load — it is never baked into
// dashboard_data.json. That costs nothing (a few thousand comparisons) and means the
// result can never disagree with the Bug list shown two tabs away.
const CMP_STOPWORDS = new Set([
  'the', 'and', 'for', 'with', 'not', 'are', 'was', 'were', 'but', 'from', 'that', 'this',
  'when', 'then', 'than', 'after', 'before', 'during', 'into', 'onto', 'over', 'under',
  'all', 'any', 'can', 'cannot', 'does', 'did', 'has', 'have', 'had', 'will', 'shall',
  'should', 'would', 'its', 'it', 'is', 'be', 'been', 'being', 'on', 'in', 'at', 'to',
  'of', 'by', 'as', 'or', 'if', 'no', 'an', 'a', 'some', 'via', 'using', 'used', 'use',
  'issue', 'issues', 'bug', 'problem', 'fail', 'fails', 'failed', 'failure', 'error',
  'test', 'testing', 'case', 'build', 'version', 'device', 'phone', 'user', 'system',
  // Build channel, environment, platform and severity tags. These have to be listed
  // rather than left to IDF: a tag like "daily" appears in only a handful of summaries,
  // so IDF rates it as highly distinctive and it drags together two tickets whose only
  // thing in common is which build they were found on.
  'daily', 'release', 'eng', 'nightly', 'bench', 'vehicle', 'ivi', 'unit',
  'asw', 'nr1l', 'nr1lt', 'gen1', 'hdcc', 'atl', 'qc6', 'r1l', 'core', 'cpaa', 'teq',
  'highest', 'high', 'medium', 'low', 'serious', 'major', 'minor', 'critical', 'moderate',
]);

// Splits a summary into comparable terms. Latin words come out as words; CJK runs come
// out as character bigrams, so a Chinese summary can still match a Chinese one. Pure
// noise — TEQ ids, version strings, the （5/5） reproducibility marker — is dropped
// before tokenising; everything else is left in and allowed to earn (or lose) its
// weight through IDF below.
function cmpTokens(summary) {
  let s = ' ' + String(summary || '').toLowerCase() + ' ';
  s = s.replace(/teq\d+/g, ' ')
       .replace(/\basw-?r\d\b/g, ' ')            // ASW-R1 / ASWR2
       .replace(/\br1l-?r?\b/g, ' ')
       .replace(/\bpi\d(\.\d+)?\b/g, ' ')        // PI6.3
       .replace(/\d+\.\d+[\d.]*/g, ' ')          // 00.05.03.01
       .replace(/[（(]\s*\d+\s*\/\s*\d+\s*[)）]/g, ' ')  // (5/5)
       .replace(/\b\d+%/g, ' ');
  const out = new Set();
  // Latin / alphanumeric words
  (s.match(/[a-z][a-z0-9_-]{1,}/g) || []).forEach(w => {
    if (w.length < 2 || CMP_STOPWORDS.has(w)) return;
    out.add(w);
  });
  // CJK bigrams
  (s.match(/[一-鿿]{2,}/g) || []).forEach(run => {
    for (let i = 0; i + 1 < run.length; i++) out.add(run.slice(i, i + 2));
  });
  return out;
}

// Inverse document frequency over both lists at once. This is what makes the ritual
// prefixes harmless: "asw", "r1l", "core", "carplay" appear in most summaries and end
// up weighing almost nothing, while "ringtone" or "antitheft" weigh a lot — without
// anybody maintaining a list of words to ignore.
function cmpBuildIdf(docs) {
  const df = new Map();
  docs.forEach(set => set.forEach(tok => df.set(tok, (df.get(tok) || 0) + 1)));
  const n = docs.length || 1;
  const idf = new Map();
  df.forEach((count, tok) => idf.set(tok, Math.log((n + 1) / (count + 0.5))));
  return idf;
}

function cmpWeight(set, idf) {
  let sum = 0;
  set.forEach(tok => { const w = idf.get(tok) || 0; sum += w * w; });
  return Math.sqrt(sum);
}

// Cosine similarity over IDF-weighted terms, nudged up when both sides were classified
// into the same feature / sub-feature. The nudge is small on purpose: it should break
// a tie between two equally wordy matches, never manufacture one.
function cmpScore(a, b, idf, normA, normB) {
  let dot = 0;
  const shared = [];
  const [small, large] = a.tokens.size <= b.tokens.size ? [a.tokens, b.tokens] : [b.tokens, a.tokens];
  small.forEach(tok => {
    if (!large.has(tok)) return;
    const w = idf.get(tok) || 0;
    dot += w * w;
    if (w > 0) shared.push({ tok, w });
  });
  let score = (normA && normB) ? dot / (normA * normB) : 0;
  // One rare word in common is a coincidence, not a match — and on a short summary the
  // cosine of that single word can be high. Two independent terms have to line up
  // before the score is taken at face value.
  if (shared.length < 2) score *= 0.5;
  const sameFeature = a.feature && a.feature === b.feature && a.feature !== 'Other';
  const sameSub = a.subFeature && a.subFeature === b.subFeature && a.subFeature !== '未分類';
  if (sameFeature) score += 0.06;
  if (sameSub) score += 0.06;
  shared.sort((x, y) => y.w - x.w);
  return {
    score: Math.max(0, Math.min(1, score)),
    sameFeature,
    sameSub,
    shared: shared.slice(0, 6).map(x => x.tok),
  };
}

let COMPARE_CACHE = null;

// Built once per page load and reused while the thresholds are being played with.
function compareResults() {
  if (COMPARE_CACHE) return COMPARE_CACHE;
  const watch = WATCH.map(w => Object.assign({}, w, { tokens: cmpTokens(w.summary) }));
  const bugs = BUGS.map(b => Object.assign({}, b, { tokens: cmpTokens(b.summary) }));
  const idf = cmpBuildIdf(watch.map(x => x.tokens).concat(bugs.map(x => x.tokens)));
  const bugNorms = bugs.map(b => cmpWeight(b.tokens, idf));
  COMPARE_CACHE = watch.map(w => {
    const normW = cmpWeight(w.tokens, idf);
    const matches = [];
    bugs.forEach((b, i) => {
      const r = cmpScore(w, b, idf, normW, bugNorms[i]);
      if (r.score > 0.08) matches.push(Object.assign({ bug: b }, r));
    });
    matches.sort((x, y) => y.score - x.score);
    // A ticket that is already blocked by another work item has been triaged by a
    // person: the counterpart exists and somebody is on it, so guessing at it again
    // only adds noise. The matches are held back rather than discarded — computing them
    // costs nothing and the toggle can reveal them.
    //
    // Only "is blocked by" counts. "relates to" is the loose end of the scale — one of
    // these tickets relates to seven others — and treating it as settled would silence
    // most of the list for no good reason. Those links are still shown as context; they
    // just don't stop the comparison.
    const links = w.links || [];
    const blockedBy = links.filter(l => /blocked by/i.test(l.rel || ''));
    return { watch: w, matches, links, blockedBy, linked: blockedBy.length > 0 };
  });
  return COMPARE_CACHE;
}

function cmpStatusBadge(rec) {
  if (rec.done) return `<span class="badge done">${esc(rec.status)}</span>`;
  if (rec.statusCategory === 'indeterminate') return `<span class="badge progress">${esc(rec.status)}</span>`;
  return `<span class="badge todo">${esc(rec.status)}</span>`;
}

// --- Suggesting a SWE3 for a SWE2 that has none ----------------------------------
// The Traceability tab knows which SWE2 tickets Jira has never linked to a SWE3. This
// searches the SWE3 pool for the ones whose title is closest, so the gap can be closed
// by confirming a candidate rather than by hunting through Jira.
//
// Scale is why this is not the Compare tab's loop: ~1000 gaps against ~2200 candidates
// is two million pairs. An inverted index turns that into "only score the candidates
// that share a distinctive word", which is a few hundred each.
const SWE3_POOL = RAW.swe3 || [];

// On top of the shared noise list: the lane and process tags that every SWE3 title
// carries ("CP【SWE3】-【System】-…-【External】"). They are in the pool's whole NR1LT
// half, which is distinctive enough for IDF to reward — and meaningless to match on.
const SWE3_EXTRA_STOP = new Set(['swe1', 'swe2', 'swe3', 'swe5', 'impl', 'demo',
                                 'external', 'internal', 'mgt', 'part']);

function s3Tokens(text) {
  const out = cmpTokens(String(text || '').replace(/【|】/g, ' '));
  SWE3_EXTRA_STOP.forEach(w => out.delete(w));
  return out;
}

let SWE3_INDEX = null;
function swe3Index() {
  if (SWE3_INDEX) return SWE3_INDEX;
  const docs = SWE3_POOL.map(x => s3Tokens(x.t));
  const df = new Map();
  docs.forEach(set => set.forEach(tok => df.set(tok, (df.get(tok) || 0) + 1)));
  const n = docs.length || 1;
  const idf = new Map();
  df.forEach((count, tok) => idf.set(tok, Math.log((n + 1) / (count + 0.5))));
  // A token held by a fifth of the pool makes every candidate a candidate, and carries
  // almost no weight anyway — leaving it out of the postings is what keeps this fast.
  const maxDf = Math.max(20, Math.floor(n * 0.2));
  const postings = new Map();
  docs.forEach((set, i) => set.forEach(tok => {
    if ((df.get(tok) || 0) > maxDf) return;
    let list = postings.get(tok);
    if (!list) { list = []; postings.set(tok, list); }
    list.push(i);
  }));
  SWE3_INDEX = { docs, idf, postings, norms: docs.map(set => cmpWeight(set, idf)) };
  return SWE3_INDEX;
}

const SWE3_SUGGEST_CACHE = new Map();

// Returns every candidate worth showing, best first. The caller decides how many of
// them and above what score — so moving the threshold never re-runs the search.
function swe3Suggestions(x) {
  if (SWE3_SUGGEST_CACHE.has(x.k)) return SWE3_SUGGEST_CACHE.get(x.k);
  const out = [];
  if (SWE3_POOL.length) {
    const { docs, idf, postings, norms } = swe3Index();
    const q = s3Tokens(x.t);
    const normQ = cmpWeight(q, idf);
    if (normQ) {
      const dots = new Map();   // candidate index -> [dot, sharedCount]
      q.forEach(tok => {
        const list = postings.get(tok);
        if (!list) return;
        const w = (idf.get(tok) || 0) ** 2;
        list.forEach(i => {
          const cur = dots.get(i);
          if (cur) { cur[0] += w; cur[1]++; } else dots.set(i, [w, 1]);
        });
      });
      dots.forEach(([dot, shared], i) => {
        if (!norms[i]) return;
        let score = dot / (normQ * norms[i]);
        // Same rule as the Compare tab: one word in common is a coincidence.
        if (shared < 2) score *= 0.5;
        if (score < 0.1) return;
        out.push({ i, score });
      });
      out.sort((a, b) => b.score - a.score);
      out.length = Math.min(out.length, 12);
      // Shared terms are only needed for the handful actually shown.
      out.forEach(m => {
        const cand = SWE3_POOL[m.i];
        const terms = [...q].filter(tk => docs[m.i].has(tk))
          .sort((a, b) => (idf.get(b) || 0) - (idf.get(a) || 0)).slice(0, 4);
        m.cand = cand;
        m.terms = terms;
      });
    }
  }
  SWE3_SUGGEST_CACHE.set(x.k, out);
  return out;
}

function swe3SuggestHtml(x, thr, top) {
  // The threshold select's "off" entry is 0, and it means hide them — not "show
  // everything", which is what a bare `score >= 0` would have done.
  if (!(thr > 0)) return '';
  const all = swe3Suggestions(x);
  const hits = all.filter(m => m.score >= thr).slice(0, top);
  if (!hits.length) return '';
  return `<details class="s3-sug">
    <summary>${esc(t('trace_sug_summary', hits.length))}</summary>
    <div class="s3-sug-body">
      ${hits.map(m => `
        <div class="s3-sug-row">
          <span class="s3-score">${Math.round(m.score * 100)}%</span>
          <div class="trace-meter s3-meter"><div style="width:${Math.round(m.score * 100)}%"></div></div>
          <a class="trace-key" href="${ticketUrl(m.cand.k)}" target="_blank" rel="noopener noreferrer">${esc(m.cand.k)}</a>
          <span class="st ${m.cand.c}">${esc(m.cand.st)}</span>
          <span class="s3-title">${esc(m.cand.t)}</span>
          <span class="s3-terms">${m.terms.map(tk => `<span class="cmp-term">${esc(tk)}</span>`).join('')}</span>
        </div>`).join('')}
    </div>
  </details>`;
}

function renderComparePanel() {
  const panel = document.getElementById('panel-Compare');
  if (!panel) return;
  if (!WATCH.length) {
    panel.innerHTML = `<section class="card"><h2>${esc(t('cmp_heading'))}</h2>` +
                      `<div class="empty-state">${esc(t('cmp_missing'))}</div></section>`;
    return;
  }
  const results = compareResults();
  panel.innerHTML = `
    <section class="card">
      <h2>${esc(t('cmp_heading'))}</h2>
      <p class="caption">${esc(t('cmp_caption', WATCH.length, BUGS.length))}</p>
      <div class="stat-row" id="cmpTiles"></div>
      <div class="filters">
        <label class="chk">${esc(t('cmp_threshold_label'))}
          <select id="cmpThreshold">
            ${[10, 15, 20, 25, 30, 40, 50].map(v => `<option value="${v}"${v === 20 ? ' selected' : ''}>${v}%</option>`).join('')}
          </select>
        </label>
        <label class="chk">${esc(t('cmp_topn_label'))}
          <select id="cmpTopN">
            ${[3, 5, 10].map(v => `<option value="${v}"${v === 5 ? ' selected' : ''}>${esc(t('cmp_topn_value', v))}</option>`).join('')}
          </select>
        </label>
        <label class="chk"><input type="checkbox" id="cmpUnmatchedOnly">${esc(t('cmp_only_unmatched'))}</label>
        <label class="chk"><input type="checkbox" id="cmpLinkedMatches">${esc(t('cmp_show_linked_matches'))}</label>
        <button type="button" class="btn small" id="cmpCopyBtn">${esc(t('cmp_export'))}</button>
      </div>
    </section>
    <div id="cmpList"></div>
  `;

  const thrSel = document.getElementById('cmpThreshold');
  const topSel = document.getElementById('cmpTopN');
  const unmatchedOnly = document.getElementById('cmpUnmatchedOnly');
  const linkedMatches = document.getElementById('cmpLinkedMatches');
  const listEl = document.getElementById('cmpList');
  const tilesEl = document.getElementById('cmpTiles');

  function visible() {
    const thr = Number(thrSel.value) / 100;
    const top = Number(topSel.value);
    return results.map(r => ({
      watch: r.watch,
      links: r.links,
      blockedBy: r.blockedBy,
      linked: r.linked,
      // Matches are hidden, not discarded, for a ticket that is already linked.
      showMatches: !r.linked || linkedMatches.checked,
      matches: r.matches.filter(m => m.score >= thr).slice(0, top),
    }));
  }

  // Jira's issuelinks payload carries only key/status/summary for the other end, so the
  // assignee comes from whichever export already holds that ticket. A key we do not
  // export says so rather than showing a blank that reads as "nobody".
  function cmpAssigneeOf(key) {
    const hit = BUGS.find(x => x.key === key) || WATCH.find(x => x.key === key)
             || (RAW.tickets || []).find(x => x.key === key);
    return hit && hit.assignee ? hit.assignee : null;
  }

  function linksTable(links) {
    // "is blocked by" first — it is the one that decides whether this ticket still
    // needs looking at, so it should not be buried under five "relates to" rows.
    const ordered = links.slice().sort((a, b) =>
      (/blocked by/i.test(b.rel || '') ? 1 : 0) - (/blocked by/i.test(a.rel || '') ? 1 : 0));
    return `
      <h3 class="cmp-sub">${esc(t('cmp_linked_heading'))}</h3>
      <div class="table-wrap">
        <table>
          <thead><tr>
            <th style="width:130px;">${esc(t('cmp_th_rel'))}</th>
            <th>Key</th><th>${esc(t('th_status'))}</th><th>${esc(t('th_assignee'))}</th>
            <th>${esc(t('th_summary'))}</th>
          </tr></thead>
          <tbody>
            ${ordered.map(l => `
              <tr>
                <td class="cmp-rel${/blocked by/i.test(l.rel || '') ? ' blocking' : ''}">${esc(l.rel)}</td>
                <td class="key"><a href="${ticketUrl(l.key)}" target="_blank" rel="noopener noreferrer">${esc(l.key)}</a></td>
                <td>${l.status ? `<span class="badge ${/done|non-issue|closed/i.test(l.status) ? 'done' : 'progress'}">${esc(l.status)}</span>` : '—'}</td>
                <td>${cmpAssigneeOf(l.key)
                      ? esc(cmpAssigneeOf(l.key))
                      : `<span class="muted-cell">${esc(t('cmp_assignee_unknown'))}</span>`}</td>
                <td>${esc(l.summary)}</td>
              </tr>`).join('')}
          </tbody>
        </table>
      </div>`;
  }

  function draw() {
    const rows = visible();
    const linkedCount = rows.filter(r => r.linked).length;
    const matched = rows.filter(r => !r.linked && r.matches.length).length;
    const todo = rows.length - linkedCount - matched;
    const thrPct = Number(thrSel.value);
    tilesEl.innerHTML = [
      { label: t('cmp_tile_watch'), value: rows.length, sub: '' },
      { label: t('cmp_tile_linked'), value: linkedCount, sub: t('cmp_tile_sub_linked') },
      { label: t('cmp_tile_matched'), value: matched, sub: t('cmp_tile_sub_threshold', thrPct) },
      { label: t('cmp_tile_unmatched'), value: todo, sub: t('cmp_tile_sub_todo') },
    ].map(x => `<div class="stat-tile"><div class="label">${esc(x.label)}</div>` +
               `<div class="value">${x.value}</div>` +
               (x.sub ? `<div class="sub">${esc(x.sub)}</div>` : '') + `</div>`).join('');

    const shown = unmatchedOnly.checked ? rows.filter(r => !r.linked && !r.matches.length) : rows;
    const cardHtml = r => {
      const w = r.watch;
      // Links are worth seeing even when they don't suppress the comparison — a
      // "relates to" is the context you need to judge whether a match is new.
      const linksHtml = r.links.length ? linksTable(r.links) : '';
      const matchesHtml = !r.showMatches ? '' : (r.matches.length ? `
        <details class="cmp-matches">
        <summary>${esc(t('cmp_show_matches', r.matches.length))}</summary>
        <div class="table-wrap">
          <table>
            <thead><tr>
              <th style="width:120px;">${esc(t('cmp_th_score'))}</th>
              <th>Key</th><th>${esc(t('th_status'))}</th><th>${esc(t('th_assignee'))}</th>
              <th>${esc(t('th_summary'))}</th><th>${esc(t('cmp_th_why'))}</th>
            </tr></thead>
            <tbody>
              ${r.matches.map(m => `
                <tr>
                  <td>
                    <div style="display:flex; align-items:center; gap:8px;">
                      <div class="trace-meter"><div style="width:${Math.round(m.score * 100)}%"></div></div>
                      <span style="font-variant-numeric:tabular-nums;">${Math.round(m.score * 100)}%</span>
                    </div>
                  </td>
                  <td class="key"><a href="${ticketUrl(m.bug.key)}" target="_blank" rel="noopener noreferrer">${esc(m.bug.key)}</a>${bugRiskBadge(m.bug.key)}</td>
                  <td>${cmpStatusBadge(m.bug)}</td>
                  <td>${esc(m.bug.assignee)}</td>
                  <td>${esc(m.bug.summary)}</td>
                  <td class="cmp-why">
                    ${m.sameFeature ? `<span class="cmp-tag">${esc(t('cmp_same_feature'))}</span>` : ''}
                    ${m.sameSub ? `<span class="cmp-tag">${esc(t('cmp_same_subfeature'))}</span>` : ''}
                    ${m.shared.map(tk => `<span class="cmp-term">${esc(tk)}</span>`).join('')}
                  </td>
                </tr>`).join('')}
            </tbody>
          </table>
        </div>
        </details>` : `<div class="empty-state">${esc(t('cmp_no_match'))}</div>`);
      const count = r.linked
        ? t('cmp_linked_count', r.blockedBy.length)
        : t('cmp_match_count', r.matches.length);
      return `
        <section class="card cmp-card${r.linked ? ' is-linked' : ''}">
          <div class="cmp-head">
            <a class="trace-key" href="${ticketUrl(w.key)}" target="_blank" rel="noopener noreferrer">${esc(w.key)}</a>
            ${cmpStatusBadge(w)}
            ${r.linked ? `<span class="cmp-linked">${esc(t('cmp_linked_badge'))}</span>` : ''}
            <span class="cmp-feat">${esc(w.feature)}${w.subFeature && w.subFeature !== '未分類' ? ' · ' + esc(w.subFeature) : ''}</span>
            <span class="cmp-count">${esc(count)}</span>
          </div>
          <p class="cmp-sum">${esc(w.summary)}</p>
          ${linksHtml}
          ${matchesHtml}
        </section>`;
    };

    // The watchlist spans two Jira projects and they are read differently — NR1L is the
    // customer-facing board, NR1LT the integration one — so they are kept apart rather
    // than interleaved by whatever order the export happened to come in. Grouping is on
    // the key's own project prefix, so a third project would appear on its own without
    // anyone touching this.
    const groups = [];
    shown.forEach(r => {
      const proj = String(r.watch.key).split('-')[0] || '—';
      const g = groups.find(x => x.proj === proj) || (groups.push({ proj, rows: [] }), groups[groups.length - 1]);
      g.rows.push(r);
    });
    groups.sort((a, b) => a.proj.localeCompare(b.proj));
    listEl.innerHTML = groups.map(g =>
      `<h3 class="cmp-group">${esc(g.proj)}<span class="n">${g.rows.length}</span></h3>` +
      g.rows.map(cardHtml).join('')).join('');
  }

  [thrSel, topSel, unmatchedOnly, linkedMatches].forEach(el => el.addEventListener('change', draw));

  document.getElementById('cmpCopyBtn').addEventListener('click', async () => {
    const rows = visible();
    const text = rows.map(r => {
      const head = `${r.watch.key} [${r.watch.status}] ${r.watch.summary}`;
      const lines = [];
      if (r.linked) {
        lines.push(...r.links.map(l => `  * ${l.rel}: ${l.key} [${l.status}] ${l.summary}`));
      }
      if (r.showMatches) {
        lines.push(...(r.matches.length
          ? r.matches.map(m => `  - ${Math.round(m.score * 100)}%  ${m.bug.key} [${m.bug.status}] ${m.bug.summary}`)
          : ['  - (no match)']));
      }
      return head + '\n' + lines.join('\n');
    }).join('\n\n');
    try {
      await navigator.clipboard.writeText(text);
      const btn = document.getElementById('cmpCopyBtn');
      btn.textContent = t('cmp_exported');
      setTimeout(() => { btn.textContent = t('cmp_export'); }, 1500);
    } catch (e) { /* clipboard blocked (file://, no permission) — nothing to do */ }
  });

  draw();
}

function renderKnowledgePanel() {
  const panel = document.getElementById('panel-Knowledge');
  if (!panel) return;
  panel.innerHTML = `
    <section class="card">
      <h2>${esc(t('issue_notes_heading'))}</h2>
      <p class="caption">${esc(t('issue_notes_caption'))}</p>
      <div id="issueNotes"></div>
    </section>
    <section class="card">
      <h2>${esc(t('audio_guide_heading'))}</h2>
      <p class="caption">${esc(t('audio_guide_caption'))}</p>
      <div class="aguide">${AUDIO_GUIDE_HTML}</div>
    </section>
  `;
  renderIssueNotes();
}

function renderIssueNotes() {
  const el = document.getElementById('issueNotes');
  if (!el) return;
  if (!ISSUE_NOTES.length) {
    el.innerHTML = '<div class="empty-state">' + esc(t('issue_notes_empty')) + '</div>';
    return;
  }
  el.innerHTML = ISSUE_NOTES.map(note => `
    <details class="issue-entry" id="issue-${esc(note.id)}">
      <summary>${esc(note.title)}<span class="issue-date">${esc(note.date)}</span></summary>
      <div class="issue-body">
        <div class="issue-tickets">${(note.tickets || []).map(tk =>
          `<a href="${ticketUrl(tk.key)}" target="_blank" rel="noopener noreferrer">${esc(tk.key)}${tk.note ? ` <span>${esc(tk.note)}</span>` : ''}</a>`).join('')}</div>
        ${note.html}
      </div>
    </details>
  `).join('');
}

// --- Drag-to-reorder for the Stats cards ---------------------------------------
// The order is a personal preference, so it lives in this viewer's own browser
// rather than in the repo: no token needed, and one person rearranging their view
// doesn't move everyone else's cards. Cards are identified by a stable data-card
// key, so a card added in a later release still appears (at its default position)
// instead of vanishing for people with a saved order.
const STATS_ORDER_KEY = 'cpaaStatsCardOrder';

function loadStatsOrder() {
  try {
    const raw = JSON.parse(localStorage.getItem(STATS_ORDER_KEY));
    return Array.isArray(raw) ? raw.filter(k => typeof k === 'string') : [];
  } catch (e) { return []; }
}

function saveStatsOrder(order) {
  try { localStorage.setItem(STATS_ORDER_KEY, JSON.stringify(order)); } catch (e) { /* private mode */ }
}

function currentStatsOrder() {
  return [...document.querySelectorAll('#panel-Stats section.card[data-card]')].map(c => c.dataset.card);
}

function applyStatsOrder() {
  const panel = document.getElementById('panel-Stats');
  const saved = loadStatsOrder();
  if (!saved.length) return;
  const cards = [...panel.querySelectorAll('section.card[data-card]')];
  const rank = key => { const i = saved.indexOf(key); return i === -1 ? Infinity : i; };
  cards
    .map((card, i) => ({ card, i }))
    .sort((a, b) => (rank(a.card.dataset.card) - rank(b.card.dataset.card)) || (a.i - b.i))
    .forEach(({ card }) => panel.appendChild(card));
}

function clearCardDropMarkers() {
  document.querySelectorAll('#panel-Stats section.card').forEach(c => {
    c.classList.remove('drag-over-before', 'drag-over-after');
  });
}

// HTML5 drag and drop, started from the card title only — dragging the whole card
// would swallow clicks on the charts and text selection inside it.
function attachStatsReorder() {
  const panel = document.getElementById('panel-Stats');
  const cards = [...panel.querySelectorAll('section.card[data-card]')];
  let dragged = null;

  cards.forEach(card => {
    const handle = card.querySelector(':scope > h2, :scope h2.drag-title');
    if (!handle) return;
    handle.title = t('cards_reorder_hint');
    handle.addEventListener('mousedown', () => { card.draggable = true; });
    card.addEventListener('dragstart', e => {
      dragged = card;
      card.classList.add('dragging');
      e.dataTransfer.effectAllowed = 'move';
      try { e.dataTransfer.setData('text/plain', card.dataset.card); } catch (err) { /* Safari */ }
    });
    card.addEventListener('dragend', () => {
      card.classList.remove('dragging');
      card.draggable = false;
      clearCardDropMarkers();
      dragged = null;
      saveStatsOrder(currentStatsOrder());
    });
    card.addEventListener('dragover', e => {
      if (!dragged || dragged === card) return;
      e.preventDefault();
      e.dataTransfer.dropEffect = 'move';
      const rect = card.getBoundingClientRect();
      const before = e.clientY < rect.top + rect.height / 2;
      clearCardDropMarkers();
      card.classList.add(before ? 'drag-over-before' : 'drag-over-after');
    });
    card.addEventListener('drop', e => {
      if (!dragged || dragged === card) return;
      e.preventDefault();
      const rect = card.getBoundingClientRect();
      const before = e.clientY < rect.top + rect.height / 2;
      card.parentNode.insertBefore(dragged, before ? card : card.nextSibling);
      clearCardDropMarkers();
      saveStatsOrder(currentStatsOrder());
    });
  });

  const resetBtn = document.getElementById('statsOrderReset');
  if (resetBtn) resetBtn.addEventListener('click', () => {
    saveStatsOrder([]);
    renderStatsPanel();
  });
}

// Which 分類 column sits where. Like the card order this is one viewer's own view
// preference, so it lives in their browser rather than in the repo: no token needed,
// and one person rearranging their columns doesn't move everyone else's. Categories
// are keyed by name, so one added later still appears, at its default position.
const AC_COL_ORDER_KEY = 'cpaaAudioCatColOrder';

function loadAcColOrder() {
  try {
    const raw = JSON.parse(localStorage.getItem(AC_COL_ORDER_KEY));
    return Array.isArray(raw) ? raw.filter(c => typeof c === 'string') : [];
  } catch (e) { return []; }
}

function saveAcColOrder(order) {
  try {
    if (order.length) localStorage.setItem(AC_COL_ORDER_KEY, JSON.stringify(order));
    else localStorage.removeItem(AC_COL_ORDER_KEY);
  } catch (e) { /* private mode */ }
}

function clearAcColMarkers(host) {
  host.querySelectorAll('.ac-block').forEach(x =>
    x.classList.remove('drag-over-before', 'drag-over-after'));
}

// Which team's tickets are showing, '' for all. A view filter, not a saved preference.
let acTeam = '';

// The cross-tab counts the work actually in flight. "Not done" on the Audio tab is a
// wider net — it also holds the statuses below, which are waiting on a build or on
// verification rather than on a person — so those are named and left out.
//
// This is a deny-list on purpose. It used to be an allow-list of the five statuses
// people actually used, and every status outside it silently removed tickets from the
// card: 'Opened' on the NR1LB board, then 'Need info' when NR1LT-6837 moved to it. A
// ticket vanishing from a tracking board is a much worse failure than one extra ticket
// appearing, so an unrecognised status now counts as in flight and is visible.
const AC_PARKED = ['Eng build', 'Ready for test', 'Ready for integration', 'Monitoring'];
const AC_PARKED_SET = new Set(AC_PARKED.map(x => x.toLowerCase()));
// Matched case-insensitively, so a Jira rename to "Eng Build" still parks it.
const acInFlight = r => !AC_PARKED_SET.has(String(r.status || '').trim().toLowerCase());

// Priority, highest first, as one stepped hue — an ordered scale, not categories.
const AC_PRI = [
  { key: 'Highest', v: 'var(--pri-highest)' },
  { key: 'High',    v: 'var(--pri-high)' },
  { key: 'Medium',  v: 'var(--pri-medium)' },
  { key: 'Low',     v: 'var(--pri-low)' },
  { key: 'Lowest',  v: 'var(--pri-lowest)' },
];
function acPriOf(r) {
  const p = (r.priority || '').trim();
  return AC_PRI.some(x => x.key === p) ? p : 'Medium';
}

function renderAudioCatMatrix() {
  const host = document.getElementById('acMatrix');
  const cap = document.getElementById('acCaption');
  if (!host) return;

  // The Audio tab's own not-done set, narrowed to Bugs actually in flight. Team and
  // priority come off the Audio record itself; bug_records is only the fallback for a
  // dashboard_data.json built before those fields were carried, and it has nothing at
  // all for a ticket adopted from another board.
  const bugMap = {};
  BUGS.forEach(b => { bugMap[b.key] = b; });
  const openBugs = AUDIO.filter(r => !r.done && r.issueType === 'Bug');
  const all = openBugs.filter(acInFlight).map(r => ({
    key: r.key, summary: r.summary,
    team: r.team || (bugMap[r.key] || {}).team || 'Unknown',
    priority: r.priority || (bugMap[r.key] || {}).priority || '',
    cat: acOf(r.key) || '',
  }));

  if (!all.length) { host.innerHTML = `<p class="caption">${esc(t('ac_empty'))}</p>`; if (cap) cap.textContent = ''; return; }
  if (cap) cap.textContent = t('ac_caption', all.length, all.filter(r => !r.cat).length,
                               openBugs.length - all.length);

  // Team was a grid axis and is now a tag on each ticket plus this filter row: with 18 of
  // the 26 on one team, a column per team spent the whole width to say almost nothing.
  const nTeam = tm => all.filter(r => r.team === tm).length;
  const teams = [...new Set(all.map(r => r.team))].sort((a, b) => nTeam(b) - nTeam(a) || a.localeCompare(b));
  if (acTeam && !teams.includes(acTeam)) acTeam = '';
  const rows = acTeam ? all.filter(r => r.team === acTeam) : all;

  // Default: the busiest categories first, unclassified last. A saved order — this
  // viewer's own drag — overrides it, category by category.
  const nOf = c => rows.filter(r => r.cat === c).length;
  const byDefault = acOptions().filter(c => rows.some(r => r.cat === c))
                               .sort((a, b) => nOf(b) - nOf(a) || a.localeCompare(b));
  if (rows.some(r => !r.cat)) byDefault.push('');
  const savedOrder = loadAcColOrder();
  const colRank = c => { const i = savedOrder.indexOf(c); return i === -1 ? Infinity : i; };
  const cats = byDefault.map((c, i) => ({ c, i }))
                        .sort((a, b) => (colRank(a.c) - colRank(b.c)) || (a.i - b.i))
                        .map(x => x.c);

  const priRank = r => Math.max(0, AC_PRI.findIndex(p => p.key === acPriOf(r)));
  const chipHtml = r => `<a class="ac-chip" href="${ticketUrl(r.key)}" target="_blank" rel="noopener"` +
    ` title="${esc(`${acPriOf(r)} · ${r.team} · ${r.summary}`)}">` +
    `<i style="background:${AC_PRI[priRank(r)].v}"></i>` +
    `<span class="ac-k">${esc(r.key)}</span><span class="ac-tm">${esc(r.team)}</span></a>`;

  const blockHtml = c => {
    const items = rows.filter(r => r.cat === c)
                      .sort((a, b) => priRank(a) - priRank(b) || a.key.localeCompare(b.key));
    return `<div class="ac-block" data-ac-block="${esc(c)}">
      <div class="ac-bh" draggable="true" tabindex="0" data-ac-col="${esc(c)}" title="${esc(t('ac_reorder_hint'))}">
        <span class="ac-bn">${esc(c || t('ac_none'))}</span>
        <button type="button" class="ac-bc" data-ac-jump="${esc(c)}" title="${esc(t('ac_jump_hint'))}">${items.length}</button>
      </div>
      <div class="ac-chips">${items.map(chipHtml).join('')}</div>
    </div>`;
  };

  const teamBar = `<div class="chip-row">` +
    [{ k: '', label: t('ac_team_all', all.length) }, ...teams.map(tm => ({ k: tm, label: `${tm} (${nTeam(tm)})` }))]
      .map(x => `<button type="button" class="chip${x.k === acTeam ? ' active' : ''}" data-ac-team="${esc(x.k)}">${esc(x.label)}</button>`)
      .join('') + `</div>`;

  const legend = `<div class="ac-legend"><span>Priority:</span>` +
    AC_PRI.filter(p => rows.some(r => acPriOf(r) === p.key))
          .map(p => `<span><i style="background:${p.v}"></i>${esc(p.key)}</span>`).join('') +
    `<span class="ac-hint">${esc(t('ac_reorder_hint'))}</span>` +
    (savedOrder.length ? `<button type="button" class="btn small" id="acOrderReset">${esc(t('ac_reset_order'))}</button>` : '') +
    `</div>`;

  host.innerHTML = teamBar + legend +
    `<div class="ac-blocks">${cats.map(blockHtml).join('')}</div>`;

  host.querySelectorAll('[data-ac-team]').forEach(btn => {
    btn.addEventListener('click', () => { acTeam = btn.dataset.acTeam; renderAudioCatMatrix(); });
  });

  // Reordering the categories: drag a block heading, or focus one and press the arrow
  // keys so it is not mouse-only. The list is rebuilt from the new order rather than
  // having blocks shuffled in the DOM, which keeps every block's contents in step.
  const setOrder = next => { saveAcColOrder(next); renderAudioCatMatrix(); };
  const reset = document.getElementById('acOrderReset');
  if (reset) reset.addEventListener('click', () => setOrder([]));

  let dragCat = null;
  host.querySelectorAll('.ac-bh[data-ac-col]').forEach(bh => {
    const key = bh.dataset.acCol;
    const block = bh.closest('.ac-block');
    bh.addEventListener('dragstart', e => {
      dragCat = key;
      block.classList.add('dragging');
      e.dataTransfer.effectAllowed = 'move';
      try { e.dataTransfer.setData('text/plain', key); } catch (err) { /* Safari */ }
    });
    bh.addEventListener('dragend', () => {
      block.classList.remove('dragging');
      clearAcColMarkers(host);
      dragCat = null;
    });
    block.addEventListener('dragover', e => {
      if (dragCat === null || dragCat === key) return;
      e.preventDefault();
      e.dataTransfer.dropEffect = 'move';
      const r = block.getBoundingClientRect();
      clearAcColMarkers(host);
      block.classList.add(e.clientY < r.top + r.height / 2 ? 'drag-over-before' : 'drag-over-after');
    });
    block.addEventListener('drop', e => {
      if (dragCat === null || dragCat === key) return;
      e.preventDefault();
      const r = block.getBoundingClientRect();
      const before = e.clientY < r.top + r.height / 2;
      const next = cats.filter(c => c !== dragCat);
      next.splice(next.indexOf(key) + (before ? 0 : 1), 0, dragCat);
      setOrder(next);
    });
    bh.addEventListener('keydown', e => {
      const step = e.key === 'ArrowLeft' ? -1 : e.key === 'ArrowRight' ? 1 : 0;
      if (!step) return;
      e.preventDefault();
      const i = cats.indexOf(key), j = i + step;
      if (i < 0 || j < 0 || j >= cats.length) return;
      const next = [...cats];
      next.splice(j, 0, next.splice(i, 1)[0]);
      setOrder(next);
      // The heading was replaced by the redraw, so follow the category to its new one.
      const moved = [...document.querySelectorAll('#acMatrix .ac-bh[data-ac-col]')]
        .find(x => x.dataset.acCol === key);
      if (moved) moved.focus();
    });
  });

  // The count is the way down to the full list — the heading itself stays a drag
  // handle, so clicking it must not navigate away from a category being moved.
  host.querySelectorAll('[data-ac-jump]').forEach(btn => {
    btn.addEventListener('click', e => {
      e.stopPropagation();
      const tab = document.querySelector('nav.tabs button[data-tab="Audio"]');
      if (tab) tab.click();
      const set = (id, v) => { const el = document.getElementById(id); if (el) el.value = v; };
      set('audioGroupFilter', 'Bug');
      set('audioCatFilter', btn.dataset.acJump || '__none__');
      set('audioStatusFilter', '__active__');   // or the list would show more than the block counted
      set('audioSearch', '');
      const ev = new Event('change');
      ['audioGroupFilter', 'audioCatFilter', 'audioStatusFilter'].forEach(id => {
        const el = document.getElementById(id); if (el) el.dispatchEvent(ev);
      });
      const list = document.getElementById('audioTbody');
      if (list) list.closest('section.card').scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  });
}

function renderStatsPanel() {
  const panel = document.getElementById('panel-Stats');
  panel.innerHTML = `
    <p class="cards-hint">
      <span>${esc(t('cards_reorder_hint'))}</span>
      <button type="button" class="btn small" id="statsOrderReset">${esc(t('cards_reset_order'))}</button>
    </p>
    <section class="card" data-card="notes" id="overviewNotesCard">
      <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:12px; flex-wrap:wrap; margin-bottom:16px;">
        <div>
          <h2 class="drag-title" style="margin:0;">${esc(t('overview_notes_heading'))}</h2>
          <p class="caption" id="overviewNotesMeta" style="margin:4px 0 0;"></p>
        </div>
        <div style="display:flex; gap:8px; flex-shrink:0; flex-wrap:wrap;">
          <button type="button" class="btn small" id="overviewNotesTokenBtn" title="${esc(t('notes_change_token'))}">🔑</button>
          <button type="button" class="btn" id="overviewNotesEditBtn"></button>
          <button type="button" class="btn primary" id="overviewNotesSaveBtn" hidden></button>
        </div>
      </div>
      <div class="notes-grid" id="overviewNotesGrid"></div>
    </section>
    <section class="card" data-card="trend">
      <h2>${esc(t('ov_trend_heading'))}</h2>
      <p class="caption" id="trendCaption"></p>
      <div id="trendChartWrap"></div>
    </section>
    <section class="card" data-card="aging">
      <h2>${esc(t('ov_aging_heading'))}</h2>
      <p class="caption" id="agingCaption"></p>
      <div id="agingBars"></div>
    </section>
    <section class="card" data-card="inflow">
      <h2>${esc(t('ov_buginflow_heading'))}</h2>
      <p class="caption" id="bugInflowCaption"></p>
      <div id="bugInflowChartWrap"></div>
    </section>
    <section class="card" data-card="forecast">
      <h2>${esc(t('fc_heading'))}<button type="button" class="fc-anchor-badge" id="fcAnchorBadge" hidden></button></h2>
      <p class="caption" id="fcCaption"></p>
      <div id="fcBody"></div>
    </section>
  `;

  overviewNotesEditing = false;
  renderOverviewNotesBlock();
  document.getElementById('overviewNotesEditBtn').addEventListener('click', () => {
    overviewNotesEditing = !overviewNotesEditing;
    renderOverviewNotesBlock();
  });
  document.getElementById('overviewNotesSaveBtn').addEventListener('click', saveOverviewNotes);
  document.getElementById('overviewNotesTokenBtn').addEventListener('click', () => getGithubToken(true));
  refreshOverviewNotesFromGithub();

  // --- Trend / burndown chart ------------------------------------------------
  (function renderTrendChart() {
    const wrap = document.getElementById('trendChartWrap');
    const caption = document.getElementById('trendCaption');
    const dates = Object.keys(HISTORY).filter(d => HISTORY[d] && HISTORY[d].bugs_by_team).sort();
    if (dates.length < 2) {
      caption.textContent = '';
      wrap.innerHTML = `<div class="empty-state">${esc(t('trend_insufficient_body'))}</div>`;
      return;
    }
    caption.textContent = t('trend_caption', dates[0], dates[dates.length - 1]);
    const teamsPresent = TEAM_ORDER.filter(team => dates.some(d => HISTORY[d].bugs_by_team[team]));
    const series = teamsPresent.map(team => ({ key: team, label: team, color: TEAM_COLORS[team] || 'var(--muted)' }));
    const dataSets = series.map(s => dates.map(d => {
      const snap = HISTORY[d].bugs_by_team[s.key];
      return snap ? (snap.total - snap.done) : null;
    }));
    wrap.innerHTML = renderLineChartSvg(dates, series, dataSets);

    // Data-table fallback: with up to 8 team lines on one chart, a few color
    // pairs sit close together, so an exact-numbers table is always available
    // alongside the chart rather than relying on color alone.
    const details = document.createElement('details');
    details.className = 'trend-table-details';
    const summary = document.createElement('summary');
    summary.textContent = t('trend_table_toggle');
    details.appendChild(summary);
    const table = document.createElement('table');
    table.className = 'trend-table';
    table.innerHTML = `
      <thead><tr>
        <th>${esc(t('trend_th_date'))}</th>
        ${series.map(s => `<th>${esc(s.label)}</th>`).join('')}
      </tr></thead>
      <tbody>${dates.map((d, i) => `
        <tr><td>${esc(d)}</td>${series.map((s, si) => `<td>${dataSets[si][i] ?? ''}</td>`).join('')}</tr>
      `).join('')}</tbody>
    `;
    details.appendChild(table);
    wrap.appendChild(details);
  })();

  // --- Not-done Bugs: assignee x age (2026-11-16: merged the old age x priority matrix
  // and the "top 10 assignees" card into this one table). Rows are the busiest
  // assignees, columns the same age buckets the Bug tab's own age filter uses, and a
  // priority chip row narrows the whole table. Every non-zero number jumps to the Bug
  // tab with assignee + age + priority applied, so the list it lands on is exactly as
  // long as the number that was clicked. The "others" row can't be expressed as one Bug
  // filter, so clicking it lists every assignee instead.
  const AGING_TOP_N = 10;
  let agingPri = '';
  let agingShowAll = false;
  function renderAgingMatrix() {
    const el = document.getElementById('agingBars');
    const caption = document.getElementById('agingCaption');
    const priOf = r => r.priority || '未標示';
    const notDoneAll = BUGS.filter(r => !r.done);

    // Chips follow PRIORITY_ORDER, keeping only priorities that actually occur;
    // anything unexpected in the data is appended rather than silently dropped.
    const present = new Set(notDoneAll.map(priOf));
    const pris = PRIORITY_ORDER.filter(p => present.has(p))
      .concat([...present].filter(p => !PRIORITY_ORDER.includes(p)).sort());
    if (agingPri && !present.has(agingPri)) agingPri = '';

    const notDone = notDoneAll.filter(r => !agingPri || priOf(r) === agingPri);
    const total = notDone.length;
    const byName = {};
    let unknown = 0;
    notDone.forEach(r => {
      const a = byName[r.assignee] || (byName[r.assignee] = { name: r.assignee, total: 0, ages: {} });
      a.total++;
      const bk = ageBucketOf(r.created);
      if (bk) a.ages[bk] = (a.ages[bk] || 0) + 1; else unknown++;
    });
    const ranked = Object.values(byName)
      .sort((x, y) => y.total - x.total || String(x.name).localeCompare(String(y.name)));
    const shown = agingShowAll ? ranked : ranked.slice(0, AGING_TOP_N);
    const rest = ranked.slice(shown.length);
    caption.textContent = t('aging_caption', total, unknown, shown.length, ranked.length);

    const chips = [{ k: '', label: t('aging_pri_all', notDoneAll.length) }]
      .concat(pris.map(p => ({ k: p, label: `${p} (${notDoneAll.filter(r => priOf(r) === p).length})` })));
    const chipHtml = `<div class="chip-row aging-ctl"><span class="aging-ctl-label">Priority</span>` +
      chips.map(c => `<button type="button" class="chip${c.k === agingPri ? ' active' : ''}" data-aging-pri="${esc(c.k)}">${esc(c.label)}</button>`).join('') +
      `</div>`;

    const pct = n => total ? Math.round(n / total * 100) : 0;
    // o: { age, assignee, isTotal, plain } — plain = show the number but don't link it.
    const cell = (n, o) => {
      const cls = o.isTotal ? 'matrix-total' : '';
      if (!n) return `<td class="${cls} matrix-zero">0</td>`;
      if (o.plain) return `<td class="${cls}">${n}</td>`;
      const ageLabel = o.age ? t(AGE_BUCKETS.find(b => b.key === o.age).labelKey) : '';
      const label = [o.assignee, ageLabel, agingPri].filter(Boolean).join(' · ') || t('status_not_done');
      return `<td class="${cls} matrix-cell-clickable" data-age="${esc(o.age || '')}" ` +
             `data-assignee="${esc(o.assignee || '')}" title="${esc(t('jump_tooltip_plain', label))}">${n}</td>`;
    };

    const bodyRows = shown.map((a, i) => {
      const plain = !a.name;  // no name to filter on → a click would show everybody's
      return `<tr>
        <td class="aging-name" title="${esc(a.name)}">${i + 1}. ${esc(a.name)}</td>
        ${AGE_BUCKETS.map(b => cell(a.ages[b.key] || 0, { age: b.key, assignee: a.name, plain })).join('')}
        ${cell(a.total, { assignee: a.name, isTotal: true, plain })}
        <td class="matrix-pct">${pct(a.total)}%</td>
      </tr>`;
    }).join('');

    let restRow = '';
    if (rest.length) {
      const ages = {};
      let n = 0;
      rest.forEach(a => {
        n += a.total;
        AGE_BUCKETS.forEach(b => { ages[b.key] = (ages[b.key] || 0) + (a.ages[b.key] || 0); });
      });
      restRow = `<tr class="aging-rest-row" id="agingRestRow" title="${esc(t('aging_rest_hint'))}">
        <td>${esc(t('aging_rest', rest.length))} ▾</td>
        ${AGE_BUCKETS.map(b => cell(ages[b.key] || 0, { plain: true })).join('')}
        ${cell(n, { isTotal: true, plain: true })}
        <td class="matrix-pct">${pct(n)}%</td>
      </tr>`;
    }

    // The Total row drops the assignee dimension; its own total also counts the bugs
    // with no creation date, like the Bug list it jumps to.
    const ageTot = {};
    AGE_BUCKETS.forEach(b => { ageTot[b.key] = notDone.filter(r => ageBucketOf(r.created) === b.key).length; });
    const totalRow = `<tr class="matrix-total-row">
      <td>${esc(t('aging_matrix_total'))}</td>
      ${AGE_BUCKETS.map(b => cell(ageTot[b.key], { age: b.key, isTotal: true })).join('')}
      ${cell(total, { isTotal: true })}
      <td class="matrix-pct">${total ? 100 : 0}%</td>
    </tr>
    <tr class="aging-share-row">
      <td class="matrix-pct">${esc(t('aging_share'))}</td>
      ${AGE_BUCKETS.map(b => `<td class="matrix-pct">${pct(ageTot[b.key])}%</td>`).join('')}
      <td></td><td></td>
    </tr>`;

    const toggle = ranked.length > AGING_TOP_N
      ? `<button type="button" class="btn small aging-more" id="agingToggle">${esc(agingShowAll ? t('aging_show_top', AGING_TOP_N) : t('aging_show_all', ranked.length))}</button>`
      : '';

    el.innerHTML = chipHtml + (total ? `<div class="matrix-wrap"><table class="matrix-table">
      <thead><tr>
        <th>${esc(t('aging_th_assignee'))}</th>
        ${AGE_BUCKETS.map(b => `<th><span class="matrix-dot" style="background:${b.color}"></span>${esc(t(b.labelKey))}</th>`).join('')}
        <th>${esc(t('aging_matrix_total'))}</th><th></th>
      </tr></thead>
      <tbody>${bodyRows}${restRow}${totalRow}</tbody>
    </table></div>${toggle}` : `<div class="empty-state">${esc(t('empty_state'))}</div>`);

    el.querySelectorAll('[data-aging-pri]').forEach(btn => {
      btn.addEventListener('click', () => { agingPri = btn.dataset.agingPri; renderAgingMatrix(); });
    });
    el.querySelectorAll('.matrix-cell-clickable').forEach(td => {
      td.addEventListener('click', () => jumpToBugFromStats(td.dataset.age, agingPri, td.dataset.assignee));
    });
    const restEl = document.getElementById('agingRestRow');
    if (restEl) restEl.addEventListener('click', () => { agingShowAll = true; renderAgingMatrix(); });
    const tog = document.getElementById('agingToggle');
    if (tog) tog.addEventListener('click', () => { agingShowAll = !agingShowAll; renderAgingMatrix(); });
  }
  renderAgingMatrix();

  // --- Weekly bug inflow: always the trailing 12 calendar weeks up to today,
  // zero-filled, so the chart doesn't start wherever the earliest bug happens
  // to sit — it's a fixed rolling window, not "the weeks that have data".
  (function renderBugInflowChart() {
    const wrap = document.getElementById('bugInflowChartWrap');
    const caption = document.getElementById('bugInflowCaption');
    const withCreated = BUGS.filter(r => r.created);
    if (!withCreated.length) {
      caption.textContent = t('buginflow_no_data');
      wrap.innerHTML = '';
      return;
    }
    const counts = {};
    withCreated.forEach(r => {
      const wk = isoWeekLabel(new Date(r.created));
      counts[wk] = (counts[wk] || 0) + 1;
    });
    const weeks = [];
    for (let i = 11; i >= 0; i--) {
      const d = new Date();
      d.setDate(d.getDate() - i * 7);
      weeks.push(isoWeekLabel(d));
    }
    caption.textContent = t('buginflow_caption', weeks[0], weeks[weeks.length - 1]);
    const maxV = Math.max(...weeks.map(w => counts[w] || 0), 1);
    wrap.innerHTML = `
      <div style="display:flex; align-items:flex-end; gap:6px; height:160px; padding-top:8px;">
        ${weeks.map(w => {
          const v = counts[w] || 0;
          const h = Math.round((v / maxV) * 100);
          return `<div style="flex:1; display:flex; flex-direction:column; align-items:center; justify-content:flex-end; height:100%;">
            <div style="font-size:11px; color:var(--text-secondary); margin-bottom:2px;">${v}</div>
            <div style="width:100%; max-width:28px; height:${v ? Math.max(h, 3) : 1}%; background:var(--series-aa); border-radius:3px 3px 0 0;"></div>
            <div style="font-size:9px; color:var(--muted); margin-top:4px;">${esc(w.slice(6))}</div>
          </div>`;
        }).join('')}
      </div>
    `;
  })();

  renderForecastCard();
  // The "Audio bugs in flight, by category" card was taken off the Stats tab on
  // 2026-12-23; renderAudioCatMatrix() is left in place and returns early without it.
  // A freeze made elsewhere should show up without waiting for the nightly rebuild.
  refreshForecastBaseline().then(changed => { if (changed) renderForecastCard(); });

  // Restore this viewer's card order (if any) and re-arm dragging — renderStatsPanel
  // rebuilds the panel on every language switch, so both have to run again here.
  applyStatsOrder();
  attachStatsReorder();
}


// ===================================================================================
// Forecast card — weekly not-done Bug count, measured then projected
// ===================================================================================
// The projection is a SCENARIO, not a regression: arrivals climb to a peak (the
// integration push), then taper to nothing by a target week, and the throughput the
// team would need in order to land on zero at that target is DERIVED rather than
// typed in. That derived number — "you would have to close N a week" — is the thing
// worth reading off this card, because it can be compared against the rate actually
// measured.
//
// Every input is real: the measured bars come from history.json's daily snapshots,
// and the arrival/closure rates come from the deltas between them. The three
// scenario knobs are the only assumptions, and they are the viewer's to set.
const FC_SETTINGS_KEY = 'cpaaForecastSettings';

const FC_RCA_ORDER = ['filled', 'empty', 'unknown'];
const FC_RCA_COLORS = { filled: 'var(--series-ipod)', empty: 'var(--series-aa)', unknown: 'var(--muted)' };
// Statuses in the order a bug moves through them, so the stack reads bottom-to-top as
// "closest to done" → "hasn't started". Anything unexpected lands in Other rather than
// being given a generated hue.
const FC_STATUS_ORDER = ['In Progress', 'Reopen', 'Need info', 'Blocked', 'To Do'];
// The coarse read of the same field: is somebody working on it, or is it sitting?
// "Blocked" belongs with "To Do" rather than with the in-flight work — a blocked bug
// is waiting on someone else, so no capacity is being spent on it this week.
const FC_WIP_STATUSES = ['In Progress', 'Reopen', 'Need info'];
const FC_STATUS2_ORDER = ['wip', 'idle'];
const FC_STATUS2_COLORS = { wip: 'var(--series-cp)', idle: 'var(--series-aa)' };
function fcStatus2(status) { return FC_WIP_STATUSES.includes(status) ? 'wip' : 'idle'; }
const FC_STATUS_COLORS = {
  'In Progress': 'var(--series-cp)',
  'Reopen': 'var(--series-yellow)',
  'Need info': 'var(--series-violet)',
  'Blocked': 'var(--series-red)',
  'To Do': 'var(--series-aa)',
  'Other': 'var(--muted)',
};

function fcLoadSettings() {
  try {
    const raw = JSON.parse(localStorage.getItem(FC_SETTINGS_KEY));
    return (raw && typeof raw === 'object') ? raw : {};
  } catch (e) { return {}; }
}
function fcSaveSettings(s) {
  try { localStorage.setItem(FC_SETTINGS_KEY, JSON.stringify(s)); } catch (e) { /* private mode */ }
}

// --- ISO weeks -------------------------------------------------------------------
function fcWeekStart(d) {
  const t = new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate()));
  const day = t.getUTCDay() || 7;
  t.setUTCDate(t.getUTCDate() - day + 1);
  return t;
}
// Both the week number and the month label come off the week's Thursday, which is what
// makes a week that straddles a month boundary land in exactly one month.
function fcWeekMeta(monday) {
  const th = new Date(monday.getTime() + 3 * 86400000);
  const jan1 = new Date(Date.UTC(th.getUTCFullYear(), 0, 1));
  const w = Math.ceil(((th - jan1) / 86400000 + 1) / 7);
  return {
    tag: th.getUTCFullYear() + '-W' + String(w).padStart(2, '0'),
    short: 'W' + String(w).padStart(2, '0'),
    my: th.getUTCFullYear(), month: th.getUTCMonth() + 1,
    iso: monday.toISOString().slice(0, 10),
  };
}
function fcWeekTagOf(dateStr) {
  return fcWeekMeta(fcWeekStart(new Date(dateStr + 'T00:00:00Z'))).tag;
}

// --- The dimensions the bars can be split by -------------------------------------
// `histKey` is the per-day snapshot field that carries the same split. When a day was
// recorded before that field existed the actual bar for that week falls back to one
// grey total — drawing a zero there would be a lie, and backfilling is impossible.
function fcDimensions() {
  return {
    status2: {
      label: t('fc_dim_status2'), histKey: 'bugs_by_status',
      keyOf: r => fcStatus2(r.status),
      // History records one entry per status name, so the two buckets are folded out of
      // it here rather than needing their own snapshot field.
      histBucket: fcStatus2,
      order: FC_STATUS2_ORDER,
      colorOf: k => FC_STATUS2_COLORS[k],
      labelOf: k => t('fc_status2_' + k),
    },
    status: {
      label: t('fc_dim_status'), histKey: 'bugs_by_status',
      keyOf: r => (FC_STATUS_ORDER.includes(r.status) ? r.status : 'Other'),
      order: FC_STATUS_ORDER.concat(['Other']),
      colorOf: k => FC_STATUS_COLORS[k] || 'var(--muted)',
      labelOf: k => (k === 'Other' ? t('fc_other') : k),
    },
    rca: {
      label: t('fc_dim_rca'), histKey: 'bugs_by_rca',
      keyOf: r => (r.hasRca === true ? 'filled' : r.hasRca === false ? 'empty' : 'unknown'),
      order: FC_RCA_ORDER,
      colorOf: k => FC_RCA_COLORS[k],
      labelOf: k => t('fc_rca_' + k),
    },
    team: {
      label: t('fc_dim_team'), histKey: 'bugs_by_team',
      keyOf: r => effTeam(r),
      order: TEAM_ORDER,
      colorOf: k => TEAM_COLORS[k] || 'var(--muted)',
      labelOf: k => k,
    },
  };
}

// --- What history actually measured ----------------------------------------------
function fcMeasured() {
  const days = Object.keys(HISTORY).filter(d => HISTORY[d] && HISTORY[d].bugs).sort();
  const byWeek = new Map();              // week tag -> the LAST snapshot in that week
  days.forEach(d => { byWeek.set(fcWeekTagOf(d), { date: d, snap: HISTORY[d] }); });
  const weeks = [...byWeek.entries()].map(([tag, v]) => ({
    tag, date: v.date, snap: v.snap,
    open: v.snap.bugs.total - v.snap.bugs.done,
  })).sort((a, b) => (a.tag < b.tag ? -1 : 1));

  // Arrivals and closures per week, read off the change in total/done between the last
  // snapshot of one week and the last of the next. Negative values are possible when a
  // ticket leaves the filter; they are kept rather than clamped, because hiding them
  // would quietly flatter the measured rate.
  const flows = [];
  for (let i = 1; i < weeks.length; i++) {
    const a = weeks[i - 1].snap.bugs, b = weeks[i].snap.bugs;
    flows.push({ tag: weeks[i].tag, added: b.total - a.total, closed: b.done - a.done });
  }
  return { weeks, flows };
}

// --- The scenario ------------------------------------------------------------------
// Arrivals ramp from today's rate to `peakRate` at `peakIdx`, then taper to zero at
// `zeroIdx`. Total work = what is open today + everything that still arrives. The
// closure shape ramps 0.6 → 1.0 by the peak and then holds, scaled so the backlog
// lands exactly on zero at the target — so `peakClosure` is what the plan DEMANDS.
function fcScenario(weeks, cut, openNow, startRate, peakIdx, peakRate, zeroIdx) {
  const n = weeks.length;
  const arr = new Array(n).fill(0);
  for (let i = cut + 1; i < n; i++) {
    if (i <= peakIdx) {
      const f = (i - cut - 1) / Math.max(1, peakIdx - cut - 1);
      arr[i] = startRate + (peakRate - startRate) * f;
    } else if (i <= zeroIdx) {
      const f = (i - peakIdx) / Math.max(1, zeroIdx - peakIdx);
      arr[i] = peakRate * (1 - f);
    }
  }
  const work = openNow + arr.reduce((a, b) => a + b, 0);
  const shape = new Array(n).fill(0);
  for (let i = cut + 1; i <= zeroIdx; i++) {
    shape[i] = 0.6 + 0.4 * Math.min(1, (i - cut - 1) / Math.max(1, peakIdx - cut - 1));
  }
  const k = work / (shape.reduce((a, b) => a + b, 0) || 1);
  const clo = shape.map(v => v * k);

  const open = new Array(n).fill(null);
  let cur = openNow;
  for (let i = cut + 1; i < n; i++) { cur = Math.max(0, cur + arr[i] - clo[i]); open[i] = cur; }

  return { arr, clo, open, work,
           peakClosure: Math.max(...clo), peakOpen: Math.max(0, ...open.filter(v => v != null)) };
}

// --- The card ---------------------------------------------------------------------
function renderForecastCard() {
  const host = document.getElementById('fcBody');
  const caption = document.getElementById('fcCaption');
  if (!host) return;

  const measured = fcMeasured();
  const openNow = BUGS.filter(r => !r.done).length;
  if (measured.weeks.length < 2) {
    caption.textContent = '';
    host.innerHTML = `<div class="empty-state">${esc(t('fc_insufficient'))}</div>`;
    return;
  }

  const DIMS = fcDimensions();
  const saved = fcLoadSettings();

  // The week axis runs from the first measured week to whatever "solve by" week is
  // picked, and the pickers offer the next 18 months — so this keeps working next year
  // without anyone editing a hardcoded date.
  const firstMonday = fcWeekStart(new Date(measured.weeks[0].date + 'T00:00:00Z'));
  const todayTag = fcWeekTagOf(UPDATED_AT.slice(0, 10));
  const allWeeks = [];
  for (let i = 0; i < 120; i++) {
    allWeeks.push(fcWeekMeta(new Date(firstMonday.getTime() + i * 7 * 86400000)));
  }
  const lastMeasuredTag = measured.weeks[measured.weeks.length - 1].tag;
  // Only the current calendar week is "still running"; an older last snapshot is a
  // complete week whose number is final.
  const partialTag = lastMeasuredTag === todayTag ? todayTag : null;
  // The scenario is anchored on the last COMPLETE week, not on today. That is what makes
  // a comparison possible at all: anchored on today the forecast would equal the actual
  // by construction and there would be nothing to be ahead or behind of. So the week in
  // progress gets both — its measured bar, and the number this plan expected for it.
  const lastCompleteTag = partialTag
    ? (measured.weeks.length > 1 ? measured.weeks[measured.weeks.length - 2].tag : lastMeasuredTag)
    : lastMeasuredTag;
  // Where the scenario starts. Anchored on the last complete week it forecasts only
  // forward and compares one week; anchored further back it also runs across weeks we
  // have already measured, so every one of those bars can be read against it — and
  // because the curve is recomputed on every change, moving a slider moves all of those
  // readings at once. That is a fitting tool, not a commitment; the frozen baseline is
  // the commitment. Only complete weeks can be an anchor: the week in progress has no
  // final number to start from.
  const anchorChoices = measured.weeks.filter(w => w.tag !== partialTag).map(w => w.tag);
  const savedAnchor = anchorChoices.includes(saved.anchor) ? saved.anchor : lastCompleteTag;
  const anchorTag = savedAnchor;
  const cut = Math.max(0, allWeeks.findIndex(w => w.tag === anchorTag));
  const anchorOpen = (measured.weeks.find(w => w.tag === anchorTag) || {}).open ?? openNow;
  // Every measured week past the anchor is "tracked": it has both a real bar and a
  // number the scenario expected for it.
  const trackedTags = new Set(measured.weeks.filter(w => w.tag > anchorTag).map(w => w.tag));
  const futureIdx = allWeeks.map((w, i) => i).filter(i => i > cut);

  // Defaults: the peak at the first ISO week of the NEXT December, and zero by the last
  // week of the March that follows it — the shape of a programme closing out in Q1.
  // Derived from today rather than hardcoded, so the card still opens on a sensible
  // scenario a year from now. Whatever this viewer last set wins over both.
  const defPeak = () => {
    const i = futureIdx.find(i => allWeeks[i].month === 12);
    return i === undefined ? futureIdx[Math.min(10, futureIdx.length - 1)] : i;
  };
  const defZero = peakIdx => {
    const yr = allWeeks[peakIdx].my + 1;
    const hits = futureIdx.filter(i => allWeeks[i].my === yr && allWeeks[i].month === 3 && i > peakIdx);
    return hits.length ? hits[hits.length - 1] : futureIdx[futureIdx.length - 1];
  };
  const st = {
    anchor: anchorTag,
    dim: DIMS[saved.dim] ? saved.dim : 'status2',
    start: Number.isFinite(saved.start) ? saved.start : null,
    peak: futureIdx.includes(saved.peak) ? saved.peak : defPeak(),
    peakRate: Number.isFinite(saved.peakRate) ? saved.peakRate : 40,
    zero: null,
  };
  st.zero = futureIdx.includes(saved.zero) ? saved.zero : defZero(st.peak);
  if (st.zero <= st.peak) st.zero = futureIdx[futureIdx.length - 1];

  // Measured rates: the mean of the complete weeks we have both endpoints for. The
  // current week is still running, so its flow is left out of the average.
  const doneFlows = measured.flows.filter(f => f.tag !== partialTag);
  const meanOf = (xs, k) => (xs.length ? Math.round(xs.reduce((a, f) => a + f[k], 0) / xs.length) : 0);
  const rateArr = meanOf(doneFlows, 'added');
  const rateClo = meanOf(doneFlows, 'closed');

  // A second, longer arrival series, counted off each bug's own Created date instead
  // of the week-to-week change in the snapshot total. It reaches further back than
  // history.json does — which matters, because the snapshot series is only a few weeks
  // old — but it counts bugs that have since been closed too, so the two answer
  // slightly different questions and are offered side by side rather than averaged.
  const createdByWeek = {};
  BUGS.forEach(r => { if (r.created) createdByWeek[fcWeekTagOf(r.created.slice(0, 10))] = (createdByWeek[fcWeekTagOf(r.created.slice(0, 10))] || 0) + 1; });
  const createdWeeks = Object.keys(createdByWeek).filter(w => w < todayTag).sort().slice(-8);
  const rateCreated = createdWeeks.length
    ? Math.round(createdWeeks.reduce((a, w) => a + createdByWeek[w], 0) / createdWeeks.length) : 0;

  const BASES = [
    { key: 'recent', n: doneFlows.length, value: Math.max(0, rateArr),
      label: t('fc_basis_recent', doneFlows.length), detail: doneFlows.map(f => f.added).join(' / ') },
    { key: 'created', n: createdWeeks.length, value: rateCreated,
      label: t('fc_basis_created', createdWeeks.length), detail: createdWeeks.map(w => createdByWeek[w]).join(' / ') },
  ].filter(b => b.n > 0);

  if (st.start === null) st.start = BASES.length ? BASES[0].value : 0;

  caption.textContent = t('fc_caption', measured.weeks[0].tag, lastMeasuredTag, openNow);

  // The anchor week sticks in localStorage, so it survives reloads and differs from
  // browser to browser.  Say so on the card whenever it is not the default, and make
  // the badge itself the way back.
  const anchorBadge = document.getElementById('fcAnchorBadge');
  if (anchorBadge) {
    const anchorIsDefault = anchorTag === lastCompleteTag;
    anchorBadge.hidden = anchorIsDefault;
    if (!anchorIsDefault) {
      anchorBadge.textContent = t('fc_anchor_badge', anchorTag);
      anchorBadge.title = t('fc_anchor_badge_title', lastCompleteTag);
    }
    anchorBadge.onclick = () => {
      st.anchor = lastCompleteTag;
      fcSaveSettings(st);
      renderForecastCard();
    };
  }

  host.innerHTML = `
    <div class="fc-controls">
      <div class="fc-ctl">
        <label>${esc(t('fc_dim_label'))}</label>
        <span class="chip-row" id="fcDim">${Object.keys(DIMS).map(k =>
          `<button type="button" class="chip" data-fcdim="${k}">${esc(DIMS[k].label)}</button>`).join('')}</span>
      </div>
      <div class="fc-ctl">
        <label for="fcStart">${esc(t('fc_start_label'))}</label>
        <input type="range" id="fcStart" min="0" max="60" step="1">
        <span class="fc-val" id="fcStartV"></span>
      </div>
      ${BASES.length ? `<div class="fc-ctl">
        <label>${esc(t('fc_basis_label'))}</label>
        <span class="chip-row" id="fcBasis">${BASES.map(b =>
          `<button type="button" class="chip" data-fcbasis="${b.key}" title="${esc(b.detail)}">${esc(b.label)} ${b.value}</button>`).join('')}</span>
      </div>` : ''}
      <div class="fc-ctl">
        <label for="fcAnchor">${esc(t('fc_anchor_label'))}</label>
        <select id="fcAnchor">${anchorChoices.map(tag =>
          `<option value="${esc(tag)}"${tag === anchorTag ? ' selected' : ''}>${esc(tag)}</option>`).join('')}</select>
      </div>
      <div class="fc-ctl">
        <label for="fcPeak">${esc(t('fc_peak_label'))}</label>
        <select id="fcPeak"></select>
      </div>
      <div class="fc-ctl">
        <label for="fcPeakRate">${esc(t('fc_peakrate_label'))}</label>
        <input type="range" id="fcPeakRate" min="5" max="80" step="1">
        <span class="fc-val" id="fcPeakRateV"></span>
      </div>
      <div class="fc-ctl">
        <label for="fcZero">${esc(t('fc_zero_label'))}</label>
        <select id="fcZero"></select>
      </div>
      <div class="fc-ctl">
        <label>&nbsp;</label>
        <span style="display:flex; gap:6px;">
          <button type="button" class="btn small" id="fcReset">${esc(t('fc_reset'))}</button>
          <button type="button" class="btn small" id="fcFreeze">${esc(t('fc_freeze'))}</button>
        </span>
      </div>
    </div>
    <div class="fc-legend" id="fcLegend"></div>
    <div class="fc-chart-host"><svg id="fcChart" role="img"></svg></div>
    <details class="trend-table-details"><summary>${esc(t('trend_table_toggle'))}</summary>
      <div style="overflow-x:auto"><table class="trend-table" id="fcTable"></table></div>
    </details>
    <p class="caption" id="fcNarrative" style="margin-top:12px; line-height:1.7"></p>
  `;

  const peakSel = document.getElementById('fcPeak');
  const zeroSel = document.getElementById('fcZero');
  futureIdx.forEach(i => {
    const w = allWeeks[i];
    const o = document.createElement('option');
    o.value = i;
    o.textContent = `${w.tag}（${w.my}-${String(w.month).padStart(2, '0')}）`;
    peakSel.appendChild(o);
    zeroSel.appendChild(o.cloneNode(true));
  });

  function syncControls() {
    document.querySelectorAll('[data-fcdim]').forEach(b =>
      b.classList.toggle('active', b.dataset.fcdim === st.dim));
    document.getElementById('fcStart').value = st.start;
    document.getElementById('fcStartV').textContent = t('fc_per_week', st.start);
    // Lit when the slider sits exactly on that measured rate — so the chips double as
    // a readout of where the current value came from.
    document.querySelectorAll('[data-fcbasis]').forEach(b => {
      const basis = BASES.find(x => x.key === b.dataset.fcbasis);
      b.classList.toggle('active', !!basis && basis.value === st.start);
    });
    document.getElementById('fcPeakRate').value = st.peakRate;
    document.getElementById('fcPeakRateV').textContent = t('fc_per_week', st.peakRate);
    peakSel.value = st.peak;
    zeroSel.value = st.zero;
  }

  function commit() {
    fcSaveSettings(st);
    syncControls();
    draw();
  }

  document.getElementById('fcDim').addEventListener('click', e => {
    const b = e.target.closest('[data-fcdim]');
    if (b) { st.dim = b.dataset.fcdim; commit(); }
  });
  document.getElementById('fcStart').addEventListener('input', e => { st.start = +e.target.value; commit(); });
  const basisRow = document.getElementById('fcBasis');
  if (basisRow) basisRow.addEventListener('click', e => {
    const b = e.target.closest('[data-fcbasis]');
    if (!b) return;
    const basis = BASES.find(x => x.key === b.dataset.fcbasis);
    if (basis) { st.start = basis.value; commit(); }
  });
  document.getElementById('fcPeakRate').addEventListener('input', e => { st.peakRate = +e.target.value; commit(); });
  peakSel.addEventListener('change', e => {
    st.peak = +e.target.value;
    if (st.zero <= st.peak) st.zero = futureIdx[futureIdx.length - 1];
    commit();
  });
  zeroSel.addEventListener('change', e => {
    st.zero = +e.target.value;
    // A target at or before the peak has no taper to describe, so the peak is pulled
    // back rather than silently producing a scenario that is not the one on screen.
    if (st.zero <= st.peak) st.peak = futureIdx[0];
    commit();
  });
  document.getElementById('fcAnchor').addEventListener('change', e => {
    // The anchor decides where the forecast half begins, which changes the week
    // pickers' option lists too — simplest and safest is a full rebuild of the card.
    st.anchor = e.target.value;
    fcSaveSettings(st);
    renderForecastCard();
  });

  document.getElementById('fcFreeze').addEventListener('click', async () => {
    const btn = document.getElementById('fcFreeze');
    const rows = buildRows();
    // Write the numbers out week by week. A baseline that stored only the parameters
    // would silently move the day the model changed, which is the one thing a baseline
    // must never do.
    const weeks = {};
    rows.forEach(r => {
      if (r.kind === 'forecast') weeks[r.wk.tag] = Math.round(r.open);
      else if (r.kind === 'current' && r.target != null) weeks[r.wk.tag] = Math.round(r.target);
    });
    const entry = {
      frozen_at: new Date().toISOString(),
      frozen_by: traceUserName(false) || t('notes_meta_unknown'),
      anchor_week: allWeeks[cut].tag,
      anchor_open: Math.round(anchorOpen),
      params: { start: st.start, peak_week: allWeeks[st.peak].tag, peak_rate: st.peakRate,
                zero_week: allWeeks[st.zero].tag },
      weeks,
    };
    if (!confirm(t('fc_freeze_confirm', Object.keys(weeks).length,
                   Object.keys(weeks)[0] || '—', allWeeks[st.zero].tag))) return;
    btn.disabled = true;
    const ok = await commitForecastBaseline(entry);
    btn.disabled = false;
    if (ok) draw();
  });

  document.getElementById('fcReset').addEventListener('click', () => {
    st.dim = 'status2'; st.start = BASES.length ? BASES[0].value : 0; st.peakRate = 40;
    st.peak = defPeak(); st.zero = defZero(st.peak);
    if (st.anchor !== lastCompleteTag) { st.anchor = lastCompleteTag; fcSaveSettings(st); renderForecastCard(); return; }
    commit();
  });

  function svgEl(name, attrs, kids) {
    const n = document.createElementNS('http://www.w3.org/2000/svg', name);
    for (const k in attrs) if (attrs[k] !== undefined) n.setAttribute(k, attrs[k]);
    (kids || []).forEach(c => n.appendChild(c));
    return n;
  }

  function buildRows() {
    const dim = DIMS[st.dim];
    const weeks = allWeeks.slice(0, st.zero + 1);
    const sc = fcScenario(
      weeks.map(w => ({ open: (measured.weeks.find(m => m.tag === w.tag) || {}).open ?? null })),
      cut, anchorOpen, st.start, st.peak, st.peakRate, st.zero);

    // Today's mix, used to colour the forecast bars. The scenario moves the TOTAL; it
    // says nothing about how the mix shifts, so the proportions are held constant and
    // the narrative says so.
    const mix = {};
    BUGS.filter(r => !r.done).forEach(r => { const k = dim.keyOf(r); mix[k] = (mix[k] || 0) + 1; });
    const mixKeys = dim.order.filter(k => mix[k]).concat(Object.keys(mix).filter(k => !dim.order.includes(k)));
    const mixTotal = mixKeys.reduce((a, k) => a + mix[k], 0) || 1;

    const flowOf = tag => measured.flows.find(f => f.tag === tag);

    return weeks.map((wk, i) => {
      const act = measured.weeks.find(m => m.tag === wk.tag);
      const segsOf = snap => {
        const hist = snap[dim.histKey];
        if (!hist) return null;
        // Fold the snapshot's own keys into this dimension's buckets, so a coarse split
        // can reuse a fine-grained snapshot instead of needing its own field.
        const acc = {};
        Object.keys(hist).forEach(k => {
          const key = dim.histBucket ? dim.histBucket(k) : k;
          acc[key] = (acc[key] || 0) + (hist[k].total - hist[k].done);
        });
        return Object.keys(acc)
          .map(k => ({ key: k, label: dim.labelOf(k), color: dim.colorOf(k), n: acc[k] }))
          .filter(s => s.n > 0)
          .sort((a, b) => dim.order.indexOf(a.key) - dim.order.indexOf(b.key));
      };

      // A measured week that sits past the anchor: a real bar AND the number this plan
      // expected for it. These are the weeks the card can say "ahead or behind" about.
      if (act && trackedTags.has(wk.tag) && sc.open[i] != null) {
        const partial = wk.tag === partialTag;
        const fl = partial ? null : flowOf(wk.tag);
        return { wk, kind: 'current', open: act.open, segs: segsOf(act.snap), date: act.date,
                 partial, target: sc.open[i], prevOpen: i === cut + 1 ? anchorOpen : sc.open[i - 1],
                 arr: fl ? fl.added : null, clo: fl ? fl.closed : null, measuredFlow: !!fl };
      }
      if (i <= cut) {
        if (!act) return { wk, kind: 'none', open: null, segs: null };
        const fl = flowOf(wk.tag);
        return { wk, kind: 'actual', open: act.open, segs: segsOf(act.snap), date: act.date,
                 arr: fl ? fl.added : null, clo: fl ? fl.closed : null, measuredFlow: !!fl };
      }
      const open = sc.open[i];
      const prevOpen = i === cut + 1 ? anchorOpen : sc.open[i - 1];
      return { wk, kind: 'forecast', open, prevOpen,
               segs: mixKeys.map(k => ({ key: k, label: dim.labelOf(k), color: dim.colorOf(k),
                                         n: open * (mix[k] / mixTotal) })),
               arr: sc.arr[i], clo: sc.clo[i] };
    });
  }

  function draw() {
    const rows = buildRows();
    const dim = DIMS[st.dim];
    const sc = fcScenario(rows.map(r => ({ open: r.kind === 'actual' ? r.open : null })),
                          cut, anchorOpen, st.start, st.peak, st.peakRate, st.zero);

    const svg = document.getElementById('fcChart');
    const PAD = { t: 18, r: 16, b: 48, l: 40 };
    // Wide enough that every week can carry its own label without the "W36W37W38"
    // run-together a tighter gap produces at this font size.
    const BAR_W = 17, GAP = 10, SEG_GAP = 2;
    const W = PAD.l + PAD.r + rows.length * (BAR_W + GAP);
    const H = 340, plotH = H - PAD.t - PAD.b;
    const maxV = Math.max(10, ...rows.map(r => r.open || 0));
    const niceMax = Math.ceil(maxV / 10) * 10;
    const y = v => PAD.t + plotH - (v / niceMax) * plotH;

    svg.setAttribute('width', W);
    svg.setAttribute('height', H);
    svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
    svg.setAttribute('aria-label', t('fc_heading'));
    svg.replaceChildren();

    const defs = svgEl('defs');
    // The forecast bars wear a hatch so a projected number is never mistaken for a
    // measured one, even in a screenshot with the legend cropped off.
    defs.innerHTML =
      '<pattern id="fcHatch" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">' +
      '<line x1="0" y1="0" x2="0" y2="5" stroke="var(--surface-1)" stroke-width="2" stroke-opacity=".6"/></pattern>';
    const clip = svgEl('clipPath', { id: 'fcPlotClip' });
    clip.appendChild(svgEl('rect', { x: PAD.l, y: PAD.t - 10, width: W - PAD.l - PAD.r, height: plotH + 10 }));
    defs.appendChild(clip);
    svg.appendChild(defs);

    for (let i = 0; i <= 4; i++) {
      const v = Math.round(niceMax * i / 4);
      svg.appendChild(svgEl('line', { x1: PAD.l, x2: W - PAD.r, y1: y(v), y2: y(v),
        stroke: 'var(--grid)', 'stroke-width': 1 }));
      const tx = svgEl('text', { x: PAD.l - 7, y: y(v) + 4, 'text-anchor': 'end',
        fill: 'var(--muted)', 'font-size': 11 });
      tx.textContent = v;
      svg.appendChild(tx);
    }

    rows.forEach((row, i) => {
      if (row.kind === 'none') return;
      const x = PAD.l + i * (BAR_W + GAP) + GAP / 2;
      if (row.segs && row.segs.length) {
        let acc = 0;
        row.segs.forEach(s => {
          if (s.n <= 0.01) { acc += s.n; return; }
          const yTop = y(acc + s.n), h = Math.max(1, y(acc) - yTop - SEG_GAP);
          // The week in progress is drawn faded: it is a real measurement, but of a
          // week that is only part-way through, so it must not read as a finished one —
          // least of all when it sits next to a completed week with the same total.
          svg.appendChild(svgEl('rect', { x, y: yTop, width: BAR_W, height: h, rx: 3,
            fill: s.color, opacity: row.partial ? .45 : undefined }));
          if (row.kind === 'forecast') {
            svg.appendChild(svgEl('rect', { x, y: yTop, width: BAR_W, height: h, rx: 3, fill: 'url(#fcHatch)' }));
          }
          acc += s.n;
        });
        if (row.partial) {
          svg.appendChild(svgEl('rect', { x: x - 1, y: y(row.open) - 1, width: BAR_W + 2,
            height: Math.max(2, y(0) - y(row.open) + 1), rx: 4, fill: 'none',
            stroke: 'var(--text-secondary)', 'stroke-width': 1, 'stroke-dasharray': '3 2', opacity: .7 }));
        }
      } else {
        // This week was snapshotted before the chosen dimension was recorded. One
        // honest grey total beats inventing a split.
        const yTop = y(row.open);
        svg.appendChild(svgEl('rect', { x, y: yTop, width: BAR_W, height: Math.max(1, y(0) - yTop),
          rx: 3, fill: 'var(--grid)', opacity: row.partial ? .5 : undefined }));
        if (row.partial) {
          svg.appendChild(svgEl('rect', { x: x - 1, y: yTop - 1, width: BAR_W + 2,
            height: Math.max(2, y(0) - yTop + 1), rx: 4, fill: 'none',
            stroke: 'var(--text-secondary)', 'stroke-width': 1, 'stroke-dasharray': '3 2', opacity: .7 }));
        }
      }

      const measuredBar = row.kind === 'actual' || row.kind === 'current';
      if (measuredBar || i % 2 === 0) {
        const lab = svgEl('text', { x: x + BAR_W / 2, y: y(row.open) - 6, 'text-anchor': 'middle',
          fill: measuredBar ? 'var(--text-primary)' : 'var(--muted)',
          'font-size': 10, 'font-weight': measuredBar ? 600 : 400 });
        lab.textContent = Math.round(row.open);
        svg.appendChild(lab);
      }

      const xt = svgEl('text', { x: x + BAR_W / 2, y: H - PAD.b + 15, 'text-anchor': 'middle',
        fill: row.partial ? 'var(--text-secondary)' : 'var(--muted)', 'font-size': 10,
        'font-weight': row.partial ? 600 : 400 });
      xt.textContent = row.wk.short;
      svg.appendChild(xt);
      if (row.partial) {
        const tag = svgEl('text', { x: x + BAR_W / 2, y: PAD.t + plotH + 1, 'text-anchor': 'middle',
          fill: 'var(--text-secondary)', 'font-size': 8.5 });
        tag.textContent = t('fc_inprogress_tag');
        svg.appendChild(tag);
      }
      if (i === 0 || row.wk.month !== rows[i - 1].wk.month) {
        const mt = svgEl('text', { x: x + BAR_W / 2, y: H - PAD.b + 30, 'text-anchor': 'middle',
          fill: 'var(--text-secondary)', 'font-size': 10, 'font-weight': 600 });
        mt.textContent = row.wk.my + '-' + String(row.wk.month).padStart(2, '0');
        svg.appendChild(mt);
      }

      const hit = svgEl('rect', { x: x - GAP / 2, y: PAD.t, width: BAR_W + GAP, height: plotH, fill: 'transparent' });
      hit.addEventListener('mousemove', e => fcShowTip(e, row, dim));
      hit.addEventListener('mouseleave', fcHideTip);
      svg.appendChild(hit);
    });

    // Both flows are counts of bugs per week, so they share the bars' axis — this is
    // one scale, not a second one. Over the measured weeks they carry what really
    // happened; past the divider, what the scenario demands. The step between is the
    // gap between the plan and the team's current pace.
    // Both lines cross the stacked bars, and every hue in the categorical palette is
    // already spoken for by one dimension or another — so contrast cannot come from
    // hue alone. Each line is drawn twice: a wide casing in the card's own background
    // colour, then the coloured stroke on top. That keeps it legible over an orange
    // bar, a blue one, or the empty plot, in either theme.
    [['arr', 'var(--flow-arr)', '5 3'], ['clo', 'var(--flow-clo)', null]].forEach(([key, col, dash]) => {
      const pts = rows.map((r, i) => r[key] == null ? null
        : { x: PAD.l + i * (BAR_W + GAP) + GAP / 2 + BAR_W / 2, y: y(r[key]), r }).filter(Boolean);
      if (pts.length < 2) return;
      const d = pts.map(p => `${p.x},${p.y}`).join(' ');
      svg.appendChild(svgEl('polyline', { points: d, fill: 'none', stroke: 'var(--surface-1)',
        'stroke-width': 5.5, 'stroke-linejoin': 'round', 'stroke-linecap': 'round',
        opacity: .9, 'clip-path': 'url(#fcPlotClip)' }));
      svg.appendChild(svgEl('polyline', { points: d, fill: 'none', stroke: col, 'stroke-width': 2.5,
        'stroke-linejoin': 'round', 'stroke-linecap': 'round',
        'stroke-dasharray': dash || undefined, 'clip-path': 'url(#fcPlotClip)' }));
      pts.filter(p => p.r.measuredFlow).forEach(p => {
        svg.appendChild(svgEl('rect', { x: p.x - 3.5, y: p.y - 3.5, width: 7, height: 7,
          fill: col, stroke: 'var(--surface-1)', 'stroke-width': 2 }));
      });
    });

    // The frozen plan. Unlike the live scenario this does not re-anchor each week, so
    // the distance between it and the bars is the drift since the day it was frozen —
    // the accumulated track record, not a one-week reading.
    const base = FORECAST_BASELINE.active;
    const basePts = [];
    if (base && base.weeks) {
      rows.forEach((r, i) => {
        const v = base.weeks[r.wk.tag];
        if (v == null) return;
        basePts.push({ x: PAD.l + i * (BAR_W + GAP) + GAP / 2 + BAR_W / 2, y: y(v), v, r });
      });
    }
    if (basePts.length > 1) {
      const d = basePts.map(p => `${p.x},${p.y}`).join(' ');
      svg.appendChild(svgEl('polyline', { points: d, fill: 'none', stroke: 'var(--surface-1)',
        'stroke-width': 5, 'stroke-linecap': 'round', opacity: .9, 'clip-path': 'url(#fcPlotClip)' }));
      svg.appendChild(svgEl('polyline', { points: d, fill: 'none', stroke: 'var(--text-primary)',
        'stroke-width': 2, 'stroke-dasharray': '6 4', opacity: .85, 'clip-path': 'url(#fcPlotClip)' }));
      // Every measured week carries its own gap against the plan. These do not cancel
      // out week to week: the bar is a stock, so a gap already contains everything that
      // drifted before it.
      basePts.forEach(p => {
        if (p.r.kind !== 'actual' && p.r.kind !== 'current') return;
        svg.appendChild(svgEl('circle', { cx: p.x, cy: p.y, r: 2.6,
          fill: 'var(--surface-1)', stroke: 'var(--text-primary)', 'stroke-width': 1.4 }));
        const gap = Math.round(p.r.open) - Math.round(p.v);
        if (!gap) return;
        const above = p.v > p.r.open;
        const tx = svgEl('text', { x: p.x, y: p.y + (above ? -8 : 15), 'text-anchor': 'middle',
          fill: gap > 0 ? 'var(--series-red)' : 'var(--series-green)',
          'font-size': 9.5, 'font-weight': 700 });
        tx.textContent = (gap > 0 ? '+' : '−') + Math.abs(gap);
        svg.appendChild(tx);
      });
    }

    // Without a baseline the only comparison available is the week in progress against
    // the live scenario. Once a baseline exists the line above covers that week too, so
    // this rule would be a second black mark meaning something different — drop it.
    const trackedPts = rows.map((r, i) => (r.kind === 'current' && r.target != null)
      ? { x: PAD.l + i * (BAR_W + GAP) + GAP / 2 + BAR_W / 2, y: y(r.target), r, i } : null).filter(Boolean);

    // More than one measured week past the anchor: draw the plan as a line over those
    // bars, same language as a frozen baseline. It stops at the divider — past it the
    // hatched bars already ARE the plan, so continuing the line would just trace them.
    if (!basePts.length && trackedPts.length > 1) {
      const d = trackedPts.map(p => `${p.x},${p.y}`).join(' ');
      svg.appendChild(svgEl('polyline', { points: d, fill: 'none', stroke: 'var(--surface-1)',
        'stroke-width': 5, 'stroke-linecap': 'round', opacity: .9, 'clip-path': 'url(#fcPlotClip)' }));
      svg.appendChild(svgEl('polyline', { points: d, fill: 'none', stroke: 'var(--text-primary)',
        'stroke-width': 2, 'stroke-dasharray': '6 4', opacity: .85, 'clip-path': 'url(#fcPlotClip)' }));
      trackedPts.forEach(p => {
        svg.appendChild(svgEl('circle', { cx: p.x, cy: p.y, r: 2.6,
          fill: 'var(--surface-1)', stroke: 'var(--text-primary)', 'stroke-width': 1.4 }));
        const gap = Math.round(p.r.open) - Math.round(p.r.target);
        if (!gap) return;
        const above = p.r.target > p.r.open;
        const tx = svgEl('text', { x: p.x, y: p.y + (above ? -8 : 15), 'text-anchor': 'middle',
          fill: gap > 0 ? 'var(--series-red)' : 'var(--series-green)', 'font-size': 9.5, 'font-weight': 700 });
        tx.textContent = (gap > 0 ? '+' : '−') + Math.abs(gap);
        svg.appendChild(tx);
      });
    } else if (!basePts.length && trackedPts.length === 1) {
      const i = trackedPts[0].i;
      const row = rows[i];
      if (row && row.target != null) {
        const x = PAD.l + i * (BAR_W + GAP) + GAP / 2;
        const yT = y(row.target);
        svg.appendChild(svgEl('line', { x1: x - 5, x2: x + BAR_W + 5, y1: yT, y2: yT,
          stroke: 'var(--text-primary)', 'stroke-width': 2.5 }));
        const d = Math.round(row.open) - Math.round(row.target);
        // Centred over the bar, never hung off its right edge — the next bar starts 10px
        // away and a side label lands on top of it. It clears whichever of the two marks
        // sits higher: the target rule, or the bar's own total.
        const topY = Math.min(yT, y(row.open) - 12);
        const lab = svgEl('text', { x: x + BAR_W / 2, y: topY - 7, 'text-anchor': 'middle',
          'font-size': 9.5 });
        const a1 = svgEl('tspan', { fill: 'var(--text-secondary)' });
        a1.textContent = t('fc_target_tag', Math.round(row.target)) + ' ';
        const a2 = svgEl('tspan', { 'font-weight': 700,
          fill: d > 0 ? 'var(--series-red)' : d < 0 ? 'var(--series-green)' : 'var(--muted)' });
        a2.textContent = (d > 0 ? '+' : d < 0 ? '−' : '±') + Math.abs(d);
        lab.appendChild(a1); lab.appendChild(a2);
        svg.appendChild(lab);
      }
    }

    // A short tie from the top of the last measured bar across to the first scenario
    // bar: the scenario is anchored on today's real number, and this is the only mark
    // on the chart that says so.
    {
      const anchorRow = rows[cut], next = rows[cut + 1];
      const nextPlan = next && (next.kind === 'current' ? next.target : next.open);
      if (anchorRow && anchorRow.open != null && nextPlan != null) {
        const x1 = PAD.l + cut * (BAR_W + GAP) + GAP / 2 + BAR_W;
        const x2 = PAD.l + (cut + 1) * (BAR_W + GAP) + GAP / 2 + (next.kind === 'current' ? -5 : 0);
        svg.appendChild(svgEl('line', { x1, x2, y1: y(anchorRow.open), y2: y(nextPlan),
          stroke: 'var(--text-secondary)', 'stroke-width': 1.5, opacity: .55 }));
      }
    }

    const cutX = PAD.l + (cut + 1) * (BAR_W + GAP);
    svg.appendChild(svgEl('line', { x1: cutX, x2: cutX, y1: PAD.t - 6, y2: y(0),
      stroke: 'var(--muted)', 'stroke-width': 1, 'stroke-dasharray': '3 3' }));
    // With the anchor set to the very first week there is almost nothing left of the
    // plot to the divider, and this label lands on the y-axis numbers. Drop it rather
    // than overlap them; the divider itself still reads.
    if (cutX - PAD.l > 46) {
      const l1 = svgEl('text', { x: cutX - 4, y: PAD.t + 4, 'text-anchor': 'end', fill: 'var(--muted)', 'font-size': 10 });
      l1.textContent = t('fc_cut_left');
      svg.appendChild(l1);
    }
    const l2 = svgEl('text', { x: cutX + 4, y: PAD.t + 4, fill: 'var(--muted)', 'font-size': 10 });
    l2.textContent = t('fc_cut_right');
    svg.appendChild(l2);
    svg.appendChild(svgEl('line', { x1: PAD.l, x2: W - PAD.r, y1: y(0), y2: y(0),
      stroke: 'var(--border)', 'stroke-width': 1 }));

    drawLegend(rows, dim);
    drawTable(rows, dim);
    drawNarrative(rows, sc, dim);
  }

  function drawLegend(rows, dim) {
    // Only the groups actually on screen, in the dimension's own fixed order — a
    // legend entry for a group with no bugs is noise.
    const seen = new Map();
    rows.forEach(r => (r.segs || []).forEach(s => { if (s.n > 0.01) seen.set(s.key, s); }));
    const order = dim.order.filter(k => seen.has(k)).concat([...seen.keys()].filter(k => !dim.order.includes(k)));
    // Today's count beside each label. A group holding 2 of 82 is a sliver the eye
    // cannot measure off the bar, and that is exactly the group worth reading.
    const today = {};
    BUGS.filter(r => !r.done).forEach(r => { const k = dim.keyOf(r); today[k] = (today[k] || 0) + 1; });
    document.getElementById('fcLegend').innerHTML =
      order.map(k => `<span><i class="fc-sw" style="background:${seen.get(k).color}"></i>${esc(seen.get(k).label)}` +
        (today[k] ? ` <b style="font-weight:600">${today[k]}</b>` : '') + `</span>`).join('') +
      `<i class="fc-divider"></i>` +
      `<span><svg width="22" height="10" style="overflow:visible"><line x1="0" y1="5" x2="22" y2="5" stroke="var(--flow-arr)" stroke-width="2.5" stroke-dasharray="5 3"/><rect x="8" y="1.5" width="7" height="7" fill="var(--flow-arr)" stroke="var(--surface-1)" stroke-width="2"/></svg>${esc(t('fc_lg_arr'))}</span>` +
      `<span><svg width="22" height="10" style="overflow:visible"><line x1="0" y1="5" x2="22" y2="5" stroke="var(--flow-clo)" stroke-width="2.5"/><rect x="8" y="1.5" width="7" height="7" fill="var(--flow-clo)" stroke="var(--surface-1)" stroke-width="2"/></svg>${esc(t('fc_lg_clo'))}</span>` +
      (rows.some(r => r.partial) ? `<span><i class="fc-sw" style="background:var(--text-secondary);opacity:.45;outline:1px dashed var(--text-secondary);outline-offset:1px"></i>${esc(t('fc_lg_partial'))}</span>` : '') +
      `<span><i class="fc-sw fc-hatch"></i>${esc(t('fc_lg_forecast'))}</span>` +
      (FORECAST_BASELINE.active
        ? `<span><svg width="22" height="10" style="overflow:visible"><line x1="0" y1="5" x2="22" y2="5" stroke="var(--text-primary)" stroke-width="2" stroke-dasharray="6 4" opacity=".85"/><circle cx="11" cy="5" r="2.6" fill="var(--surface-1)" stroke="var(--text-primary)" stroke-width="1.4"/></svg>${esc(t('fc_lg_baseline'))}</span>`
        : rows.some(r => r.kind === 'current')
        ? `<span><svg width="22" height="10"><line x1="0" y1="5" x2="22" y2="5" stroke="var(--text-primary)" stroke-width="2.5"/></svg>${esc(t('fc_lg_target'))}</span>` : '');
  }

  function drawTable(rows, dim) {
    const seen = new Map();
    rows.forEach(r => (r.segs || []).forEach(s => { if (s.n > 0.01) seen.set(s.key, s); }));
    const order = dim.order.filter(k => seen.has(k)).concat([...seen.keys()].filter(k => !dim.order.includes(k)));
    document.getElementById('fcTable').innerHTML =
      `<thead><tr><th>${esc(t('fc_th_week'))}</th><th>${esc(t('fc_th_kind'))}</th>` +
      order.map(k => `<th>${esc(seen.get(k).label)}</th>`).join('') +
      `<th>${esc(t('fc_th_total'))}</th></tr></thead><tbody>` +
      rows.filter(r => r.kind !== 'none').map(r => {
        const by = {};
        (r.segs || []).forEach(s => { by[s.key] = s.n; });
        return `<tr><td>${esc(r.wk.tag)}</td><td>${esc(r.kind === 'forecast' ? t('fc_forecast')
          : r.partial ? t('fc_actual_partial') : t('fc_actual'))}</td>` +
          order.map(k => `<td>${r.segs ? Math.round(by[k] || 0) : '—'}</td>`).join('') +
          `<td>${Math.round(r.open)}</td></tr>`;
      }).join('') + '</tbody>';
  }

  function drawNarrative(rows, sc, dim) {
    const peakWeek = rows.reduce((best, r) =>
      (r.kind === 'forecast' && r.open > (best ? best.open : -1)) ? r : best, null);
    const futureArr = Math.round(sc.arr.reduce((a, b) => a + b, 0));
    const ratio = rateClo > 0 ? (sc.peakClosure / rateClo).toFixed(1) : null;
    const cur = rows.find(r => r.kind === 'current');
    const noSplit = rows.some(r => (r.kind === 'actual' || r.kind === 'current') && !r.segs);

    document.getElementById('fcNarrative').innerHTML =
      t('fc_narr_scenario', st.start, allWeeks[st.peak].tag, st.peakRate, allWeeks[st.zero].tag,
        Math.round(sc.work), Math.round(anchorOpen), futureArr) +
      '<br>' + t('fc_narr_capacity', Math.round(sc.peakClosure), rateClo, ratio) +
      '<br>' + t('fc_narr_peak', peakWeek ? peakWeek.wk.tag : '—', peakWeek ? Math.round(peakWeek.open) : '—') +
      (() => {
        const base = FORECAST_BASELINE.active;
        if (!base || !base.weeks) return '<br>' + t('fc_narr_nobaseline');
        const pts = rows.filter(r => (r.kind === 'actual' || r.kind === 'current') && base.weeks[r.wk.tag] != null)
          .map(r => ({ wk: r.wk.tag, gap: Math.round(r.open) - Math.round(base.weeks[r.wk.tag]) }));
        const latest = pts[pts.length - 1];
        const worst = pts.reduce((a, p) => (!a || Math.abs(p.gap) > Math.abs(a.gap)) ? p : a, null);
        return '<br>' + t('fc_narr_baseline', (base.frozen_at || '').slice(0, 10), base.frozen_by || '?',
          base.params ? base.params.start : '?', base.params ? base.params.peak_week : '?',
          base.params ? base.params.peak_rate : '?', base.params ? base.params.zero_week : '?') +
          (latest ? '<br>' + t('fc_narr_baseline_gap', latest.wk, Math.abs(latest.gap),
            latest.gap > 0 ? t('fc_dir_behind') : latest.gap < 0 ? t('fc_dir_ahead') : t('fc_dir_level'),
            pts.length, worst ? worst.wk : '—', worst ? (worst.gap > 0 ? '+' : '−') + Math.abs(worst.gap) : '—',
            rows.some(r => r.kind === 'current' && r.wk.tag === latest.wk)) : '');
      })() +
      (!FORECAST_BASELINE.active
        ? (() => {
            const tracked = rows.filter(r => r.kind === 'current' && r.target != null)
              .map(r => ({ wk: r.wk.tag, partial: r.partial,
                           gap: Math.round(r.open) - Math.round(r.target),
                           target: Math.round(r.target), open: Math.round(r.open) }));
            if (!tracked.length) return '';
            if (tracked.length === 1) {
              const c = tracked[0], d = c.gap;
              return '<br>' + t('fc_narr_current', c.wk, c.target, c.open, Math.abs(d),
                d > 0 ? t('fc_narr_behind') : d < 0 ? t('fc_narr_ahead') : t('fc_narr_ontrack'));
            }
            const latest = tracked[tracked.length - 1];
            const worst = tracked.reduce((a, p) => (!a || Math.abs(p.gap) > Math.abs(a.gap)) ? p : a, null);
            const mae = (tracked.reduce((a, p) => a + Math.abs(p.gap), 0) / tracked.length).toFixed(1);
            return '<br>' + t('fc_narr_tracked', allWeeks[cut].tag, tracked.length, mae,
              latest.wk, Math.abs(latest.gap),
              latest.gap > 0 ? t('fc_dir_behind') : latest.gap < 0 ? t('fc_dir_ahead') : t('fc_dir_level'),
              latest.partial, worst.wk, (worst.gap > 0 ? '+' : '−') + Math.abs(worst.gap));
          })()
        : '') +
      '<br>' + t('fc_narr_mix', dim.label) +
      (noSplit ? '<br>' + t('fc_narr_nosplit', dim.label) : '');
  }

  syncControls();
  draw();
}

// One tooltip element, created on demand and reused — a card that redraws on every
// slider move should not leak a node per hover.
function fcTipEl() {
  let el = document.getElementById('fcTip');
  if (!el) {
    el = document.createElement('div');
    el.id = 'fcTip';
    el.className = 'fc-tip';
    document.body.appendChild(el);
  }
  return el;
}
function fcHideTip() { fcTipEl().style.opacity = 0; }
function fcShowTip(e, row, dim) {
  const tip = fcTipEl();
  const head = `${esc(row.wk.tag)} <span style="color:var(--muted);font-weight:400">` +
    (row.kind === 'forecast' ? esc(t('fc_forecast'))
      : (row.partial ? esc(t('fc_actual_partial')) : esc(t('fc_actual'))) + ' · ' + esc(row.date)) + '</span>';
  let body = row.segs && row.segs.length
    ? row.segs.filter(s => s.n > 0.4).map(s =>
        `<div class="r"><span><i class="fc-sw" style="background:${s.color}"></i>${esc(s.label)}</span><b>${Math.round(s.n)}</b></div>`).join('')
    : `<div class="r" style="color:var(--muted)"><span>${esc(t('fc_tip_nosplit'))}</span></div>`;
  let extra = '';
  if (row.kind === 'current' && row.target != null) {
    const d = Math.round(row.open) - Math.round(row.target);
    extra += `<div class="r"><span>${esc(t('fc_tip_target'))}</span><b>${Math.round(row.target)}</b></div>` +
      `<div class="r"><span>${esc(d > 0 ? t('fc_tip_gap_more') : d < 0 ? t('fc_tip_gap_less') : t('fc_tip_gap_same'))}</span>` +
      `<b style="color:${d > 0 ? 'var(--series-red)' : d < 0 ? 'var(--series-green)' : 'var(--muted)'}">` +
      `${d > 0 ? '+' : d < 0 ? '−' : '±'}${Math.abs(d)}</b></div>` +
      (row.partial ? `<div class="r" style="color:var(--muted)"><span>${esc(t('fc_tip_partial_note'))}</span></div>` : '');
  }
  if (row.arr != null) {
    extra += (row.kind === 'forecast' && row.prevOpen != null
      ? `<div class="r"><span>${esc(t('fc_tip_carry'))}</span><b>${Math.round(row.prevOpen)}</b></div>` : '') +
      `<div class="r"><span>${esc(row.kind === 'actual' ? t('fc_tip_arr_real') : t('fc_tip_arr_plan'))}</span><b>+${Math.round(row.arr)}</b></div>` +
      `<div class="r"><span>${esc(row.kind === 'actual' ? t('fc_tip_clo_real') : t('fc_tip_clo_plan'))}</span><b>−${Math.round(row.clo)}</b></div>`;
  }
  tip.innerHTML = `<h4>${head}</h4>${body}` +
    `<div class="r" style="margin-top:4px;border-top:1px solid var(--grid);padding-top:4px"><span>${esc(t('fc_th_total'))}</span><b>${Math.round(row.open)}</b></div>` + extra;
  tip.style.opacity = 1;
  const r = tip.getBoundingClientRect();
  tip.style.left = Math.min(window.innerWidth - r.width - 10, e.clientX + 14) + 'px';
  tip.style.top = Math.max(8, e.clientY - r.height - 10) + 'px';
}

const LABEL_BUCKETS = ['ASW-R2', 'ASW-R3 (不含CPAA 0830)', 'CPAA0830', '三者皆無'];
const LABEL_BUCKET_COLORS = {
  'ASW-R2': 'var(--series-cp)',
  'ASW-R3 (不含CPAA 0830)': 'var(--series-ipod)',
  'CPAA0830': 'var(--warning)',
  '三者皆無': 'var(--muted)',
};

function renderLabelBarsFor(swe) {
  const el = document.getElementById('labelBars-' + swe);
  const notDone = DATA.filter(r => !r.done && r.swe === swe);
  const total = notDone.length;
  document.getElementById('labelBarsCaption-' + swe).textContent =
    `在 ${total} 張未完成的 ${swe} 票中,依標籤分類的票數(每張票只計入一類,依 ASW-R2 → ASW-R3(不含CPAA 0830) → CPAA0830 → 三者皆無 的優先順序判斷)`;
  const rows = LABEL_BUCKETS.map(name => ({
    name,
    count: notDone.filter(r => r.labelBucket === name).length,
    color: LABEL_BUCKET_COLORS[name],
  }));
  rows.forEach(row => {
    const pct = total ? Math.round(row.count / total * 100) : 0;
    const div = document.createElement('div');
    div.className = 'bar-row';
    div.innerHTML = `
      <div class="name">${row.name}</div>
      <div class="bar-track"><div class="bar-fill" style="width:${Math.max(pct,3)}%; background:${row.color}"><span>${pct}%</span></div></div>
      <div class="bar-count">${row.count}</div>
    `;
    el.appendChild(div);
  });
}
function renderLabelBars() {
  renderLabelBarsFor('SWE3');
  renderLabelBarsFor('SWE5');
}

const SUBFEATURE_GROUPS = [
  { feature: 'CarPlay', elId: 'CarPlay', color: 'var(--series-cp)' },
  { feature: 'Android Auto', elId: 'AndroidAuto', color: 'var(--series-aa)' },
  { feature: 'iPod', elId: 'iPod', color: 'var(--series-ipod)' },
];

function stripGroupPrefix(name) {
  if (name === '未分類') return name;
  const idx = name.indexOf('_');
  return idx === -1 ? name : name.slice(idx + 1);
}

const sortCollator = new Intl.Collator('zh-Hant', { numeric: true, sensitivity: 'base' });
function sortRows(rows, key, dir) {
  if (!key) return rows;
  const sorted = rows.slice().sort((a, b) => {
    let va = a[key], vb = b[key];
    if (typeof va === 'boolean' || typeof vb === 'boolean') {
      va = va ? 1 : 0;
      vb = vb ? 1 : 0;
      return va - vb;
    }
    if (va === null || va === undefined) va = '';
    if (vb === null || vb === undefined) vb = '';
    if (typeof va === 'number' && typeof vb === 'number') return va - vb;
    return sortCollator.compare(String(va), String(vb));
  });
  return dir === 'desc' ? sorted.reverse() : sorted;
}

function attachSortHandlers(theadEl, sortState, renderFn) {
  const ths = theadEl.querySelectorAll('th[data-sort]');
  ths.forEach(th => {
    th.addEventListener('click', () => {
      const key = th.dataset.sort;
      if (sortState.key === key) {
        sortState.dir = sortState.dir === 'asc' ? 'desc' : 'asc';
      } else {
        sortState.key = key;
        sortState.dir = 'asc';
      }
      ths.forEach(t => t.classList.remove('sort-asc', 'sort-desc'));
      th.classList.add(sortState.dir === 'asc' ? 'sort-asc' : 'sort-desc');
      renderFn();
    });
  });
}

function renderSubFeatureBarsFor(group) {
  const el = document.getElementById('subFeatureBars-' + group.elId);
  const notDone = DATA.filter(r => !r.done && r.feature === group.feature);
  const total = notDone.length;
  document.getElementById('subFeatureBarsCaption-' + group.elId).textContent =
    t('subfeature_caption', total, group.feature);
  const counts = {};
  notDone.forEach(r => { counts[r.subFeature] = (counts[r.subFeature] || 0) + 1; });
  const rows = Object.keys(counts)
    .map(name => ({ name: subFeatureDisplay(name), fullName: name, count: counts[name] }))
    .sort((a, b) => b.count - a.count);
  el.innerHTML = '';
  rows.forEach(row => {
    const pct = total ? Math.round(row.count / total * 100) : 0;
    const color = row.fullName === '未分類' ? 'var(--muted)' : group.color;
    const div = document.createElement('div');
    div.className = 'bar-row bar-row-pct bar-row-clickable';
    div.title = t('jump_tooltip', row.name);
    div.innerHTML = `
      <div class="name wide" title="${esc(row.name)}">${esc(row.name)}</div>
      <div class="pct-value" style="color:${color}">${pct}%</div>
      <div class="bar-count">${row.count}</div>
    `;
    div.addEventListener('click', () => jumpToSubFeature(group.feature, row.fullName));
    el.appendChild(div);
  });
}

function jumpToSubFeature(feature, fullSubFeature) {
  document.getElementById('missingFeatureFilter').value = feature;
  document.getElementById('missingSubFeatureFilter').value = fullSubFeature;
  document.getElementById('missingStatusFilter').value = 'not-done';
  document.getElementById('missingLabelFilter').value = '';
  document.getElementById('missingSweFilter').value = '';
  document.getElementById('missingAssigneeFilter').value = '';
  document.getElementById('missingSearch').value = '';
  renderMissingTable();
  document.getElementById('missingTbody').closest('section.card').scrollIntoView({ behavior: 'smooth', block: 'start' });
}
function renderSubFeatureBars() {
  SUBFEATURE_GROUPS.forEach(renderSubFeatureBarsFor);
}

const TEAM_ORDER = ['TS_FW', 'TS_CPAA', 'MDT_System', 'MDT_PM', 'MDT_App', 'MDT_Sys_QA', 'MDI_System', 'Unassigned', 'Unknown'];
// Fixed categorical hue order (never cycled) used to color the Stats tab's
// per-team Bug burndown lines; matches the palette already used for
// FEATURE_COLORS/SWE_COLORS (slots 1-3), extended with slots 4-8.
const TEAM_COLORS = {
  TS_FW: 'var(--series-cp)',
  TS_CPAA: 'var(--series-aa)',
  MDT_System: 'var(--series-ipod)',
  MDT_PM: 'var(--series-yellow)',
  MDT_App: 'var(--series-magenta)',
  MDT_Sys_QA: 'var(--series-brown)',
  MDI_System: 'var(--series-green)',
  Unassigned: 'var(--series-violet)',
  Unknown: 'var(--series-red)',
};
const SEVERITY_ORDER = ['Critical', 'Serious', 'Moderate', 'Minor', '未標示'];
const PRIORITY_ORDER = ['Critical', 'Highest', 'High', 'Medium', 'Low', 'Lowest', '未標示'];
const missingSortState = { key: '', dir: 'asc' };

function jumpToAssignee(assignee) {
  document.getElementById('missingAssigneeFilter').value = assignee;
  document.getElementById('missingFeatureFilter').value = '';
  document.getElementById('missingStatusFilter').value = 'not-done';
  document.getElementById('missingSubFeatureFilter').value = '';
  document.getElementById('missingLabelFilter').value = '';
  document.getElementById('missingSweFilter').value = '';
  document.getElementById('missingSearch').value = '';
  renderMissingTable();
  document.getElementById('missingTbody').closest('section.card').scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function renderAssigneeBars() {
  const container = document.getElementById('assigneeBarsContainer');
  container.innerHTML = '';
  const notDone = DATA.filter(r => !r.done);
  const teamsPresent = TEAM_ORDER.filter(team => notDone.some(r => effTeam(r) === team));
  teamsPresent.forEach(team => {
    const teamRows = notDone.filter(r => effTeam(r) === team);
    const total = teamRows.length;
    const counts = {};
    teamRows.forEach(r => { counts[r.assignee] = (counts[r.assignee] || 0) + 1; });
    const rows = Object.keys(counts)
      .map(name => ({ name, count: counts[name] }))
      .sort((a, b) => b.count - a.count);

    const col = document.createElement('div');
    col.style.cssText = 'flex:1 1 260px; min-width:260px; max-width:100%; overflow:hidden;';
    col.innerHTML = `
      <h3 style="margin:0 0 4px; font-size:14px;">${esc(team)}</h3>
      <p class="caption">${esc(t('assignee_caption', total))}</p>
      <div class="bars-target"></div>
    `;
    const target = col.querySelector('.bars-target');
    rows.forEach(row => {
      const pct = total ? Math.round(row.count / total * 100) : 0;
      const div = document.createElement('div');
      div.className = 'bar-row bar-row-pct bar-row-clickable';
      div.title = t('jump_tooltip_plain', row.name);
      div.innerHTML = `
        <div class="name assignee" title="${esc(row.name)}">${esc(row.name)}</div>
        <div class="pct-value" style="color:var(--series-cp)">${pct}%</div>
        <div class="bar-count">${row.count}</div>
        ${teamEditButton(row.name)}
      `;
      div.addEventListener('click', () => jumpToAssignee(row.name));
      target.appendChild(div);
    });
    container.appendChild(col);
  });

  // Capture phase: the row itself has a click handler that jumps to the assignee's
  // tickets, and it is bound to the row, so a bubbling listener here would run after it.
  // Wired once — the container survives re-renders, only its contents are replaced.
  if (!container.dataset.teamWired) {
    container.dataset.teamWired = '1';
    container.addEventListener('click', e => {
      const btn = e.target.closest('.team-edit');
      if (!btn) return;
      e.stopPropagation();
      e.preventDefault();
      openTeamEditor(btn, btn.dataset.teamEdit);
    }, true);
  }
}

function populateMissingSubFeatureFilter() {
  const sel = document.getElementById('missingSubFeatureFilter');
  while (sel.options.length > 1) sel.remove(1);
  const byFeature = {};
  DATA.forEach(r => {
    if (r.subFeature === '未分類') return;
    (byFeature[r.feature] = byFeature[r.feature] || new Set()).add(r.subFeature);
  });
  ['CarPlay', 'Android Auto', 'iPod'].forEach(feature => {
    const names = byFeature[feature];
    if (!names || !names.size) return;
    const optgroup = document.createElement('optgroup');
    optgroup.label = feature;
    Array.from(names).sort().forEach(full => {
      const opt = document.createElement('option');
      opt.value = full;
      opt.textContent = subFeatureDisplay(full);
      optgroup.appendChild(opt);
    });
    sel.appendChild(optgroup);
  });
  const uncatOpt = document.createElement('option');
  uncatOpt.value = '未分類';
  uncatOpt.textContent = t('uncategorized');
  sel.appendChild(uncatOpt);
}

function populateMissingAssigneeFilter() {
  const sel = document.getElementById('missingAssigneeFilter');
  while (sel.options.length > 1) sel.remove(1);
  const names = Array.from(new Set(DATA.map(r => r.assignee))).sort();
  names.forEach(name => {
    const opt = document.createElement('option');
    opt.value = name;
    opt.textContent = name;
    sel.appendChild(opt);
  });
}

function renderMissingTable() {
  const sweFilter = document.getElementById('missingSweFilter').value;
  const featureFilter = document.getElementById('missingFeatureFilter').value;
  const statusFilter = document.getElementById('missingStatusFilter').value;
  const labelFilter = document.getElementById('missingLabelFilter').value;
  const subFeatureFilter = document.getElementById('missingSubFeatureFilter').value;
  const assigneeFilter = document.getElementById('missingAssigneeFilter').value;
  const search = document.getElementById('missingSearch').value.toLowerCase();
  const tbody = document.getElementById('missingTbody');
  let rows = DATA;
  if (statusFilter === 'done') rows = rows.filter(r => r.done);
  if (statusFilter === 'not-done') rows = rows.filter(r => !r.done);
  if (labelFilter) rows = rows.filter(r => r.labelBucket === labelFilter);
  if (sweFilter) rows = rows.filter(r => r.swe === sweFilter);
  if (featureFilter) rows = rows.filter(r => r.feature === featureFilter);
  if (subFeatureFilter) rows = rows.filter(r => r.subFeature === subFeatureFilter);
  if (assigneeFilter) rows = rows.filter(r => r.assignee === assigneeFilter);
  if (search) rows = rows.filter(r => r.key.toLowerCase().includes(search) || r.summary.toLowerCase().includes(search));
  rows = sortRows(rows, missingSortState.key, missingSortState.dir);
  document.getElementById('missingCaption').textContent = t('missing_caption', rows.length, DATA.length);
  tbody.innerHTML = rows.length ? rows.map(r => `
    <tr>
      <td class="key"><a href="${ticketUrl(r.key)}" target="_blank">${r.key}</a></td>
      <td>${r.swe}</td>
      <td>${esc(r.feature)}</td>
      <td>${esc(subFeatureDisplay(r.subFeature))}</td>
      <td>${esc(r.assignee)}</td>
      <td>${statusBadge(r)}</td>
      <td>${esc(labelBucketText(r.labelBucket))}</td>
      <td>${esc(r.summary)}</td>
    </tr>
  `).join('') : `<tr><td colspan="8" class="empty-state">${esc(t('empty_state'))}</td></tr>`;
}

// --- Per-ticket comments on the Bug list -----------------------------------------
// Free-text notes against a Jira key — "reproduced on R6", "waiting on Harman", the
// things that never make it into Jira itself. They live in their own file because
// dashboard_data.json is overwritten wholesale by the nightly rebuild.
//
// Each post and each delete is committed on its own, with the GET immediately before
// the PUT: two people commenting on different tickets then merge instead of
// overwriting each other, which a "save everything at the end" button cannot promise.
const GITHUB_BUG_COMMENTS_PATH = 'bug_comments.json';
const GITHUB_BUG_COMMENTS_RAW = `https://raw.githubusercontent.com/${GITHUB_REPO}/main/${GITHUB_BUG_COMMENTS_PATH}`;

function bugComments(key) { return BUG_COMMENTS.comments[key] || []; }

// Every comment carries an id so a delete can name exactly one, rather than trusting
// a position in a list somebody else may have appended to in the meantime.
function bugCommentId() {
  return Date.now().toString(36) + Math.random().toString(36).slice(2, 7);
}

async function refreshBugComments() {
  try {
    const resp = await fetch(GITHUB_BUG_COMMENTS_RAW + '?t=' + Date.now(), { cache: 'no-store' });
    if (!resp.ok) return;
    const fresh = await resp.json();
    if (!fresh || typeof fresh !== 'object') return;
    // raw.githubusercontent is CDN-cached, so it can still be serving the pre-commit
    // copy right after someone posts. Anything older than what we hold is ignored.
    if (BUG_COMMENTS.updated_at &&
        (!fresh.updated_at || new Date(fresh.updated_at) < new Date(BUG_COMMENTS.updated_at))) return;
    BUG_COMMENTS.comments = fresh.comments || {};
    BUG_COMMENTS.updated_at = fresh.updated_at;
    BUG_COMMENTS.updated_by = fresh.updated_by;
  } catch (e) { /* offline, or the file hasn't been created yet */ }
}

// `apply` is handed the comment map as it currently stands on GitHub and mutates it;
// whatever it leaves behind is what gets committed.
async function commitBugComments(apply, statusEl) {
  const token = getGithubToken(false);
  if (!token) { alert(t('bug_comment_need_token')); return false; }
  if (statusEl) statusEl.textContent = t('bug_comment_saving');
  try {
    const apiBase = `https://api.github.com/repos/${GITHUB_REPO}/contents/${GITHUB_BUG_COMMENTS_PATH}`;
    const getResp = await fetch(apiBase + '?ref=main&t=' + Date.now(),
      { headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' }, cache: 'no-store' });
    let sha, remote = {};
    if (getResp.ok) {
      const meta = await getResp.json();
      sha = meta.sha;
      try { remote = JSON.parse(decodeURIComponent(escape(atob((meta.content || '').replace(/\n/g, ''))))); }
      catch (e) { remote = {}; }
    } else if (getResp.status !== 404) {
      throw new Error(ghErr('GET', getResp.status));
    }
    const comments = Object.assign({}, remote.comments || {});
    apply(comments);
    const payload = {
      updated_at: new Date().toISOString(),
      updated_by: traceUserName(false) || t('notes_meta_unknown'),
      comments,
    };
    const b64 = btoa(unescape(encodeURIComponent(JSON.stringify(payload, null, 2))));
    const putResp = await fetch(apiBase, {
      method: 'PUT',
      headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json', 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: 'Update bug comments via dashboard', content: b64, sha, branch: 'main' }),
    });
    if (!putResp.ok) throw new Error(ghErr('PUT', putResp.status, (await putResp.text()).slice(0, 200)));
    BUG_COMMENTS.comments = payload.comments;
    BUG_COMMENTS.updated_at = payload.updated_at;
    BUG_COMMENTS.updated_by = payload.updated_by;
    return true;
  } catch (err) {
    if (statusEl) statusEl.textContent = '';
    alert(t('trace_save_error', String((err && err.message) || err)));
    return false;
  }
}

function bugCommentBtn(key) {
  const n = bugComments(key).length;
  return `<button type="button" class="cmt-btn${n ? ' has' : ''}" data-bug-cmt="${esc(key)}" ` +
         `title="${esc(t('bug_comment_col'))}">💬${n || ''}</button>`;
}

function bugCommentPanelHtml(key) {
  const list = bugComments(key);
  const body = list.length
    ? list.map(c => `<div class="cmt-item"><span class="body">${esc(c.text)}</span>` +
        `<span class="who">— ${esc(c.by || '?')} · ${esc((c.at || '').slice(0, 10))}</span>` +
        (c.id ? `<button type="button" class="del" data-bug-cmt-del="${esc(c.id)}" title="${esc(t('bug_comment_delete_title'))}">✕</button>` : '') +
        `</div>`).join('')
    : `<div class="cmt-item" style="color:var(--muted)">${esc(t('trace_comment_empty'))}</div>`;
  return `<div class="cmt-box" data-bug-cmt-box="${esc(key)}">
    <div class="cmt-list">${body}</div>
    <div class="cmt-form">
      <textarea data-bug-cmt-input="${esc(key)}" placeholder="${esc(t('trace_comment_placeholder'))}"></textarea>
      <button type="button" class="btn small" data-bug-cmt-post="${esc(key)}">${esc(t('trace_comment_add'))}</button>
      <span class="cmt-status" data-bug-cmt-status="${esc(key)}"></span>
    </div>
  </div>`;
}

// "GET 401" on its own tells nobody what to do. On this page the token is the only
// thing that can cause it, and it is the user's to replace, so the message says so.
function ghErr(verb, status, body) {
  const base = verb + ' ' + status + (body ? ': ' + body : '');
  if (status === 401) return base + ' \u2014 ' + t('gh_err_401');
  if (status === 403) return base + ' \u2014 ' + t('gh_err_403');
  return base;
}

// Size an open comment panel to the visible width of its scroller. Without this the
// panel inherits the full width of a table that is wider than the window, and the Send
// button ends up somewhere off to the right where nobody can click it.
function fitCommentBox(box) {
  if (!box) return;
  const wrap = box.closest('.table-wrap');
  if (!wrap) return;
  const set = () => { box.style.width = wrap.clientWidth + 'px'; };
  set();
  if (typeof ResizeObserver !== 'function') return;
  const ro = new ResizeObserver(() => { box.isConnected ? set() : ro.disconnect(); });
  ro.observe(wrap);
}

function renderBugPanel() {
  const panel = document.getElementById('panel-Bug');
  const done = BUGS.filter(r => r.done).length;
  const total = BUGS.length;
  const pct = total ? Math.round(done / total * 100) : 0;
  panel.innerHTML = `
    ${BUG_TAB_NOTES.cardHtml()}
    <div class="stat-row" id="bugPriorityTiles"></div>
    <section class="card">
      <h2>${esc(t('bug_assignee_heading'))}</h2>
      <p class="caption">${esc(t('team_map_note'))}</p>
      <div id="bugAssigneeBarsContainer" style="display:grid; grid-template-columns:repeat(auto-fill, minmax(260px, 1fr)); gap:24px;"></div>
    </section>
    <section class="card">
      <h2>${esc(t('bug_list_heading'))}</h2>
      <p class="caption" id="bugMissingCaption"></p>
      <div class="filters">
        <select id="bugFeatureFilter">
          <option value="">${esc(t('all_feature'))}</option>
          <option value="CarPlay">CarPlay</option>
          <option value="Android Auto">Android Auto</option>
          <option value="iPod">iPod</option>
        </select>
        <select id="bugStatusFilter">
          <option value="">${esc(t('all_status'))}</option>
          <option value="done">${esc(t('status_done'))}</option>
          <option value="not-done">${esc(t('status_not_done'))}</option>
        </select>
        <select id="bugSubFeatureFilter">
          <option value="">${esc(t('all_subfeature'))}</option>
        </select>
        <select id="bugTeamFilter">
          <option value="">${esc(t('all_team'))}</option>
        </select>
        <select id="bugAssigneeFilter">
          <option value="">${esc(t('all_assignee'))}</option>
        </select>
        <select id="bugSeverityFilter">
          <option value="">${esc(t('all_severity'))}</option>
        </select>
        <select id="bugPriorityFilter">
          <option value="">${esc(t('all_priority'))}</option>
        </select>
        <select id="bugAgeFilter">
          <option value="">${esc(t('bug_age_filter_all'))}</option>
          <option value="0-7">${esc(t('bug_age_0_7'))}</option>
          <option value="8-14">${esc(t('bug_age_8_14'))}</option>
          <option value="15-30">${esc(t('bug_age_15_30'))}</option>
          <option value="30+">${esc(t('bug_age_30_plus'))}</option>
        </select>
        <input type="text" id="bugSearch" placeholder="${esc(t('search_placeholder'))}">
        <label class="chk"><input type="checkbox" id="bugCommentedOnly">${esc(t('bug_comment_only'))}</label>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr>
            <th class="cmt-col" title="${esc(t('bug_comment_col'))}">💬</th>
            <th data-sort="key">Key</th><th data-sort="feature">${esc(t('th_feature'))}</th><th data-sort="subFeature">${esc(t('th_subfeature'))}</th>
            <th data-sort="assignee">${esc(t('th_assignee'))}</th><th data-sort="severity">${esc(t('th_severity'))}</th><th data-sort="priority">${esc(t('th_priority'))}</th><th data-sort="status">${esc(t('th_status'))}</th>
            <th data-sort="summary">${esc(t('th_summary'))}</th>
          </tr></thead>
          <tbody id="bugTbody"></tbody>
        </table>
      </div>
    </section>
  `;

  BUG_TAB_NOTES.mount();

  const featureSel = document.getElementById('bugFeatureFilter');
  const statusSel = document.getElementById('bugStatusFilter');
  const subFeatureSel = document.getElementById('bugSubFeatureFilter');
  const teamSel = document.getElementById('bugTeamFilter');
  const assigneeSel = document.getElementById('bugAssigneeFilter');
  const severitySel = document.getElementById('bugSeverityFilter');
  const prioritySel = document.getElementById('bugPriorityFilter');
  const ageSel = document.getElementById('bugAgeFilter');
  const commentedOnly = document.getElementById('bugCommentedOnly');
  const search = document.getElementById('bugSearch');
  const tbody = document.getElementById('bugTbody');

  Array.from(new Set(BUGS.map(r => r.assignee))).sort().forEach(name => {
    const opt = document.createElement('option');
    opt.value = name;
    opt.textContent = name;
    assigneeSel.appendChild(opt);
  });

  // Busiest team first, with its count: scanning this list is usually a search for
  // where the open bugs are sitting, not for a particular name.
  (function populateBugTeamFilter() {
    const n = {};
    BUGS.forEach(r => { n[r.team] = (n[r.team] || 0) + 1; });
    Object.keys(n).sort((a, b) => n[b] - n[a] || a.localeCompare(b)).forEach(name => {
      const opt = document.createElement('option');
      opt.value = name;
      opt.textContent = `${name} (${n[name]})`;
      teamSel.appendChild(opt);
    });
  })();

  SEVERITY_ORDER.filter(s => BUGS.some(r => r.severity === s)).forEach(name => {
    const opt = document.createElement('option');
    opt.value = name;
    opt.textContent = name;
    severitySel.appendChild(opt);
  });

  PRIORITY_ORDER.filter(p => BUGS.some(r => r.priority === p)).forEach(name => {
    const opt = document.createElement('option');
    opt.value = name;
    opt.textContent = name;
    prioritySel.appendChild(opt);
  });

  (function populateBugSubFeatureFilter() {
    const byFeature = {};
    BUGS.forEach(r => {
      if (r.subFeature === '未分類') return;
      (byFeature[r.feature] = byFeature[r.feature] || new Set()).add(r.subFeature);
    });
    ['CarPlay', 'Android Auto', 'iPod'].forEach(feature => {
      const names = byFeature[feature];
      if (!names || !names.size) return;
      const optgroup = document.createElement('optgroup');
      optgroup.label = feature;
      Array.from(names).sort().forEach(full => {
        const opt = document.createElement('option');
        opt.value = full;
        opt.textContent = subFeatureDisplay(full);
        optgroup.appendChild(opt);
      });
      subFeatureSel.appendChild(optgroup);
    });
    const uncatOpt = document.createElement('option');
    uncatOpt.value = '未分類';
    uncatOpt.textContent = t('uncategorized');
    subFeatureSel.appendChild(uncatOpt);
  })();

  const bugSortState = { key: '', dir: 'asc' };

  function renderBugTable() {
    let rows = BUGS;
    if (featureSel.value) rows = rows.filter(r => r.feature === featureSel.value);
    if (statusSel.value === 'done') rows = rows.filter(r => r.done);
    if (statusSel.value === 'not-done') rows = rows.filter(r => !r.done);
    if (subFeatureSel.value) rows = rows.filter(r => r.subFeature === subFeatureSel.value);
    if (teamSel.value) rows = rows.filter(r => r.team === teamSel.value);
    if (assigneeSel.value) rows = rows.filter(r => r.assignee === assigneeSel.value);
    if (severitySel.value) rows = rows.filter(r => r.severity === severitySel.value);
    if (prioritySel.value) rows = rows.filter(r => r.priority === prioritySel.value);
    if (ageSel.value) rows = rows.filter(r => ageBucketOf(r.created) === ageSel.value);
    if (commentedOnly.checked) rows = rows.filter(r => bugComments(r.key).length);
    const q = search.value.toLowerCase();
    if (q) rows = rows.filter(r => r.key.toLowerCase().includes(q) || r.summary.toLowerCase().includes(q) || bugTagText(r.key).includes(q));
    rows = sortRows(rows, bugSortState.key, bugSortState.dir);
    document.getElementById('bugMissingCaption').textContent = t('bug_missing_caption', rows.length);
    tbody.innerHTML = rows.length ? rows.map(r => `
      <tr data-bug-row="${esc(r.key)}">
        <td class="cmt-col">${bugCommentBtn(r.key)}</td>
        <td class="key"><a href="${ticketUrl(r.key)}" target="_blank">${r.key}</a>${isNewThisWeek(r.created) ? ` <span class="badge new">${esc(t('new_badge'))}</span>` : ''}${bugFlagBadge(r.key)}</td>
        <td>${esc(r.feature)}</td>
        <td>${esc(subFeatureDisplay(r.subFeature))}</td>
        <td>${esc(r.assignee)}</td>
        <td>${esc(severityText(r.severity))}</td>
        <td>${esc(r.priority)}</td>
        <td>${bugStatusBadge(r)}</td>
        <td>${esc(r.summary)}</td>
      </tr>
    `).join('') : `<tr><td colspan="9" class="empty-state">${esc(t('empty_state'))}</td></tr>`;
  }

  // --- the comment thread that opens under a row ---------------------------------
  function bugCmtStatus(key, msg) {
    const el = tbody.querySelector(`[data-bug-cmt-status="${CSS.escape(key)}"]`);
    if (!el) return;
    el.textContent = msg;
    if (msg) setTimeout(() => { if (el.textContent === msg) el.textContent = ''; }, 1800);
  }

  // Redraws the open thread and the 💬 badge for one ticket, leaving the rest of the
  // table (and anybody's half-typed comment on another row) alone.
  function refreshBugCommentUi(key) {
    tbody.querySelectorAll(`[data-bug-cmt-box="${CSS.escape(key)}"]`).forEach(box => {
      box.outerHTML = bugCommentPanelHtml(key);
    });
    const n = bugComments(key).length;
    tbody.querySelectorAll(`[data-bug-cmt="${CSS.escape(key)}"]`).forEach(b => {
      b.textContent = '💬' + (n || '');
      b.classList.toggle('has', !!n);
    });
  }

  tbody.addEventListener('click', async e => {
    const toggle = e.target.closest('[data-bug-cmt]');
    if (toggle) {
      const tr = toggle.closest('tr');
      const next = tr.nextElementSibling;
      if (next && next.classList.contains('bug-cmt-row')) { next.remove(); return; }
      const row = document.createElement('tr');
      row.className = 'bug-cmt-row';
      row.innerHTML = `<td class="cmt-cell" colspan="9">${bugCommentPanelHtml(tr.dataset.bugRow)}</td>`;
      tr.after(row);
      fitCommentBox(row.querySelector('.cmt-box'));
      const ta = row.querySelector('textarea');
      if (ta) ta.focus();
      return;
    }

    const post = e.target.closest('[data-bug-cmt-post]');
    if (post) {
      const key = post.dataset.bugCmtPost;
      const box = post.closest('.cmt-box');
      const input = box.querySelector('textarea');
      const text = (input.value || '').trim();
      if (!text) return;
      const who = traceUserName(false) || t('notes_meta_unknown');
      const comment = { id: bugCommentId(), text, by: who, at: new Date().toISOString() };
      post.disabled = true;
      const ok = await commitBugComments(map => {
        map[key] = (map[key] || []).concat([comment]);
      }, box.querySelector('.cmt-status'));
      post.disabled = false;
      if (!ok) return;
      input.value = '';
      refreshBugCommentUi(key);
      bugCmtStatus(key, t('bug_comment_saved'));
      return;
    }

    const del = e.target.closest('[data-bug-cmt-del]');
    if (del) {
      const box = del.closest('.cmt-box');
      const key = box.dataset.bugCmtBox;
      const id = del.dataset.bugCmtDel;
      if (!confirm(t('bug_comment_delete_confirm'))) return;
      del.disabled = true;
      const ok = await commitBugComments(map => {
        const left = (map[key] || []).filter(c => c.id !== id);
        if (left.length) map[key] = left; else delete map[key];
      }, box.querySelector('.cmt-status'));
      if (!ok) { del.disabled = false; return; }
      refreshBugCommentUi(key);
      bugCmtStatus(key, t('bug_comment_saved'));
    }
  });
  [featureSel, statusSel, subFeatureSel, teamSel, assigneeSel, severitySel, prioritySel, ageSel, commentedOnly]
    .forEach(el => el.addEventListener('change', renderBugTable));
  search.addEventListener('input', renderBugTable);
  attachSortHandlers(tbody.closest('table').querySelector('thead'), bugSortState, renderBugTable);
  renderBugTable();

  // The baked-in copy is as old as the last Pages build, so pick up anything posted
  // since — but only redraw if this table is still the one on screen.
  refreshBugComments().then(() => {
    if (document.getElementById('bugTbody') === tbody) renderBugTable();
  });

  function jumpToBugPriority(priority) {
    prioritySel.value = priority;
    severitySel.value = '';
    featureSel.value = '';
    subFeatureSel.value = '';
    assigneeSel.value = '';
    statusSel.value = 'not-done';
    ageSel.value = '';
    search.value = '';
    renderBugTable();
    tbody.closest('section.card').scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  function renderBugPriorityTiles() {
    const el = document.getElementById('bugPriorityTiles');
    el.innerHTML = '';
    const makeTile = (label, subset, clickValue) => {
      const d = subset.filter(r => r.done).length;
      const total = subset.length;
      const notDone = total - d;
      const p = total ? Math.round(d / total * 100) : 0;
      const tile = document.createElement('div');
      tile.className = clickValue !== null ? 'stat-tile stat-tile-clickable' : 'stat-tile';
      tile.innerHTML = `
        <div class="label">${esc(label)}</div>
        <div class="value">${notDone}</div>
        <div class="sub">${esc(t('tile_sub', d, total, p))}</div>
        <div class="meter"><div style="width:${p}%"></div></div>
      `;
      if (clickValue !== null) tile.addEventListener('click', () => jumpToBugPriority(clickValue));
      el.appendChild(tile);
    };
    makeTile(t('bug_priority_bug_total'), BUGS, null);
    PRIORITY_ORDER.filter(p => BUGS.some(r => r.priority === p)).forEach(pri => {
      makeTile(pri, BUGS.filter(r => r.priority === pri), pri);
    });
  }
  renderBugPriorityTiles();

  function jumpToBugAssignee(assignee) {
    assigneeSel.value = assignee;
    featureSel.value = '';
    subFeatureSel.value = '';
    severitySel.value = '';
    prioritySel.value = '';
    statusSel.value = 'not-done';
    ageSel.value = '';
    search.value = '';
    renderBugTable();
    tbody.closest('section.card').scrollIntoView({ behavior: 'smooth', block: 'start' });
  }



  function renderBugAssigneeBars() {
    const container = document.getElementById('bugAssigneeBarsContainer');
    container.innerHTML = '';
    const notDone = BUGS.filter(r => !r.done);
    const teamsPresent = TEAM_ORDER.filter(team => notDone.some(r => effTeam(r) === team));
    teamsPresent.forEach(team => {
      const teamRows = notDone.filter(r => effTeam(r) === team);
      const teamTotal = teamRows.length;
      const counts = {};
      teamRows.forEach(r => { counts[r.assignee] = (counts[r.assignee] || 0) + 1; });
      const rows = Object.keys(counts)
        .map(name => ({ name, count: counts[name] }))
        .sort((a, b) => b.count - a.count);

      const col = document.createElement('div');
      col.style.cssText = 'flex:1 1 260px; min-width:260px; max-width:100%; overflow:hidden;';
      col.innerHTML = `
        <h3 style="margin:0 0 4px; font-size:14px;">${esc(team)}</h3>
        <p class="caption">${esc(t('bug_assignee_caption', teamTotal))}</p>
        <div class="bars-target"></div>
      `;
      const target = col.querySelector('.bars-target');
      rows.forEach(row => {
        const pct2 = teamTotal ? Math.round(row.count / teamTotal * 100) : 0;
        const div = document.createElement('div');
        div.className = 'bar-row bar-row-pct bar-row-clickable';
        div.title = t('jump_tooltip_plain', row.name);
        div.innerHTML = `
          <div class="name assignee" title="${esc(row.name)}">${esc(row.name)}</div>
          <div class="pct-value" style="color:var(--series-cp)">${pct2}%</div>
          <div class="bar-count">${row.count}</div>
          ${teamEditButton(row.name)}
        `;
        div.addEventListener('click', () => jumpToBugAssignee(row.name));
        target.appendChild(div);
      });
      container.appendChild(col);
    });

  // Capture phase: the row itself has a click handler that jumps to the assignee's
  // tickets, and it is bound to the row, so a bubbling listener here would run after it.
  // Wired once — the container survives re-renders, only its contents are replaced.
  if (!container.dataset.teamWired) {
    container.dataset.teamWired = '1';
    container.addEventListener('click', e => {
      const btn = e.target.closest('.team-edit');
      if (!btn) return;
      e.stopPropagation();
      e.preventDefault();
      openTeamEditor(btn, btn.dataset.teamEdit);
    }, true);
  }
  }
  renderBugAssigneeBars();
}

const AUDIO_GROUPS = ['SWE2', 'SWE3', 'SWE5', 'Bug'];
const AUDIO_GROUP_COLORS = {
  SWE2: 'var(--series-cp)',
  SWE3: 'var(--series-aa)',
  SWE5: 'var(--series-ipod)',
  Bug: 'var(--critical)',
  Other: 'var(--muted)',
};

// ===== Audio category ==============================================================
// The audio-domain classification, edited here and kept in audio_categories.json.
// Separate from the ticket data so a rebuild cannot lose it, and keyed by Jira key so
// a ticket keeps its category when the nightly fetch replaces everything else.
const GITHUB_AUDIO_CATS_PATH = 'audio_categories.json';
const GITHUB_AUDIO_CATS_RAW = `https://raw.githubusercontent.com/${GITHUB_REPO}/main/${GITHUB_AUDIO_CATS_PATH}`;

function acOf(key) { return (AUDIO_CATS.cats || {})[key] || ''; }
function acOptions() {
  // Whatever is on the stored option list, plus anything in use that is not on it —
  // an imported category never disappears just because nobody listed it.
  const used = new Set(Object.values(AUDIO_CATS.cats || {}).filter(Boolean));
  const out = (AUDIO_CATS.options || []).slice();
  [...used].sort().forEach(v => { if (!out.includes(v)) out.push(v); });
  return out;
}

async function refreshAudioCats() {
  try {
    const resp = await fetch(GITHUB_AUDIO_CATS_RAW + '?t=' + Date.now(), { cache: 'no-store' });
    if (!resp.ok) return false;
    const fresh = await resp.json();
    if (!fresh || typeof fresh !== 'object') return false;
    if (AUDIO_CATS.updated_at &&
        (!fresh.updated_at || new Date(fresh.updated_at) < new Date(AUDIO_CATS.updated_at))) return false;
    const same = JSON.stringify([AUDIO_CATS.options, AUDIO_CATS.cats])
              === JSON.stringify([fresh.options || [], fresh.cats || {}]);
    AUDIO_CATS.options = fresh.options || [];
    AUDIO_CATS.cats = fresh.cats || {};
    AUDIO_CATS.updated_at = fresh.updated_at;
    AUDIO_CATS.updated_by = fresh.updated_by;
    return !same;
  } catch (e) { /* offline, or the file does not exist yet */ }
  return false;
}

async function commitAudioCats(apply, statusEl) {
  const token = getGithubToken(false);
  if (!token) { alert(t('ac_need_token')); return false; }
  if (statusEl) statusEl.textContent = t('qna_status_saving');
  try {
    const apiBase = `https://api.github.com/repos/${GITHUB_REPO}/contents/${GITHUB_AUDIO_CATS_PATH}`;
    const getResp = await fetch(apiBase + '?ref=main&t=' + Date.now(),
      { headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' }, cache: 'no-store' });
    let sha, remote = {};
    if (getResp.ok) {
      const meta = await getResp.json();
      sha = meta.sha;
      try { remote = JSON.parse(decodeURIComponent(escape(atob((meta.content || '').replace(/\n/g, ''))))); }
      catch (e) { remote = {}; }
    } else if (getResp.status !== 404) {
      throw new Error(ghErr('GET', getResp.status));
    }
    const base = (getResp.status === 404) ? AUDIO_CATS : remote;
    const state = { options: (base.options || []).slice(), cats: Object.assign({}, base.cats || {}) };
    apply(state);
    const payload = {
      updated_at: new Date().toISOString(),
      updated_by: traceUserName(false) || t('notes_meta_unknown'),
      options: state.options,
      cats: state.cats,
    };
    const b64 = btoa(unescape(encodeURIComponent(JSON.stringify(payload, null, 1))));
    const putResp = await fetch(apiBase, {
      method: 'PUT',
      headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json', 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: 'Update audio categories via dashboard', content: b64, sha, branch: 'main' }),
    });
    if (!putResp.ok) throw new Error(ghErr('PUT', putResp.status, (await putResp.text()).slice(0, 200)));
    AUDIO_CATS.options = payload.options;
    AUDIO_CATS.cats = payload.cats;
    AUDIO_CATS.updated_at = payload.updated_at;
    AUDIO_CATS.updated_by = payload.updated_by;
    return true;
  } catch (err) {
    if (statusEl) statusEl.textContent = '';
    alert(t('trace_save_error', String((err && err.message) || err)));
    return false;
  }
}

function acSelectHtml(key) {
  const cur = acOf(key);
  const opts = acOptions();
  return `<select class="ac-sel" data-ac="${esc(key)}">` +
    `<option value=""${cur ? '' : ' selected'}>${esc(t('ac_none'))}</option>` +
    opts.map(o => `<option value="${esc(o)}"${o === cur ? ' selected' : ''}>${esc(o)}</option>`).join('') +
    `<option value="__new__">${esc(t('ac_add'))}</option></select>`;
}

function renderAudioPanel() {
  const panel = document.getElementById('panel-Audio');
  const done = AUDIO.filter(r => r.done).length;
  const total = AUDIO.length;
  const notDone = total - done;
  const pct = total ? Math.round(done / total * 100) : 0;

  const groupRows = [...AUDIO_GROUPS, 'Other'].map(g => {
    const subset = AUDIO.filter(r => r.group === g);
    const gDone = subset.filter(r => r.done).length;
    return { group: g, total: subset.length, done: gDone, notDone: subset.length - gDone };
  }).filter(g => g.total > 0);

  panel.innerHTML = `
    ${AUDIO_TAB_NOTES.cardHtml()}
    <div class="stat-row">
      <div class="stat-tile">
        <div class="label">${esc(t('audio_not_done_count'))}</div>
        <div class="value">${notDone}</div>
        <div class="sub">${esc(t('audio_pct_sub', pct, done, total))}</div>
        <div class="meter"><div style="width:${pct}%"></div></div>
      </div>
    </div>
    <section class="card">
      <h2>${esc(t('audio_group_heading'))}</h2>
      <p class="caption">${esc(t('audio_group_desc'))}</p>
      <div class="stat-row">
        ${groupRows.map(g => `
          <div class="stat-tile stat-tile-clickable" data-group="${esc(g.group)}">
            <div class="label">${g.group}</div>
            <div class="value">${g.notDone}</div>
            <div class="sub">${esc(t('audio_group_sub', g.notDone, g.total, g.done, g.total ? Math.round(g.done/g.total*100) : 0))}</div>
          </div>
        `).join('')}
      </div>
    </section>
    <section class="card">
      <h2>${esc(t('audio_list_heading'))}</h2>
      <p class="caption" id="audioCaption"></p>
      <div class="chip-row" id="audioAssigneeChips"></div>
      <div class="filters">
        <select id="audioGroupFilter">
          <option value="">${esc(t('all_group'))}</option>
          ${[...AUDIO_GROUPS, 'Other'].map(g => `<option value="${g}">${g}</option>`).join('')}
        </select>
        <select id="audioStatusFilter">
          <option value="">${esc(t('audio_status_all'))}</option>
          <option value="__active__">${esc(t('ac_status_active'))}</option>
          ${[...new Set(AUDIO.filter(r => !r.done).map(r => r.status))].sort()
              .map(st => `<option value="${esc(st)}">${esc(st)}</option>`).join('')}
        </select>
        <select id="audioCatFilter">
          <option value="">${esc(t('ac_all'))}</option>
          <option value="__none__">${esc(t('ac_none'))}</option>
          ${acOptions().map(o => `<option value="${esc(o)}">${esc(o)}</option>`).join('')}
        </select>
        <input type="text" id="audioSearch" placeholder="${esc(t('search_placeholder'))}">
        <button type="button" class="btn small" id="cbCopyBtn" title="${esc(t('cb_hint'))}">${esc(t('cb_copy'))}</button>
        <button type="button" class="btn small" id="cbCsvBtn" title="${esc(t('cb_hint'))}">${esc(t('cb_csv'))}</button>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr>
            <th data-sort="key">Key</th><th>${esc(t('ac_col'))}</th><th data-sort="group">${esc(t('th_group'))}</th><th data-sort="issueType">${esc(t('th_issue_type'))}</th>
            <th data-sort="status">${esc(t('th_status'))}</th><th data-sort="assignee">${esc(t('th_assignee'))}</th><th data-sort="summary">${esc(t('th_summary'))}</th>
          </tr></thead>
          <tbody id="audioTbody"></tbody>
        </table>
      </div>
    </section>
  `;

  AUDIO_TAB_NOTES.mount();

  const groupSel = document.getElementById('audioGroupFilter');
  const catSel = document.getElementById('audioCatFilter');
  const statusSel = document.getElementById('audioStatusFilter');
  const search = document.getElementById('audioSearch');
  const tbody = document.getElementById('audioTbody');
  const chipRow = document.getElementById('audioAssigneeChips');
  let selectedAssignee = '';
  let shownRows = [];       // what the table is showing right now — what the export exports

  const AUDIO_NOT_DONE = AUDIO.filter(r => !r.done);

  // Build the assignee chip row: "全部" plus one chip per assignee, each showing their count.
  const assigneeCounts = {};
  AUDIO_NOT_DONE.forEach(r => { assigneeCounts[r.assignee] = (assigneeCounts[r.assignee] || 0) + 1; });
  const assignees = Object.keys(assigneeCounts).sort((a, b) => assigneeCounts[b] - assigneeCounts[a]);
  function renderChips() {
    const all = [{ name: '', label: t('audio_chip_all', AUDIO_NOT_DONE.length) }, ...assignees.map(a => ({ name: a, label: `${a} (${assigneeCounts[a]})` }))];
    chipRow.innerHTML = all.map(c => `<button type="button" class="chip${c.name === selectedAssignee ? ' active' : ''}" data-assignee="${esc(c.name)}">${esc(c.label)}</button>`).join('');
    chipRow.querySelectorAll('.chip').forEach(btn => {
      btn.addEventListener('click', () => {
        selectedAssignee = btn.dataset.assignee;
        renderChips();
        renderAudioTable();
      });
    });
  }

  function rowHtml(r) {
    return `
      <tr>
        <td class="key"><a href="${ticketUrl(r.key)}" target="_blank">${r.key}</a>${bugRiskBadge(r.key)}</td>
        <td class="ac-cell">${acSelectHtml(r.key)}<span class="cmt-status" data-ac-status="${esc(r.key)}"></span></td>
        <td>${esc(r.group)}</td>
        <td>${esc(r.issueType)}</td>
        <td>${statusBadge(r)}</td>
        <td>${esc(r.assignee)}</td>
        <td>${esc(r.summary)}</td>
      </tr>
    `;
  }

  const audioSortState = { key: '', dir: 'asc' };

  function renderAudioTable() {
    let rows = AUDIO_NOT_DONE;
    if (selectedAssignee) rows = rows.filter(r => r.assignee === selectedAssignee);
    if (groupSel.value) rows = rows.filter(r => r.group === groupSel.value);
    if (statusSel.value === '__active__') rows = rows.filter(acInFlight);
    else if (statusSel.value) rows = rows.filter(r => r.status === statusSel.value);
    if (catSel.value === '__none__') rows = rows.filter(r => !acOf(r.key));
    else if (catSel.value) rows = rows.filter(r => acOf(r.key) === catSel.value);
    const q = search.value.toLowerCase();
    if (q) rows = rows.filter(r => r.key.toLowerCase().includes(q) || r.summary.toLowerCase().includes(q) || bugTagText(r.key).includes(q));
    shownRows = rows;
    document.getElementById('audioCaption').textContent = t('audio_caption', rows.length, AUDIO_NOT_DONE.length);

    if (!rows.length) {
      tbody.innerHTML = `<tr><td colspan="7" class="empty-state">${esc(t('empty_state'))}</td></tr>`;
      return;
    }

    if (audioSortState.key) {
      // A sort column is active — always show a flat sorted list, bypassing assignee grouping.
      tbody.innerHTML = sortRows(rows, audioSortState.key, audioSortState.dir).map(rowHtml).join('');
      return;
    }

    if (selectedAssignee) {
      // A single person is selected — flat list, no need to re-group.
      tbody.innerHTML = rows.map(rowHtml).join('');
      return;
    }

    // No assignee chip selected — group the rows by assignee, ordered by group size.
    const byAssignee = {};
    rows.forEach(r => { (byAssignee[r.assignee] = byAssignee[r.assignee] || []).push(r); });
    const orderedAssignees = Object.keys(byAssignee).sort((a, b) => byAssignee[b].length - byAssignee[a].length);
    tbody.innerHTML = orderedAssignees.map(a => {
      const grp = byAssignee[a];
      return `<tr><td colspan="7" class="group-header">${esc(t('audio_group_header_row', a, grp.length))}</td></tr>` + grp.map(rowHtml).join('');
    }).join('');
  }

  // --- Export in the Certification Bench Validation workbook's own column shape ---
  // Columns A–F only, on purpose: G onwards in that sheet (DT/HDCC, VF/226/376,
  // Supplier ID, Supplier Root Cause Analysis, Fix Version) is maintained by hand, and a
  // paste block that does not contain those columns cannot overwrite them. Widen this
  // ONLY alongside the sheet — a column added here reaches one column further right.
  const CB_HEAD = ['Title', 'Summary', 'Status', 'Open Date', 'Close Date', 'Team'];
  const CB_MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

  function cbDate(iso) {
    if (!iso) return '';
    const d = new Date(iso);
    return isNaN(d) ? '' : `${d.getDate()}-${CB_MON[d.getMonth()]}`;   // the sheet's own 8-Oct
  }

  // Close Date is left blank rather than guessed: the Audio record carries no resolution
  // date, and writing today's date into it would be a fact nobody established.
  const cbRows = () => shownRows.map(r =>
    [r.key, r.summary || '', r.status || '', cbDate(r.created), '', r.team || '']);

  const cbCell = c => String(c == null ? '' : c).replace(/[\t\r\n]+/g, ' ');
  // Tabs only, no header: this is pasted onto existing rows, where a header line would
  // land in the data. Newlines inside a cell are flattened so one ticket is one row.
  const cbTsv = () => cbRows().map(row => row.map(cbCell).join('\t')).join('\n');
  const cbCsv = () => '\ufeff' + [CB_HEAD, ...cbRows()]
    .map(row => row.map(c => `"${cbCell(c).replace(/"/g, '""')}"`).join(',')).join('\r\n');

  function cbFlash(btn, msg) {
    const was = btn.dataset.cbLabel || btn.textContent;
    btn.dataset.cbLabel = was;
    btn.textContent = msg;
    clearTimeout(btn._cbT);
    btn._cbT = setTimeout(() => { btn.textContent = btn.dataset.cbLabel; }, 2200);
  }

  document.getElementById('cbCopyBtn').addEventListener('click', async e => {
    const btn = e.currentTarget;
    if (!shownRows.length) { cbFlash(btn, t('cb_empty')); return; }
    const text = cbTsv();
    let ok = false;
    try { await navigator.clipboard.writeText(text); ok = true; } catch (err) { ok = false; }
    if (!ok) {
      // No clipboard API (an older browser, or the page served over http) — fall back.
      const ta = document.createElement('textarea');
      ta.value = text;
      ta.style.cssText = 'position:fixed;top:0;left:0;opacity:0';
      document.body.appendChild(ta);
      ta.select();
      try { ok = document.execCommand('copy'); } catch (err) { ok = false; }
      ta.remove();
    }
    cbFlash(btn, ok ? t('cb_copied', shownRows.length) : t('cb_copy_failed'));
  });

  document.getElementById('cbCsvBtn').addEventListener('click', e => {
    const btn = e.currentTarget;
    if (!shownRows.length) { cbFlash(btn, t('cb_empty')); return; }
    const tag = (catSel.value === '__none__' ? 'unclassified' : catSel.value) || 'all';
    const name = `cert_bench_${tag.replace(/[^A-Za-z0-9]+/g, '_').replace(/^_|_$/g, '') || 'all'}` +
                 `_${new Date().toISOString().slice(0, 10)}.csv`;
    const url = URL.createObjectURL(new Blob([cbCsv()], { type: 'text/csv;charset=utf-8' }));
    const a = document.createElement('a');
    a.href = url;
    a.download = name;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  });

  renderChips();
  [groupSel, catSel, statusSel].forEach(el => el.addEventListener('change', renderAudioTable));

  // The <select>s are rebuilt on every redraw, so this is delegated from the tbody,
  // which is not.
  tbody.addEventListener('change', async e => {
    const sel = e.target.closest('[data-ac]');
    if (!sel) return;
    const key = sel.dataset.ac;
    const before = acOf(key);
    let want = sel.value;
    if (want === '__new__') {
      const name = (prompt(t('ac_add_prompt'), '') || '').trim();
      if (!name) { sel.value = before; return; }
      want = name;
    }
    sel.disabled = true;
    const ok = await commitAudioCats(st => {
      if (want) { st.cats[key] = want; if (!st.options.includes(want)) st.options.push(want); }
      else delete st.cats[key];
    }, tbody.querySelector(`[data-ac-status="${CSS.escape(key)}"]`));
    sel.disabled = false;
    if (!ok) { sel.value = before; return; }
    // The filter list, the table and the Stats cross-tab all key off this.
    renderAudioPanel();
    renderStatsPanel();
  });
  search.addEventListener('input', renderAudioTable);
  attachSortHandlers(tbody.closest('table').querySelector('thead'), audioSortState, renderAudioTable);
  renderAudioTable();

  panel.querySelectorAll('.stat-tile[data-group]').forEach(tile => {
    tile.addEventListener('click', () => {
      groupSel.value = tile.dataset.group;
      selectedAssignee = '';
      search.value = '';
      renderChips();
      renderAudioTable();
      tbody.closest('section.card').scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  });
}

// --- Traceability tab ----------------------------------------------------------
// Requirement -> SWE1 / SWE2 -> SWE3. The requirement-to-ticket mapping comes from
// the STLA SWRA analysis report; the SWE3 column comes from Jira issue links, so a
// requirement counts as "covered" only when one of its SWE2 tickets actually links
// to a ticket whose summary carries the 【SWE3】 tag.
// The owner a ticket actually belongs to: the hand-set override when there is one,
// otherwise the report's Owner column for the requirement it sits under.
function traceEffOwner(x, fallback) {
  const set = TRACE_NOTES.owners[x.k];
  return (set && set.name) || fallback;
}

// SWE2 tickets marked "not applicable to this project" (traceability_notes.json →
// na: { ticketKey: { owner, reason, by, at } }). Such a ticket needs no SWE3, so it
// counts as covered. The mark is scoped to the owner it was set under: a ticket that
// also sits in another owner's requirement keeps its gap there (traceIsNA with an
// owner). The unduplicated totals / assignee table count a ticket once, so there it
// counts as covered when it is marked under any owner (traceIsNA without one).
function traceNA(x) { return (TRACE_NOTES.na || {})[x.k] || null; }
function traceIsNA(x, owner) {
  const n = traceNA(x);
  return !!n && (owner === undefined || !n.owner || n.owner === owner);
}
function traceCovered(x, owner) {
  return !!(x.swe3 && x.swe3.length) || traceIsNA(x, owner);
}

// Once individual tickets are re-assigned by hand, one requirement can straddle two
// owners, so everything below the stats works on slices instead of raw rows: one
// slice per owner that holds at least one of the requirement's tickets, carrying only
// that owner's tickets. A requirement with no override at all yields exactly one
// slice, under the report's Owner — i.e. the old behaviour.
function traceSlices(rows) {
  const out = [];
  rows.forEach(r => {
    const map = new Map();
    const put = (owner, lane, x) => {
      if (!map.has(owner)) map.set(owner, { r, owner, rid: traceRowId(r), swe1: [], swe2: [] });
      map.get(owner)[lane].push(x);
    };
    (r.swe1 || []).forEach(x => put(traceEffOwner(x, r.owner), 'swe1', x));
    (r.swe2 || []).forEach(x => put(traceEffOwner(x, r.owner), 'swe2', x));
    if (!map.size) map.set(r.owner, { r, owner: r.owner, rid: traceRowId(r), swe1: [], swe2: [] });
    map.forEach(s => out.push(s));
  });
  return out;
}

// Per-owner summary, built from the slices — so a ticket moved to another owner moves
// its counts with it, and a requirement split across two owners is counted under each
// (the requirement total in the tiles above stays the true, unduplicated count).
function traceOwnerStats(slices) {
  const map = new Map();
  slices.forEach(s => {
    if (!map.has(s.owner)) {
      map.set(s.owner, { owner: s.owner, reqs: 0, confirmed: 0, s1: new Set(), s2: new Set(), cov: new Set(), s3: new Map() });
    }
    const o = map.get(s.owner);
    o.reqs++;
    if (TRACE_NOTES.confirmed[s.rid]) o.confirmed++;
    s.swe1.forEach(x => o.s1.add(x.k));
    s.swe2.forEach(x => {
      o.s2.add(x.k);
      if (traceCovered(x, s.owner)) o.cov.add(x.k);
      if (x.swe3 && x.swe3.length) x.swe3.forEach(y => o.s3.set(y.k, y.c));
    });
  });
  return [...map.values()].map(o => ({
    owner: o.owner, reqs: o.reqs, s1: o.s1.size, s2: o.s2.size, cov: o.cov.size,
    confirmed: o.confirmed,
    s3: o.s3.size, s3done: [...o.s3.values()].filter(c => c === 'done').length,
    pct: o.s2.size ? Math.round(o.cov.size / o.s2.size * 100) : 0,
  })).sort((a, b) => b.s2 - a.s2 || b.reqs - a.reqs);
}

// Grouped by the SWE2 ticket's current Jira assignee rather than by the report's
// Owner column — a ticket counts once no matter how many requirements reference it.
function traceAssigneeStats(rows) {
  const seen = new Map();
  rows.forEach(r => (r.swe2 || []).forEach(x => { if (!seen.has(x.k)) seen.set(x.k, x); }));
  const map = new Map();
  seen.forEach(x => {
    const name = x.a || t('trace_unassigned');
    if (!map.has(name)) map.set(name, { name, s2: 0, done: 0, cov: 0, s3: new Map() });
    const a = map.get(name);
    a.s2++;
    if (x.c === 'done') a.done++;
    if (traceCovered(x)) a.cov++;
    if (x.swe3 && x.swe3.length) x.swe3.forEach(y => a.s3.set(y.k, y.c));
  });
  return [...map.values()].map(a => ({
    name: a.name, s2: a.s2, done: a.done, cov: a.cov,
    s3: a.s3.size, s3done: [...a.s3.values()].filter(c => c === 'done').length,
    pct: a.s2 ? Math.round(a.cov / a.s2 * 100) : 0,
  })).sort((x, y) => y.s2 - x.s2 || x.name.localeCompare(y.name));
}

function traceTotals(rows) {
  const s1 = new Set(), s2 = new Set(), cov = new Set(), s3 = new Map();
  rows.forEach(r => {
    (r.swe1 || []).forEach(x => s1.add(x.k));
    (r.swe2 || []).forEach(x => {
      s2.add(x.k);
      if (traceCovered(x)) cov.add(x.k);
      if (x.swe3 && x.swe3.length) x.swe3.forEach(y => s3.set(y.k, y.c));
    });
  });
  return { reqs: rows.length, s1: s1.size, s2: s2.size, cov: cov.size, s3: s3.size,
           s3done: [...s3.values()].filter(c => c === 'done').length };
}

// --- Confirmation ticks + per-ticket comments -----------------------------------
// Both live in traceability_notes.json in the repo (not in traceability.json, which
// the daily job overwrites). Edits are collected locally and written in one commit
// through the GitHub Contents API, using the same token the overview notes use; the
// pending set is applied onto whatever the file says at save time, so two people
// working at once merge instead of clobbering each other.
const GITHUB_TRACE_NOTES_PATH = 'traceability_notes.json';
const GITHUB_TRACE_NOTES_RAW = `https://raw.githubusercontent.com/${GITHUB_REPO}/main/${GITHUB_TRACE_NOTES_PATH}`;
const tracePending = { confirmed: {}, comments: {}, owners: {} };

function tracePendingCount() {
  return Object.keys(tracePending.confirmed).length +
         Object.keys(tracePending.owners).length +
         Object.values(tracePending.comments).reduce((n, list) => n + list.length, 0);
}

// Short stable id for a requirement row: the same requirement keeps its tick across
// rebuilds, and a row whose tickets changed gets a new id (so a stale tick can't
// silently apply to different content).
function traceRowId(r) {
  const raw = [r.reqid, r.title, (r.swe1 || []).map(x => x.k).join(','),
               (r.swe2 || []).map(x => x.k).join(',')].join('|');
  let h = 0x811c9dc5;
  for (let i = 0; i < raw.length; i++) {
    h ^= raw.charCodeAt(i);
    h = Math.imul(h, 0x01000193) >>> 0;
  }
  return h.toString(16).padStart(8, '0');
}

function traceUserName(forcePrompt) {
  let name = null;
  try { name = localStorage.getItem('cpaaDashboardUserName'); } catch (e) { /* unavailable */ }
  if (!name || forcePrompt) {
    const entered = prompt(t('trace_name_prompt'), name || '');
    if (entered && entered.trim()) {
      name = entered.trim();
      try { localStorage.setItem('cpaaDashboardUserName', name); } catch (e) { /* unavailable */ }
    }
  }
  return name || '';
}

// Reads the notes file back. raw.githubusercontent is served through a CDN that can
// still hand out the pre-commit copy for a few minutes, which used to wipe an edit
// that had just been saved — so a token holder reads through the Contents API (never
// cached) and, either way, a copy older than what we already hold is ignored.
async function fetchTraceNotes() {
  let token = null;
  try { token = localStorage.getItem('cpaaDashboardGhToken'); } catch (e) { /* unavailable */ }
  if (token) {
    const resp = await fetch(
      `https://api.github.com/repos/${GITHUB_REPO}/contents/${GITHUB_TRACE_NOTES_PATH}?ref=main&t=${Date.now()}`,
      { headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' }, cache: 'no-store' });
    if (resp.status === 404) return null;
    if (resp.ok) {
      const meta = await resp.json();
      try { return JSON.parse(decodeURIComponent(escape(atob((meta.content || '').replace(/\n/g, ''))))); } catch (e) { return null; }
    }
    // Fall through to the public copy if the token can't read it.
  }
  const resp = await fetch(GITHUB_TRACE_NOTES_RAW + '?t=' + Date.now(), { cache: 'no-store' });
  if (!resp.ok) return null;
  return resp.json();
}

async function refreshTraceNotesFromGithub(onLoaded) {
  try {
    const fresh = await fetchTraceNotes();
    if (fresh && typeof fresh === 'object') {
      // A stale copy must never roll back what this browser just saved. A remote file
      // with no timestamp at all counts as older than anything we already hold.
      if (TRACE_NOTES.updated_at &&
          (!fresh.updated_at || new Date(fresh.updated_at) < new Date(TRACE_NOTES.updated_at))) {
        return;
      }
      TRACE_NOTES.confirmed = Object.assign({}, fresh.confirmed || {}, tracePending.confirmed);
      Object.keys(TRACE_NOTES.confirmed).forEach(k => {
        if (TRACE_NOTES.confirmed[k] === null) delete TRACE_NOTES.confirmed[k];
      });
      TRACE_NOTES.comments = fresh.comments || {};
      Object.entries(tracePending.comments).forEach(([k, list]) => {
        TRACE_NOTES.comments[k] = (TRACE_NOTES.comments[k] || []).concat(list);
      });
      TRACE_NOTES.owners = Object.assign({}, fresh.owners || {}, tracePending.owners);
      Object.keys(TRACE_NOTES.owners).forEach(k => {
        if (TRACE_NOTES.owners[k] === null) delete TRACE_NOTES.owners[k];
      });
      TRACE_NOTES.na = fresh.na || {};
      TRACE_NOTES.updated_at = fresh.updated_at;
      TRACE_NOTES.updated_by = fresh.updated_by;
      if (onLoaded) onLoaded();
    }
  } catch (e) { /* offline or file not created yet — keep the baked-in copy */ }
}

// Applies the pending edits onto the file as it currently stands on GitHub.
function mergeTraceNotes(remote) {
  const out = {
    // Keys this page doesn't edit (e.g. na) are carried over untouched.
    ...remote,
    confirmed: Object.assign({}, remote.confirmed || {}),
    comments: Object.assign({}, remote.comments || {}),
    owners: Object.assign({}, remote.owners || {}),
  };
  Object.entries(tracePending.owners).forEach(([key, value]) => {
    if (value === null) delete out.owners[key];
    else out.owners[key] = value;
  });
  Object.entries(tracePending.confirmed).forEach(([id, value]) => {
    if (value === null) delete out.confirmed[id];
    else out.confirmed[id] = value;
  });
  Object.entries(tracePending.comments).forEach(([key, list]) => {
    out.comments[key] = (out.comments[key] || []).concat(list);
  });
  return out;
}

// renderTraceabilityPanel owns the save bar and the row markers, but the save itself
// lives out here. This hook lets the save clear them the instant the commit lands,
// instead of leaving "unsaved" on screen until the panel re-renders.
let traceSaveStateHook = null;

async function saveTraceNotes(btn) {
  const token = getGithubToken(false);
  if (!token) return;
  const who = traceUserName(false) || t('notes_meta_unknown');
  btn.disabled = true;
  const label = btn.textContent;
  btn.textContent = t('trace_saving');
  try {
    const apiBase = `https://api.github.com/repos/${GITHUB_REPO}/contents/${GITHUB_TRACE_NOTES_PATH}`;
    const getResp = await fetch(apiBase, { headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' } });
    let sha, remote = {};
    if (getResp.ok) {
      const meta = await getResp.json();
      sha = meta.sha;
      try { remote = JSON.parse(decodeURIComponent(escape(atob(meta.content.replace(/\n/g, ''))))); } catch (e) { remote = {}; }
    } else if (getResp.status !== 404) {
      throw new Error(ghErr('GET', getResp.status));
    }
    const merged = mergeTraceNotes(remote);
    const payload = Object.assign({}, merged, { updated_at: new Date().toISOString(), updated_by: who });
    const b64 = btoa(unescape(encodeURIComponent(JSON.stringify(payload, null, 2))));
    const putResp = await fetch(apiBase, {
      method: 'PUT',
      headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json', 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: 'Update traceability confirmations and comments', content: b64, sha, branch: 'main' }),
    });
    if (!putResp.ok) {
      const errBody = await putResp.text();
      throw new Error(ghErr('PUT', putResp.status, errBody.slice(0, 200)));
    }
    tracePending.confirmed = {};
    tracePending.comments = {};
    tracePending.owners = {};
    TRACE_NOTES.confirmed = payload.confirmed;
    TRACE_NOTES.comments = payload.comments;
    TRACE_NOTES.owners = payload.owners;
    TRACE_NOTES.na = payload.na || {};
    TRACE_NOTES.updated_at = payload.updated_at;
    TRACE_NOTES.updated_by = payload.updated_by;
    if (traceSaveStateHook) traceSaveStateHook();
    btn.textContent = t('trace_saved');
    setTimeout(() => renderTraceabilityPanel(), 900);
  } catch (err) {
    alert(t('trace_save_error', String((err && err.message) || err)));
    btn.disabled = false;
    btn.textContent = label;
  }
}

function traceTicket(x, withComments) {
  const html = `<a class="trace-key" href="${ticketUrl(x.k)}" target="_blank" rel="noopener noreferrer">${esc(x.k)}</a>` +
               `<span class="st ${x.c}">${esc(x.st)}</span>`;
  if (!withComments) return html;
  const n = (TRACE_NOTES.comments[x.k] || []).length;
  return html + ` <button type="button" class="cmt-btn${n ? ' has' : ''}" data-cmt="${esc(x.k)}">💬${n || ''}</button>`;
}

// The Jira assignee and the owner you confirmed are different facts, so the line
// shows both: the assignee stays visible (muted) and the confirmed owner sits next to
// it, highlighted amber when the two disagree — that mismatch is the thing worth
// spotting on this page.
function traceOwnerChip(x) {
  const set = TRACE_NOTES.owners[x.k];
  const jira = x.a || '';
  const jiraLabel = jira ? t('trace_owner_jira', jira) : t('trace_owner_unassigned');
  const setHtml = set
    ? `<span class="set${set.name !== jira ? ' diff' : ''}" title="${esc(t('trace_confirm_meta', set.by || '?', (set.at || '').slice(0, 10)))}">${esc(set.name)}</span>`
    : '';
  return `<span class="owner-chip" data-owner-cell="${esc(x.k)}">` +
         `<span class="jira">${esc(jiraLabel)}</span>${setHtml}` +
         `<button type="button" class="owner-edit" data-owner-edit="${esc(x.k)}" title="${esc(t('trace_owner_set'))}">✎</button></span>`;
}

// Kept out of renderTraceabilityPanel so the owner table can be redrawn on its own
// after an owner edit, without rebuilding the whole tab.
function traceOwnerNameOptions(owners, assignees) {
  return [...new Set([...owners.map(o => o.owner), ...assignees.map(a => a.name)])]
    .filter(n => n && n !== '(未指定)')
    .map(n => `<option value="${esc(n)}"></option>`).join('');
}

// The per-assignee table body. Drawn from a helper so it can be redrawn once the live
// notes file has been read (its N/A marks change the covered counts).
function traceAssigneeRowsHtml(assignees) {
  return assignees.map(a => `
            <tr class="trace-assignee-row" data-assignee="${esc(a.name)}">
              <td>${esc(a.name)}</td>
              <td>${a.s2}</td>
              <td>${a.done} / ${a.s2}</td>
              <td>${a.cov}</td>
              <td>
                <div style="display:flex; align-items:center; gap:8px;">
                  <div class="trace-meter"><div style="width:${a.pct}%"></div></div>
                  <span style="font-variant-numeric:tabular-nums;">${a.pct}%</span>
                </div>
              </td>
              <td>${a.s3 ? `${a.s3done} / ${a.s3}` : '—'}</td>
            </tr>`).join('');
}

function traceOwnerRowsHtml(owners) {
  return owners.map(o => `
    <tr class="trace-owner-row" data-owner="${esc(o.owner)}">
      <td>${esc(o.owner)}</td>
      <td>${o.reqs}</td>
      <td>${o.s1}</td>
      <td>${o.s2}</td>
      <td>${o.cov}</td>
      <td>
        <div style="display:flex; align-items:center; gap:8px;">
          <div class="trace-meter"><div style="width:${o.pct}%"></div></div>
          <span style="font-variant-numeric:tabular-nums;">${o.pct}%</span>
        </div>
      </td>
      <td>${o.s3 ? `${o.s3done} / ${o.s3}` : '—'}</td>
      <td data-confirm-cell="${esc(o.owner)}">${o.confirmed} / ${o.reqs}</td>
    </tr>`).join('');
}

function traceCommentPanel(key) {
  const list = TRACE_NOTES.comments[key] || [];
  const body = list.length
    ? list.map(c => `<div class="cmt-item"><span class="body">${esc(c.text)}</span>` +
        `<span class="who">— ${esc(c.by || '?')} · ${esc((c.at || '').slice(0, 10))}</span></div>`).join('')
    : `<div class="cmt-item" style="color:var(--muted)">${esc(t('trace_comment_empty'))}</div>`;
  return `<div class="cmt-box" data-cmt-box="${esc(key)}" hidden>
    <div class="cmt-list">${body}</div>
    <div class="cmt-form">
      <textarea data-cmt-input="${esc(key)}" placeholder="${esc(t('trace_comment_placeholder'))}"></textarea>
      <button type="button" class="btn small cmt-post" data-cmt-post="${esc(key)}">${esc(t('trace_comment_add'))}</button>
    </div>
  </div>`;
}

function renderTraceabilityPanel() {
  const panel = document.getElementById('panel-Traceability');
  if (!TRACE || !TRACE.rows || !TRACE.rows.length) {
    panel.innerHTML = `<section class="card"><div class="empty-state">${esc(t('trace_missing'))}</div></section>`;
    return;
  }
  const rows = TRACE.rows;
  const totals = traceTotals(rows);
  // Slices and the owner summary both depend on the current overrides, so they are
  // recomputed (by refreshOwnerStats) every time an owner is edited or the notes file
  // is re-read; `slices` and `owners` below always hold the latest.
  let slices = traceSlices(rows);
  let owners = traceOwnerStats(slices);
  let assignees = traceAssigneeStats(rows);
  const covPct = totals.s2 ? Math.round(totals.cov / totals.s2 * 100) : 0;
  const donePct = totals.s3 ? Math.round(totals.s3done / totals.s3 * 100) : 0;

  panel.innerHTML = `
    <p class="caption" style="margin:0 0 12px;">${esc(t('trace_source', TRACE.source || '', TRACE.generated_at || ''))}</p>
    <div class="stat-row">
      <div class="stat-tile">
        <div class="label">${esc(t('trace_tile_req'))}</div>
        <div class="value">${totals.reqs}</div>
        <div class="sub" id="traceOwnerCount">${esc(t('trace_tile_sub_owner', owners.length))}</div>
      </div>
      <div class="stat-tile">
        <div class="label">${esc(t('trace_tile_swe1'))}</div>
        <div class="value">${totals.s1}</div>
      </div>
      <div class="stat-tile">
        <div class="label">${esc(t('trace_tile_swe2'))}</div>
        <div class="value">${totals.s2}</div>
      </div>
      <div class="stat-tile">
        <div class="label">${esc(t('trace_tile_covered'))}</div>
        <div class="value" id="traceTileCov">${totals.cov}</div>
        <div class="sub" id="traceTileCovSub">${esc(t('trace_tile_sub_cover', covPct, totals.s2 - totals.cov))}</div>
        <div class="meter"><div id="traceTileCovMeter" style="width:${covPct}%"></div></div>
      </div>
      <div class="stat-tile">
        <div class="label">${esc(t('trace_tile_swe3'))}</div>
        <div class="value">${totals.s3}</div>
        <div class="sub">${esc(t('trace_tile_sub_done', totals.s3done, totals.s3, donePct))}</div>
        <div class="meter"><div style="width:${donePct}%"></div></div>
      </div>
    </div>

    <section class="card">
      <details class="trace-stats" open>
      <summary><h2>${esc(t('trace_owner_heading'))}</h2><span class="hint">${esc(t('trace_collapse_hint'))}</span></summary>
      <p class="caption">${esc(t('trace_owner_caption'))}</p>
      <div class="table-wrap">
        <table>
          <thead><tr>
            <th>${esc(t('trace_th_owner'))}</th><th>${esc(t('trace_th_req'))}</th>
            <th>${esc(t('trace_th_swe1'))}</th><th>${esc(t('trace_th_swe2'))}</th>
            <th>${esc(t('trace_th_covered'))}</th><th>${esc(t('trace_th_coverage'))}</th>
            <th>${esc(t('trace_th_swe3done'))}</th><th>${esc(t('trace_th_confirmed'))}</th>
          </tr></thead>
          <tbody id="traceOwnerStatsBody">${traceOwnerRowsHtml(owners)}</tbody>
        </table>
      </div>
      </details>
    </section>

    <section class="card">
      <details class="trace-stats" open>
      <summary><h2>${esc(t('trace_assignee_heading'))}</h2><span class="hint">${esc(t('trace_collapse_hint'))}</span></summary>
      <p class="caption">${esc(t('trace_assignee_caption'))}</p>
      <div class="table-wrap">
        <table>
          <thead><tr>
            <th>${esc(t('trace_th_assignee'))}</th><th>${esc(t('trace_th_swe2'))}</th>
            <th>${esc(t('trace_th_swe2done'))}</th><th>${esc(t('trace_th_covered'))}</th>
            <th>${esc(t('trace_th_coverage'))}</th><th>${esc(t('trace_th_swe3done'))}</th>
          </tr></thead>
          <tbody id="traceAssigneeStatsBody">${traceAssigneeRowsHtml(assignees)}</tbody>
        </table>
      </div>
      </details>
    </section>

    <section class="card">
      <h2>${esc(t('trace_detail_heading'))}</h2>
      <p class="caption">${esc(t('trace_detail_caption'))}</p>
      <div class="trace-save-row">
        <button type="button" class="btn primary" id="traceSaveBtn" hidden></button>
        <button type="button" class="btn small" id="traceTokenBtn" title="${esc(t('notes_change_token'))}">🔑</button>
        <span class="meta" id="traceNotesMeta"></span>
      </div>
      <datalist id="traceOwnerNames">${traceOwnerNameOptions(owners, assignees)}</datalist>
      <div class="filters">
        <select id="traceOwnerFilter"><option value="">${esc(t('trace_filter_all_owner'))}</option>${
          owners.map(o => `<option value="${esc(o.owner)}">${esc(o.owner)}</option>`).join('')}</select>
        <select id="traceAssigneeFilter"><option value="">${esc(t('trace_filter_all_assignee'))}</option>${
          assignees.map(a => `<option value="${esc(a.name)}">${esc(a.name)}</option>`).join('')}</select>
        <select id="traceConfirmFilter">
          <option value="">${esc(t('trace_filter_confirm_any'))}</option>
          <option value="no">${esc(t('trace_filter_confirm_no'))}</option>
          <option value="yes">${esc(t('trace_filter_confirm_yes'))}</option>
        </select>
        <select id="traceLaneFilter">
          <option value="swe2" selected>${esc(t('trace_filter_lane_swe2'))}</option>
          <option value="all">${esc(t('trace_filter_lane_all'))}</option>
        </select>
        <select id="traceGapFilter">
          <option value="">${esc(t('trace_filter_any'))}</option>
          <option value="gap">${esc(t('trace_filter_gap'))}</option>
          <option value="has">${esc(t('trace_filter_has'))}</option>
        </select>
        <input type="text" id="traceSearch" placeholder="${esc(t('trace_search'))}">
        ${SWE3_POOL.length ? `
        <label class="chk">${esc(t('trace_sug_threshold'))}
          <select id="traceSugThreshold">
            ${[0, 15, 20, 25, 30, 40].map(v => `<option value="${v}"${v === 20 ? ' selected' : ''}>${
              v ? v + '%' : esc(t('trace_sug_off'))}</option>`).join('')}
          </select>
        </label>
        <label class="chk">${esc(t('trace_sug_top'))}
          <select id="traceSugTop">
            ${[3, 5, 10].map(v => `<option value="${v}"${v === 5 ? ' selected' : ''}>${v}</option>`).join('')}
          </select>
        </label>` : ''}
      </div>
      ${SWE3_POOL.length ? `<p class="caption">${esc(t('trace_sug_caption', SWE3_POOL.length))}</p>` : ''}
      <div id="traceGroups"></div>
    </section>
    <div class="trace-savebar" id="traceSaveBar" hidden>
      <span class="dot"></span>
      <span id="traceSaveBarText"></span>
      <button type="button" class="btn primary" id="traceSaveBarBtn"></button>
      <button type="button" class="btn small" id="traceDiscardBtn"></button>
    </div>
  `;

  const ownerSel = document.getElementById('traceOwnerFilter');
  ownerSel.dataset.names = JSON.stringify(owners.map(o => o.owner));
  const assigneeSel = document.getElementById('traceAssigneeFilter');
  const laneSel = document.getElementById('traceLaneFilter');
  const gapSel = document.getElementById('traceGapFilter');
  const confirmSel = document.getElementById('traceConfirmFilter');
  // Absent when no SWE3 pool shipped with this build; renderGroups falls back to its
  // own defaults in that case and simply renders no suggestions.
  const sugThrSel = document.getElementById('traceSugThreshold');
  const sugTopSel = document.getElementById('traceSugTop');
  const saveBtn = document.getElementById('traceSaveBtn');
  const metaEl = document.getElementById('traceNotesMeta');

  const saveBar = document.getElementById('traceSaveBar');
  const saveBarBtn = document.getElementById('traceSaveBarBtn');
  const saveBarText = document.getElementById('traceSaveBarText');
  const discardBtn = document.getElementById('traceDiscardBtn');

  // Which requirement rows hold an edit that is not in the repo yet. Keyed by row id so
  // the marker survives the group list being re-rendered by a filter change.
  function traceDirtyRows() {
    const dirty = new Set(Object.keys(tracePending.confirmed));
    const keys = new Set([...Object.keys(tracePending.owners),
                          ...Object.keys(tracePending.comments)]);
    if (keys.size) {
      rows.forEach(r => {
        const rid = traceRowId(r);
        const mine = [...(r.swe1 || []), ...(r.swe2 || [])].map(x => x.k);
        if (mine.some(k => keys.has(k))) dirty.add(rid);
      });
    }
    return dirty;
  }

  function markDirtyRows() {
    const dirty = traceDirtyRows();
    groupsEl.querySelectorAll('.trace-req').forEach(el => {
      const on = dirty.has(el.dataset.row);
      el.classList.toggle('dirty', on);
      const head = el.querySelector('.trace-req-head');
      let tag = head && head.querySelector('.trace-dirty-tag');
      if (on && head && !tag) {
        tag = document.createElement('span');
        tag.className = 'trace-dirty-tag';
        tag.textContent = t('trace_dirty_tag');
        head.querySelector('.rmeta').after(tag);
      } else if (!on && tag) {
        tag.remove();
      }
    });
  }

  function refreshSaveState() {
    const n = tracePendingCount();
    saveBtn.hidden = n === 0;
    saveBtn.disabled = false;
    saveBtn.textContent = t('trace_save_button', n);
    saveBar.hidden = n === 0;
    saveBarText.textContent = t('trace_savebar_text', n);
    saveBarBtn.textContent = t('trace_save_button', n);
    saveBarBtn.disabled = false;
    discardBtn.textContent = t('trace_discard');
    markDirtyRows();
    traceSaveStateHook = refreshSaveState;
    const overrides = Object.entries(TRACE_NOTES.owners || {});
    const jiraOf = new Map();
    rows.forEach(r => [...(r.swe1 || []), ...(r.swe2 || [])].forEach(x => jiraOf.set(x.k, x.a || '')));
    const diff = overrides.filter(([k, v]) => v && v.name !== (jiraOf.get(k) || '')).length;
    metaEl.textContent = (TRACE_NOTES.updated_at
      ? t('trace_notes_meta', TRACE_NOTES.updated_at.slice(0, 10), TRACE_NOTES.updated_by || t('notes_meta_unknown'))
      : t('trace_notes_meta_never')) +
      (overrides.length ? ' · ' + t('trace_owner_meta', overrides.length, diff) : '');
  }
  const search = document.getElementById('traceSearch');
  const groupsEl = document.getElementById('traceGroups');

  function assigneeOf(x) { return x.a || t('trace_unassigned'); }

  function matches(s) {
    const r = s.r;
    if (ownerSel.value && s.owner !== ownerSel.value) return false;
    if (assigneeSel.value && !s.swe2.some(x => assigneeOf(x) === assigneeSel.value)) return false;
    if (confirmSel.value === 'yes' && !TRACE_NOTES.confirmed[s.rid]) return false;
    if (confirmSel.value === 'no' && TRACE_NOTES.confirmed[s.rid]) return false;
    const q = search.value.trim().toLowerCase();
    if (q) {
      const hay = [r.reqid, r.title, r.sub, ...s.swe1.map(x => x.k + ' ' + x.t),
                   ...s.swe2.map(x => x.k + ' ' + x.t)].join(' ').toLowerCase();
      if (!hay.includes(q)) return false;
    }
    if (gapSel.value === 'gap') return s.swe2.some(x => !traceCovered(x, s.owner));
    if (gapSel.value === 'has') return s.swe2.some(x => traceCovered(x, s.owner));
    return true;
  }

  // A requirement's SWE2 list is filtered too, so "only SWE2 without SWE3" shows the
  // gap itself rather than the whole requirement around it.
  function visibleSwe2(s) {
    let list = s.swe2;
    if (assigneeSel.value) list = list.filter(x => assigneeOf(x) === assigneeSel.value);
    if (gapSel.value === 'gap') return list.filter(x => !traceCovered(x, s.owner));
    if (gapSel.value === 'has') return list.filter(x => traceCovered(x, s.owner));
    return list;
  }

  function renderGroups(openOwner) {
    // Groups the reader had open stay open across a re-render (filters, an owner
    // edit, a save) — collapsing everything under them was the annoying part.
    const wasOpen = new Set([...groupsEl.querySelectorAll('details.trace-group[open]')]
      .map(d => d.dataset.owner));
    // Read once per render rather than per SWE2 line.
    const sugThr = sugThrSel ? Number(sugThrSel.value) / 100 : 0.2;
    const sugTop = sugTopSel ? Number(sugTopSel.value) : 5;
    const shown = slices.filter(matches);
    if (!shown.length) {
      groupsEl.innerHTML = `<div class="empty-state">${esc(t('trace_empty_filter'))}</div>`;
      return;
    }
    const byOwner = new Map();
    shown.forEach(s => {
      if (!byOwner.has(s.owner)) byOwner.set(s.owner, []);
      byOwner.get(s.owner).push(s);
    });
    const order = owners.map(o => o.owner).filter(o => byOwner.has(o));
    // SWE1 is the requirement's own ticket; SWE2 is the line this tab exists to chase
    // (it is the one that needs a SWE3). Hiding SWE1 is the default because it roughly
    // halves the rows without removing anything the SWE3 gap analysis uses.
    const showSwe1 = !laneSel || laneSel.value === 'all';
    groupsEl.innerHTML = order.map(owner => {
      const stat = owners.find(o => o.owner === owner);
      const list = byOwner.get(owner);
      const open = openOwner === owner || order.length === 1 || wasOpen.has(owner);
      return `
        <details class="trace-group" data-owner="${esc(owner)}"${open ? ' open' : ''}>
          <summary>
            <span>${esc(owner)}</span>
            <span class="meta">${esc(showSwe1
              ? t('trace_owner_summary', stat.reqs, stat.s1, stat.s2, stat.pct)
              : t('trace_owner_summary_swe2', stat.reqs, stat.s2, stat.pct))}</span>
            <div class="trace-meter"><div style="width:${stat.pct}%"></div></div>
          </summary>
          <div class="trace-reqs">${list.map(s => {
            const r = s.r;
            const rid = s.rid;
            const conf = TRACE_NOTES.confirmed[rid];
            const vis2 = visibleSwe2(s);
            // Tickets of this requirement that now belong to someone else. Shown
            // muted so a block never looks like an empty duplicate of the one above
            // it — the SWRA report splits one requirement into several rows (one per
            // SWE2), so two rows can reach the same owner and differ only in the
            // ticket that moved away.
            const ownKeys = new Set([...s.swe1, ...s.swe2].map(x => x.k));
            const away = [
              ...(r.swe1 || []).map(x => ({ lane: 'SWE1', x })),
              ...(r.swe2 || []).map(x => ({ lane: 'SWE2', x })),
            ].filter(o => !ownKeys.has(o.x.k) && (showSwe1 || o.lane === 'SWE2'))
             .map(o => ({ lane: o.lane, x: o.x, to: traceEffOwner(o.x, r.owner) }));
            return `
            <div class="trace-req${conf ? ' confirmed' : ''}" data-row="${rid}">
              <div class="trace-req-head">
                <span class="rid">${esc(r.reqid)}</span>
                <span class="rtitle">${esc(r.title)}</span>
                <span class="rmeta">${esc([r.prio, r.sub].filter(Boolean).join(' · '))}</span>
                ${s.owner !== r.owner ? `<span class="rmoved">${esc(t('trace_moved_from', r.owner))}</span>` : ''}
                <label class="trace-confirm${conf ? ' on' : ''}">
                  <input type="checkbox" data-confirm="${rid}"${conf ? ' checked' : ''}>
                  ${esc(t('trace_confirm_label'))}
                  <span class="trace-confirm-meta">${conf ? esc(t('trace_confirm_meta', conf.by || '?', (conf.at || '').slice(0, 10))) : ''}</span>
                </label>
              </div>
              ${showSwe1 ? s.swe1.map(x => `
                <div class="trace-line"><span class="lane">SWE1</span>${traceTicket(x, true)}<span class="trace-title">${esc(x.t)}</span>${traceOwnerChip(x)}</div>
                ${traceCommentPanel(x.k)}`).join('') : ''}
              ${vis2.map(x => `
                <div class="trace-line">
                  <span class="lane">SWE2</span>${traceTicket(x, true)}<span class="trace-title">${esc(x.t)}</span>${traceOwnerChip(x)}
                  <span class="trace-arrow">→</span>
                  ${x.swe3.length
                    ? x.swe3.map(y => `${traceTicket(y)}`).join('<span class="trace-arrow">,</span> ')
                    : traceIsNA(x, s.owner)
                      ? (n => `<span class="trace-na" title="${esc(t('trace_confirm_meta', n.by || '?', (n.at || '').slice(0, 10)))}">${esc(t('trace_na_label'))}${n.reason ? ' · ' + esc(n.reason) : ''}</span>`)(traceNA(x))
                      : `<span class="trace-gap">${esc(t('trace_no_swe3'))}</span>`}
                </div>
                ${traceCovered(x, s.owner) ? '' : swe3SuggestHtml(x, sugThr, sugTop)}
                ${traceCommentPanel(x.k)}`).join('') ||
                // "no SWE2" means the requirement has none at all — not that its SWE2
                // tickets were moved to another owner's group.
                ((r.swe2 || []).length ? '' : `<div class="trace-line"><span class="lane"></span><span class="trace-title">${esc(t('trace_no_swe2'))}</span></div>`)}
              ${away.map(o => `
                <div class="trace-line away">
                  <span class="lane">${o.lane}</span>${traceTicket(o.x)}<span class="trace-title">${esc(o.x.t)}</span>
                  <span class="moved-to">${esc(t('trace_moved_to', o.to))}</span>
                </div>`).join('')}
            </div>`; }).join('')}</div>
        </details>`;
    }).join('');
  }

  // Overrides changed: rebuild the slices, the owner summary table, the owner filter
  // and the group list, so the numbers and the groups below always agree.
  function refreshOwnerStats(openOwner) {
    slices = traceSlices(rows);
    owners = traceOwnerStats(slices);
    const body = document.getElementById('traceOwnerStatsBody');
    if (body) body.innerHTML = traceOwnerRowsHtml(owners);
    // The assignee table and the "covered" tile count N/A marks too, so they are redrawn
    // with the owner table — otherwise marks committed after the last deploy only show
    // up in the owner views until the next rebuild.
    assignees = traceAssigneeStats(rows);
    const aBody = document.getElementById('traceAssigneeStatsBody');
    if (aBody) aBody.innerHTML = traceAssigneeRowsHtml(assignees);
    const tot = traceTotals(rows);
    const pct = tot.s2 ? Math.round(tot.cov / tot.s2 * 100) : 0;
    const covEl = document.getElementById('traceTileCov');
    if (covEl) covEl.textContent = tot.cov;
    const covSub = document.getElementById('traceTileCovSub');
    if (covSub) covSub.textContent = t('trace_tile_sub_cover', pct, tot.s2 - tot.cov);
    const covMeter = document.getElementById('traceTileCovMeter');
    if (covMeter) covMeter.style.width = pct + '%';
    const countEl = document.getElementById('traceOwnerCount');
    if (countEl) countEl.textContent = t('trace_tile_sub_owner', owners.length);
    const names = owners.map(o => o.owner);
    if (JSON.stringify(names) !== ownerSel.dataset.names) {
      const keep = ownerSel.value;
      ownerSel.innerHTML = `<option value="">${esc(t('trace_filter_all_owner'))}</option>` +
        names.map(n => `<option value="${esc(n)}">${esc(n)}</option>`).join('');
      ownerSel.dataset.names = JSON.stringify(names);
      ownerSel.value = names.includes(keep) ? keep : '';
    }
    const dl = document.getElementById('traceOwnerNames');
    if (dl) dl.innerHTML = traceOwnerNameOptions(owners, assignees);
    renderGroups(openOwner);
  }

  [ownerSel, assigneeSel, laneSel, gapSel, confirmSel, sugThrSel, sugTopSel]
    .filter(Boolean).forEach(el => el.addEventListener('change', () => { renderGroups(); markDirtyRows(); }));
  saveBtn.addEventListener('click', () => saveTraceNotes(saveBtn));
  saveBarBtn.addEventListener('click', () => saveTraceNotes(saveBarBtn));
  discardBtn.addEventListener('click', () => {
    if (!confirm(t('trace_discard_confirm', tracePendingCount()))) return;
    // The in-memory notes were updated optimistically when each edit was made, so the
    // only honest way to drop them is to re-read the file and rebuild from it.
    tracePending.confirmed = {}; tracePending.owners = {}; tracePending.comments = {};
    refreshTraceNotesFromGithub(() => { refreshSaveState(); refreshOwnerStats(); });
  });

  // The real cause of lost work: editing a row, not scrolling back up, and reloading.
  // The browser's own prompt is the only thing that can interrupt that.
  window.addEventListener('beforeunload', e => {
    if (!tracePendingCount()) return;
    e.preventDefault();
    e.returnValue = '';
    return '';
  });
  document.getElementById('traceTokenBtn').addEventListener('click', () => { getGithubToken(true); traceUserName(true); });
  search.addEventListener('input', () => { renderGroups(); markDirtyRows(); });

  // Delegated: the group list is re-rendered whenever a filter changes, so handlers
  // live on the container rather than on each row.
  groupsEl.addEventListener('change', e => {
    const box = e.target.closest('input[data-confirm]');
    if (!box) return;
    const rid = box.dataset.confirm;
    let entry = null;
    if (box.checked) {
      entry = { by: traceUserName(false) || t('notes_meta_unknown'), at: new Date().toISOString() };
      TRACE_NOTES.confirmed[rid] = entry;
      tracePending.confirmed[rid] = entry;
    } else {
      delete TRACE_NOTES.confirmed[rid];
      tracePending.confirmed[rid] = null;
    }
    // One requirement can now appear under two owners at once, so every copy of the
    // row follows the tick rather than only the one that was clicked.
    groupsEl.querySelectorAll(`.trace-req[data-row="${CSS.escape(rid)}"]`).forEach(block => {
      const label = block.querySelector('.trace-confirm');
      const input = block.querySelector('input[data-confirm]');
      if (input) input.checked = !!entry;
      block.classList.toggle('confirmed', !!entry);
      if (label) {
        label.classList.toggle('on', !!entry);
        label.querySelector('.trace-confirm-meta').textContent =
          entry ? t('trace_confirm_meta', entry.by, entry.at.slice(0, 10)) : '';
      }
    });
    updateConfirmCells();
    refreshSaveState();
  });

  groupsEl.addEventListener('click', e => {
    const editBtn = e.target.closest('.owner-edit');
    if (editBtn) {
      openOwnerEditor(editBtn.closest('.owner-chip'), editBtn.dataset.ownerEdit);
      return;
    }
    const toggle = e.target.closest('.cmt-btn');
    if (toggle) {
      // The comment box is not necessarily the line's immediate next sibling — a SWE2
      // with no SWE3 has its suggestion list in between. Walk forward to the box, but
      // stop at the next line so a line without a box can never steal the one below it.
      let el = toggle.closest('.trace-line').nextElementSibling;
      while (el && !el.classList.contains('trace-line')) {
        if (el.classList.contains('cmt-box')) { el.hidden = !el.hidden; break; }
        el = el.nextElementSibling;
      }
      return;
    }
    const post = e.target.closest('.cmt-post');
    if (!post) return;
    const key = post.dataset.cmtPost;
    const input = groupsEl.querySelector(`textarea[data-cmt-input="${CSS.escape(key)}"]`);
    const text = (input.value || '').trim();
    if (!text) return;
    const who = traceUserName(false) || t('notes_meta_unknown');
    const comment = { text, by: who, at: new Date().toISOString() };
    TRACE_NOTES.comments[key] = (TRACE_NOTES.comments[key] || []).concat([comment]);
    (tracePending.comments[key] = tracePending.comments[key] || []).push(comment);
    input.value = '';
    // Refresh every panel and badge for this ticket — the same key can appear under
    // several requirements.
    groupsEl.querySelectorAll(`[data-cmt-box="${CSS.escape(key)}"]`).forEach(box => {
      const open = !box.hidden;
      box.outerHTML = traceCommentPanel(key);
      if (open) {
        const fresh = groupsEl.querySelector(`[data-cmt-box="${CSS.escape(key)}"]`);
        if (fresh) fresh.hidden = false;
      }
    });
    const n = TRACE_NOTES.comments[key].length;
    groupsEl.querySelectorAll(`.cmt-btn[data-cmt="${CSS.escape(key)}"]`).forEach(b => {
      b.textContent = '💬' + n;
      b.classList.add('has');
    });
    refreshSaveState();
  });

  // Inline editor: one field, Enter or 確定 to store, 清除 to drop the override.
  function openOwnerEditor(chip, key) {
    if (!chip || chip.querySelector('.owner-form')) return;
    const current = (TRACE_NOTES.owners[key] || {}).name || '';
    const form = document.createElement('span');
    form.className = 'owner-form';
    form.innerHTML = `<input list="traceOwnerNames" value="${esc(current)}">` +
      `<button type="button" class="btn small" data-owner-ok>${esc(t('trace_owner_ok'))}</button>` +
      `<button type="button" class="btn small" data-owner-clear>${esc(t('trace_owner_clear'))}</button>`;
    chip.appendChild(form);
    const input = form.querySelector('input');
    input.focus();
    input.select();

    const commit = value => {
      if (value) {
        const entry = { name: value, by: traceUserName(false) || t('notes_meta_unknown'), at: new Date().toISOString() };
        TRACE_NOTES.owners[key] = entry;
        tracePending.owners[key] = entry;
      } else {
        delete TRACE_NOTES.owners[key];
        tracePending.owners[key] = null;
      }
      refreshSaveState();
      // The ticket now belongs to someone else, so the summary table, the owner
      // filter and the groups below are all rebuilt — and the group it landed in is
      // opened, so the move is visible instead of silently happening off-screen.
      refreshOwnerStats(value || null);
    };

    form.addEventListener('click', ev => {
      if (ev.target.closest('[data-owner-ok]')) commit(input.value.trim());
      else if (ev.target.closest('[data-owner-clear]')) commit('');
    });
    input.addEventListener('keydown', ev => {
      if (ev.key === 'Enter') { ev.preventDefault(); commit(input.value.trim()); }
      if (ev.key === 'Escape') form.remove();
    });
  }

  // Ticking a box only moves one number, so the table's 已確認 cells are patched in
  // place rather than re-rendered — that keeps the checkbox you just clicked focused.
  function updateConfirmCells() {
    const counts = new Map();
    slices.forEach(s => {
      if (!counts.has(s.owner)) counts.set(s.owner, { n: 0, total: 0 });
      const c = counts.get(s.owner);
      c.total++;
      if (TRACE_NOTES.confirmed[s.rid]) c.n++;
    });
    panel.querySelectorAll('[data-confirm-cell]').forEach(td => {
      const c = counts.get(td.dataset.confirmCell);
      if (c) td.textContent = `${c.n} / ${c.total}`;
    });
  }

  refreshSaveState();
  renderGroups();
  // Pick up anything saved by someone else since this page was built — including
  // their owner overrides, which reshuffle the table and the groups.
  refreshTraceNotesFromGithub(() => { refreshSaveState(); refreshOwnerStats(); });

  // Delegated: the owner table body is redrawn whenever an override changes.
  const ownerTbody = document.getElementById('traceOwnerStatsBody');
  if (ownerTbody) ownerTbody.addEventListener('click', e => {
    const tr = e.target.closest('.trace-owner-row');
    if (!tr) return;
    ownerSel.value = tr.dataset.owner;
    assigneeSel.value = '';
    renderGroups(tr.dataset.owner);
    groupsEl.scrollIntoView({ behavior: 'smooth', block: 'start' });
  });

  // Delegated too: the assignee table body is redrawn when the notes file is re-read.
  const assigneeTbody = document.getElementById('traceAssigneeStatsBody');
  if (assigneeTbody) assigneeTbody.addEventListener('click', e => {
    const tr = e.target.closest('.trace-assignee-row');
    if (!tr) return;
    assigneeSel.value = tr.dataset.assignee;
    ownerSel.value = '';
    renderGroups();
    groupsEl.scrollIntoView({ behavior: 'smooth', block: 'start' });
  });
}

// --- Downloads ---------------------------------------------------------------------
function dlBlob(blob, name) {
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url; a.download = name;
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function csvText(rows) {
  // The BOM is what makes Excel read it as UTF-8 instead of mangling the Chinese.
  return '﻿' + rows.map(r => r.map(c => {
    const v = c === null || c === undefined ? '' : String(c);
    return `"${v.replace(/"/g, '""')}"`;
  }).join(',')).join('\r\n');
}

// --- A minimal .xlsx writer ---------------------------------------------------------
// An xlsx is a zip of XML. The page can load no library, so this writes the zip itself,
// stored (no compression) — which needs a real CRC32 per entry or Excel refuses the
// file. Enough for plain grids: text and numbers, one sheet per table, no styling.
const ZIP_CRC = (() => {
  const t = new Int32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1;
    t[n] = c;
  }
  return t;
})();
function crc32(bytes) {
  let c = -1;
  for (let i = 0; i < bytes.length; i++) c = ZIP_CRC[(c ^ bytes[i]) & 0xFF] ^ (c >>> 8);
  return (c ^ -1) >>> 0;
}

function zipStore(files, mime) {
  const enc = new TextEncoder();
  const parts = [], central = [];
  let offset = 0;
  const u16 = n => [n & 0xFF, (n >> 8) & 0xFF];
  const u32 = n => [n & 0xFF, (n >> 8) & 0xFF, (n >> 16) & 0xFF, (n >>> 24) & 0xFF];
  files.forEach(f => {
    const nameB = enc.encode(f.name);
    const data = f.data instanceof Uint8Array ? f.data : enc.encode(f.data);
    const crc = crc32(data);
    const local = [...u32(0x04034b50), ...u16(20), ...u16(0), ...u16(0), ...u16(0), ...u16(0),
                   ...u32(crc), ...u32(data.length), ...u32(data.length),
                   ...u16(nameB.length), ...u16(0)];
    parts.push(new Uint8Array(local), nameB, data);
    central.push([...u32(0x02014b50), ...u16(20), ...u16(20), ...u16(0), ...u16(0),
                  ...u16(0), ...u16(0), ...u32(crc), ...u32(data.length), ...u32(data.length),
                  ...u16(nameB.length), ...u16(0), ...u16(0), ...u16(0), ...u16(0),
                  ...u32(0), ...u32(offset), ...nameB]);
    offset += local.length + nameB.length + data.length;
  });
  const dir = [].concat(...central);
  const end = [...u32(0x06054b50), ...u16(0), ...u16(0), ...u16(files.length), ...u16(files.length),
               ...u32(dir.length), ...u32(offset), ...u16(0)];
  return new Blob([...parts, new Uint8Array(dir), new Uint8Array(end)],
                  { type: mime || 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' });
}

function xlEsc(v) {
  return String(v).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    // Excel rejects the control characters a pasted cell can carry.
    .replace(/[\x00-\x08\x0B\x0C\x0E-\x1F]/g, '');
}
function xlCol(i) {
  let s = '';
  for (i += 1; i > 0; i = Math.floor((i - 1) / 26)) s = String.fromCharCode(65 + (i - 1) % 26) + s;
  return s;
}
function xlSheet(rows) {
  const body = rows.map((row, r) => {
    const cells = row.map((v, c) => {
      const ref = xlCol(c) + (r + 1);
      if (v === null || v === undefined || v === '') return '';
      if (typeof v === 'number' && isFinite(v)) return `<c r="${ref}"><v>${v}</v></c>`;
      return `<c r="${ref}" t="inlineStr"><is><t xml:space="preserve">${xlEsc(v)}</t></is></c>`;
    }).join('');
    return `<row r="${r + 1}">${cells}</row>`;
  }).join('');
  // Without <dimension> a reader that streams the sheet cannot tell how big it is, and
  // reports the row count as unknown rather than wrong — which is worse.
  const wide = rows.reduce((n, r) => Math.max(n, r.length), 0);
  const dim = rows.length ? `A1:${xlCol(Math.max(0, wide - 1))}${rows.length}` : 'A1';
  return `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><dimension ref="${dim}"/><sheetData>${body}</sheetData></worksheet>`;
}
// Excel's own rules: 31 characters, and none of : \ / ? * [ ]
function xlName(n, used) {
  let base = String(n).replace(/[:\\\/?*\[\]]/g, ' ').trim().slice(0, 31) || 'Sheet';
  let name = base, i = 2;
  while (used.has(name)) { name = base.slice(0, 28) + '_' + i++; }
  used.add(name);
  return name;
}
function xlsxBlob(sheets) {
  const used = new Set();
  const named = sheets.map(s => ({ name: xlName(s.name, used), rows: s.rows }));
  const files = [
    { name: '[Content_Types].xml', data: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>` +
      named.map((_, i) => `<Override PartName="/xl/worksheets/sheet${i + 1}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>`).join('') +
      `</Types>` },
    { name: '_rels/.rels', data: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>` },
    { name: 'xl/workbook.xml', data: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>` +
      named.map((s, i) => `<sheet name="${xlEsc(s.name)}" sheetId="${i + 1}" r:id="rId${i + 1}"/>`).join('') +
      `</sheets></workbook>` },
    { name: 'xl/_rels/workbook.xml.rels', data: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">` +
      named.map((_, i) => `<Relationship Id="rId${i + 1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet${i + 1}.xml"/>`).join('') +
      `</Relationships>` },
  ];
  named.forEach((s, i) => files.push({ name: `xl/worksheets/sheet${i + 1}.xml`, data: xlSheet(s.rows) }));
  return zipStore(files);
}

// --- Pretest -----------------------------------------------------------------------
// Two things live on this tab: the round's own test-case results (from the Facets and
// PCTS workbooks) and the bug tickets they produced. CP and AA are kept apart all the
// way through, because their denominators are not comparable — CP runs every case it
// has, AA leaves 299 N/A and 92 unrun, so one combined "CPAA pass rate" would quietly
// average a tested platform with a half-tested one.
const PT_RES_ORDER = ['Pass', 'Fail', 'Block', 'Not executed', 'N/A', 'Other'];
const PT_EXECUTED = ['Pass', 'Fail', 'Block'];
const PT_COLOR = { Pass: 'var(--good)', Fail: 'var(--critical)', Block: 'var(--warning)' };

function ptPct(n, d) { return d ? (n / d * 100) : 0; }
function ptPctText(n, d) { return d ? ptPct(n, d).toFixed(1) + '%' : '—'; }

// Returns the segments only. The caller supplies the track, because a segment's width
// is a percentage of its parent: wrapping these in a second, unsized span would make
// every one of them 0px wide.
function ptSplitSegments(counts, executed) {
  return PT_EXECUTED.filter(k => counts[k])
    .map(k => `<span style="width:${ptPct(counts[k], executed).toFixed(2)}%;` +
              `background:${PT_COLOR[k]}" title="${k} ${counts[k]}"></span>`).join('');
}

// Every ticket the export knows about, so a bug raised during the round can be shown
// with the state it is in now rather than the state it was in when it was written down.
let PT_TICKET_INDEX = null;
function ptTicket(key) {
  if (!PT_TICKET_INDEX) {
    PT_TICKET_INDEX = new Map();
    [RAW.tickets, BUGS, PRETEST, RAW.watch, RAW.swe3].forEach(list => {
      (list || []).forEach(r => { if (r && r.key && !PT_TICKET_INDEX.has(r.key)) PT_TICKET_INDEX.set(r.key, r); });
    });
  }
  return PT_TICKET_INDEX.get(key) || null;
}

// Which platform a bug belongs to is read off its own title, not off which workbook
// happened to list it: the test team writes the suite into the summary, and a ticket
// can end up in one workbook while being about the other. PCTS means Android Auto,
// Facets means CarPlay, and a title that names neither is counted against both rather
// than guessed at — a bug nobody tied to a suite is one that could be either.
const PT_RE_AA = /PCTS/i;
const PT_RE_CP = /Facets?/i;
function ptBugPlatforms(summary) {
  const s = summary || '';
  const aa = PT_RE_AA.test(s), cp = PT_RE_CP.test(s);
  // A title naming both suites ("[PCTS-…] [Facets-…]") is a bug on both sides.
  if (aa && !cp) return ['AA'];
  if (cp && !aa) return ['CP'];
  return ['CP', 'AA'];
}

// One bug key with its live Jira status beside it, for the test-case lists.
function ptBugRef(k) {
  const tk = ptTicket(k);
  const st = tk ? bugStatusBadge(tk)
                : `<span class="badge unknown" title="${esc(t('pt_bug_unknown'))}">?</span>`;
  return `<span class="pt-bugref"><a href="${ticketUrl(k)}" target="_blank">${esc(k)}</a>${st}${bugRiskBadge(k)}</span>`;
}
function ptBugStatusText(k) {
  const tk = ptTicket(k);
  return `${k} (${tk ? tk.status : t('pt_bug_unknown')})`;
}

// Test cases whose result and linked bugs disagree. Only bugs found in the export can be
// judged; a Fail with any bug of unknown status is left alone, since that one may be open.
// A failure the remark puts down to the CCR (Apple's certification config, not our code)
// is expected to stay Fail while the bug is closed, so it is not a mismatch.
const PT_MIS_SKIP_RE = /\bCCR\b/i;
function ptMismatchKind(c) {
  const ks = c.bugs || [];
  if (!ks.length) return '';
  if (PT_MIS_SKIP_RE.test(c.remark || '')) return '';
  const tks = ks.map(ptTicket);
  const known = tks.filter(Boolean);
  if (!known.length) return '';
  if ((c.res === 'Fail' || c.res === 'Block') && known.length === ks.length && known.every(x => x.done)) return 'failDone';
  if (c.res === 'Pass' && known.some(x => !x.done)) return 'passOpen';
  return '';
}

// The bug list is the union of three places a pretest bug can be recorded: either
// workbook's BugList, and the pretest label in Jira. Taking only the workbooks would
// drop the tickets raised after the sheet was last saved.
function ptBugRows() {
  const out = new Map();
  ((PRETEST_CASES && PRETEST_CASES.bugs) || []).forEach(b => {
    out.set(b.key, { key: b.key, src: b.src.slice(), cases: b.cases || 0,
                     tagged: b.tagged || 0, taggedBy: b.tagged_by || {},
                     replaces: b.replaces || [],
                     summary: b.summary || '', comment: b.comment || '' });
  });
  (PRETEST || []).forEach(r => {
    const hit = out.get(r.key);
    if (hit) { if (!hit.src.includes('Jira')) hit.src.push('Jira'); }
    else out.set(r.key, { key: r.key, src: ['Jira'], cases: 0, tagged: 0, taggedBy: {},
                          summary: r.summary || '', comment: '' });
  });
  return [...out.values()].map(b => {
    const tk = ptTicket(b.key);
    const summary = b.summary || (tk && tk.summary) || '';
    return Object.assign(b, {
      summary,
      status: tk ? tk.status : '',
      done: tk ? !!tk.done : false,
      assignee: tk ? tk.assignee : '',
      known: !!tk,
      from: b.src.slice(),          // where it was recorded, kept for the chip's tooltip
      src: ptBugPlatforms(summary),
    });
  }).sort((a, b) => Math.max(b.tagged, b.cases) - Math.max(a.tagged, a.cases)
                    || a.key.localeCompare(b.key));
}

// The bugs a platform's own workbook raised. A ticket that hit both lists counts for
// both, because it is open work on both sides.
let PT_BUGS = null;
function ptAllBugs() {
  if (!PT_BUGS) PT_BUGS = ptBugRows();
  return PT_BUGS;
}
function ptPlatformBugs(id) {
  return ptAllBugs().filter(b => b.src.includes(id));
}

// The Pretest Bug list's column count — the comment thread row spans all of them.
const PT_BUG_COLS = 7;

// The newest comment on a ticket, one line under its summary, so a meeting can read the
// latest word on every bug without opening each thread. The full thread is behind 💬.
function ptLatestComment(key) {
  const list = bugComments(key);
  if (!list.length) return '';
  const c = list[list.length - 1];
  const more = list.length > 1 ? ` <span class="pt-lastcmt-more">${esc(t('pt_cmt_more', list.length - 1))}</span>` : '';
  return `<div class="pt-lastcmt"><span class="txt">${esc(c.text)}</span>` +
         `<span class="who">— ${esc(c.by || '?')} · ${esc((c.at || '').slice(0, 10))}</span>${more}</div>`;
}

// --- Pretest bug board ("Bug 看板" view of the Overall bug status card) ---------------
// The same tickets as the Bug list below (ptAllBugs), as cards on a board whose columns
// are dates the team sets itself. A card sits in the column it was dragged to; one never
// dragged anywhere sits in "未排定". Dropdowns narrow the board to one team, platform or
// assignee. A card shows only key / assignee / status; clicking it opens the rest:
// summary, platform, team, Jira due date, the Jira comment thread (newest few, from
// jira_export_comments.json) and the dashboard's own 💬 thread.
//
// The board lives in pretest_deadlines.json — {lanes: [{date, label}], cards: {key: date}}
// — committed from the browser like the other *_notes files. Each change is its own
// GET-then-PUT on the file, so two people moving different cards merge instead of
// overwriting each other.
const JIRA_COMMENTS = RAW.jira_comments || null;   // null = this build predates the file
const GITHUB_PT_DL_PATH = 'pretest_deadlines.json';
const PT_DL = Object.assign({ updated_at: null, updated_by: null, lanes: [], cards: {} },
                            RAW.pretest_deadlines || {});
// Two boards share this code and the same pretest_deadlines.json — so a date set on one
// shows on the other:
//   pretest — the Pretest tab: every pretest bug;
//   bug     — the Bug tab: the pretest bugs plus every other bug whose Jira Priority is
//             Highest or that has a topic flag in bug_flags.json, e.g. "AA design"
//             (those carry no Pretest chip and never appear on the Pretest board).
// Each board keeps its own filters. PTG / PTG_ACTIVE point at whichever board is being
// drawn or handled right now; every entry point (draw, event handler, dialog) switches
// them first with ptgUse(ctx), so the helpers below can stay context-free.
function ptgLoadPrefs(storeKey) {
  const st = { team: '', plat: '', who: '', scope: 'open', q: '', risk: '', blk: '' };   // risk: '' any, '*' all risks, 'flag:<label>' a yellow flag, else a risk tag
  try {
    const saved = JSON.parse(localStorage.getItem(storeKey) || '{}');
    ['team', 'plat', 'who'].forEach(k => { if (typeof saved[k] === 'string') st[k] = saved[k]; });
    if (['open', 'all'].includes(saved.scope)) st.scope = saved.scope;
    if (['nostat', 'nolink', 'only'].includes(saved.blk)) st.blk = saved.blk;
    st.risk = saved.risk === true ? '*' : (typeof saved.risk === 'string' ? saved.risk : '');
  } catch (e) { /* no storage */ }
  return st;
}
const PTG_CTX = {
  pretest: { kind: 'pretest', prefsKey: 'cpaaPtBoard', state: ptgLoadPrefs('cpaaPtBoard'), rows: () => ptgPretestRows() },
  bug: { kind: 'bug', prefsKey: 'cpaaBugBoard', state: ptgLoadPrefs('cpaaBugBoard'), rows: () => ptgBugBoardRows() },
};
let PTG_ACTIVE = PTG_CTX.pretest;
let PTG = PTG_ACTIVE.state;
function ptgUse(ctx) { PTG_ACTIVE = ctx; PTG = ctx.state; }
// Mounted boards' redraws, so a change made on one board repaints the other.
const PTB_REDRAW = {};
function ptbSyncOthers(kind) {
  const keep = PTG_ACTIVE;
  Object.keys(PTB_REDRAW).forEach(k => { if (k !== kind) PTB_REDRAW[k](); });
  ptgUse(keep);
}
function ptgSavePrefs() {
  try { localStorage.setItem(PTG_ACTIVE.prefsKey, JSON.stringify({ team: PTG.team, plat: PTG.plat, who: PTG.who, scope: PTG.scope, risk: PTG.risk, blk: PTG.blk })); }
  catch (e) { /* no storage */ }
}

function ptgJira(key) { return (JIRA_COMMENTS && JIRA_COMMENTS[key]) || null; }
function ptgToday() { return ptDayIso(new Date(Date.now() + 8 * 3600000)); }
function ptgDaysBetween(a, b) {
  return Math.round((new Date(b + 'T00:00:00Z') - new Date(a + 'T00:00:00Z')) / 86400000);
}
function ptgRel(date) {
  const d = ptgDaysBetween(ptgToday(), date);
  return d < 0 ? t('ptg_due_days_over', -d) : d === 0 ? t('ptg_due_today') : t('ptg_due_days_left', d);
}
function ptgWeekday(date) {
  const i = new Date(date + 'T00:00:00Z').getUTCDay();
  return LANG === 'en' ? ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'][i] : '週' + '日一二三四五六'[i];
}
function ptgLinkify(s) {
  return esc(s).replace(/https?:\/\/[^\s<>"']+/g, u => `<a href="${u}" target="_blank" rel="noopener">${u}</a>`);
}
function ptgFmtAt(at) {
  // Jira writes "2026-11-26T10:45:21.127+0800" — already Taipei wall-clock time.
  const m = /^(\d{4}-\d{2}-\d{2})T(\d{2}:\d{2})/.exec(at || '');
  return m ? `${m[1]} ${m[2]}` : (at || '').slice(0, 16);
}
function ptgWho(r) { return r.assignee === 'Unassigned' ? t('ptg_unassigned') : (r.assignee || '—'); }

// Every ticket the active board can show, with the fields it filters on.
function ptgRows() { return PTG_ACTIVE.rows(); }
function ptgPretestRows() {
  return ptAllBugs().map(b => {
    const tk = ptTicket(b.key) || {};
    const team = b.known ? effTeam(tk) : 'Unknown';
    return Object.assign({}, b, {
      team,
      isTs: /^TS_/.test(team),
      due: tk.due || null,
      priority: tk.priority || '',
      statusCategory: tk.statusCategory,
      assignee: b.assignee || (b.known ? 'Unassigned' : ''),
      pretest: true,
    });
  });
}
// The Bug tab's board: every pretest bug, plus every other bug whose Jira Priority is
// Highest or that carries a topic flag such as "AA design" (not the plain Priority flag).
// A bug that is also a pretest bug is listed once, as a pretest bug.
function ptgBugBoardRows() {
  const out = ptgPretestRows();
  const seen = new Set(out.map(r => r.key));
  (BUGS || []).forEach(b => {
    if (seen.has(b.key) || (b.priority !== 'Highest' && !bugHasTopicFlag(b.key))) return;
    const team = effTeam(b);
    out.push({
      key: b.key, summary: b.summary || '', status: b.status, done: !!b.done, known: true,
      statusCategory: b.statusCategory, assignee: b.assignee || 'Unassigned',
      team, isTs: /^TS_/.test(team), due: b.due || null, priority: b.priority,
      src: [], from: [], cases: 0, tagged: 0, taggedBy: {}, replaces: [], pretest: false,
    });
  });
  return out;
}
// What the dropdowns choose from: scope and platform only, so picking a team never
// empties the team list itself.
function ptgBaseRows() {
  let rows = ptgRows();
  if (PTG.scope === 'open') rows = rows.filter(r => r.known && !r.done);
  if (PTG.plat === '__pt') rows = rows.filter(r => r.pretest);
  else if (PTG.plat === '__hi') rows = rows.filter(r => !r.pretest && r.priority === 'Highest');
  else if (PTG.plat) rows = rows.filter(r => r.src.includes(PTG.plat));
  return rows;
}
function ptgFiltered() {
  const q = PTG.q.trim().toLowerCase();
  let rows = ptgBaseRows();
  if (PTG.team) rows = rows.filter(r => r.team === PTG.team);
  if (PTG.who) rows = rows.filter(r => r.assignee === PTG.who);
  if (PTG.risk === '*') rows = rows.filter(r => bugIsRisk(r.key));
  else if (PTG.risk.startsWith('flag:')) rows = rows.filter(r => bugFlagLabel(r.key) === PTG.risk.slice(5));
  else if (PTG.risk) rows = rows.filter(r => bugRiskLabel(r.key) === PTG.risk);
  // Blocked filter: "status" = Jira status says Blocked; "blocked" also counts an open card
  // that Jira links as "is blocked by" an NR1LB ticket, whatever its own status.
  if (PTG.blk) {
    const stat = r => /\bblocked\b/i.test(r.status || '');
    const any = r => stat(r) || ptgBlockers(r).length > 0;
    if (PTG.blk === 'nostat') rows = rows.filter(r => !stat(r));
    else if (PTG.blk === 'nolink') rows = rows.filter(r => !any(r));
    else if (PTG.blk === 'only') rows = rows.filter(any);
  }
  if (q) rows = rows.filter(r => {
    const j = ptgJira(r.key);
    return r.key.toLowerCase().includes(q) || (r.summary || '').toLowerCase().includes(q) ||
      (r.assignee || '').toLowerCase().includes(q) || (r.status || '').toLowerCase().includes(q) ||
      bugTagText(r.key).includes(q) ||
      ptgSubtasks(r.key).some(s => `${s.k} ${s.t} ${s.a} ${s.s}`.toLowerCase().includes(q)) ||
      bugComments(r.key).some(c => (c.text || '').toLowerCase().includes(q)) ||
      ((j && j.items) || []).some(c => (c.text || '').toLowerCase().includes(q));
  });
  return rows;
}

function ptgLanes() { return (PT_DL.lanes || []).slice().sort((a, b) => a.date.localeCompare(b.date)); }
// A card whose date has no column any more (deleted elsewhere) falls back to 未排定.
function ptgLaneOf(key) {
  const d = (PT_DL.cards || {})[key];
  return d && (PT_DL.lanes || []).some(l => l.date === d) ? d : '';
}

function ptgStatusBadge(r) {
  return r.known ? bugStatusBadge(r)
                 : `<span class="badge unknown" title="${esc(t('pt_bug_unknown'))}">?</span>`;
}
// Jira subtasks of a ticket (subtasks.json, refreshed with every build), open ones first.
// Cards list them expanded; a card the reader folds stays folded in that browser.
const SUBTASKS = RAW.subtasks || {};
const PTB_SUB_FOLD_KEY = 'cpaaBoardSubFolded';
const PTB_SUB_FOLDED = (() => {
  try { return new Set(JSON.parse(localStorage.getItem(PTB_SUB_FOLD_KEY) || '[]')); } catch (e) { return new Set(); }
})();
function ptgSubtasks(key) {
  const rank = s => s.cat === 'done' ? 1 : 0;
  return (SUBTASKS[key] || []).slice().sort((a, b) => rank(a) - rank(b));
}
function ptgSubFold(key) {
  if (!PTB_SUB_FOLDED.delete(key)) PTB_SUB_FOLDED.add(key);
  try { localStorage.setItem(PTB_SUB_FOLD_KEY, JSON.stringify([...PTB_SUB_FOLDED])); } catch (e) { /* no storage */ }
}
function ptgSubRowsHtml(subs) {
  return subs.map(s => `<div class="ptb-sub-row${s.cat === 'done' ? ' done' : ''}" title="${esc(s.t)}">
      <div class="l1"><a class="lb" href="${esc(ticketUrl(s.k))}" target="_blank" rel="noopener" draggable="false">${esc(s.k)}</a>
        <span class="badge ${s.cat === 'done' ? 'done' : s.cat === 'indeterminate' ? 'progress' : 'todo'}">${esc(s.s || '?')}</span>
        <span class="a">${esc(s.a || t('ptg_unassigned'))}</span></div>
      <div class="t">${esc(s.t)}</div></div>`).join('');
}
function ptgSubHead(subs) { return t('ptb_sub_head', subs.filter(s => s.cat === 'done').length, subs.length); }
function ptgSubCardHtml(key) {
  const subs = ptgSubtasks(key);
  if (!subs.length) return '';
  const open = !PTB_SUB_FOLDED.has(key);
  return `<div class="ptb-sub"><button type="button" class="ptb-sub-tg" data-ptb-sub="${esc(key)}" aria-expanded="${open}"
      title="${esc(t('ptb_sub_tip'))}">${open ? '▾' : '▸'} ${esc(ptgSubHead(subs))}</button>${open ? ptgSubRowsHtml(subs) : ''}</div>`;
}
// A risk card also carries the ticket's newest dashboard note — the "why" behind the mark.
function ptgRiskNoteHtml(key) {
  const list = bugComments(key);
  const c = list[list.length - 1];
  if (!c) return `<div class="note empty">${esc(t('ptb_risk_no_note'))}</div>`;
  const flat = String(c.text || '').replace(/\s+/g, ' ').trim();
  return `<div class="note">${esc(flat)} <span class="who">— ${esc(c.by || '?')} · ${esc((c.at || '').slice(5, 10).replace('-', '/'))}</span></div>`;
}
// Open cards whose Jira links say "is blocked by" the same NR1LB ticket(s) are drawn as
// one group per column, and dragging the group moves every card in it.
function ptgBlockers(r) {
  // Any open card counts, whatever its own status says (e.g. In Progress while waiting on Harman):
  // the Jira "is blocked by" link is what makes it blocked.
  if (!r.known || r.done) return [];
  const out = new Map();
  ((ptTicket(r.key) || {}).lk || []).forEach(l => {
    if (l && typeof l === 'object' && /^NR1LB-\d+$/.test(l.k || '') && /blocked by/i.test(l.r || '')) out.set(l.k, l.s || '');
  });
  return [...out.entries()].sort((a, b) => a[0].localeCompare(b[0], undefined, { numeric: true }))
    .map(([k, st]) => ({ k, s: st }));
}
function ptgGroupKey(r) { return ptgBlockers(r).map(b => b.k).join(' + '); }
// Every card of this board (filters ignored) in column `lane` that shares blocker set `gkey`.
// A group is the whole set: dragging it moves the cards the filters hide as well, so one
// NR1LB ticket's bugs never end up split across dates by a filtered drag.
function ptgGroupMembers(gkey, lane, rows) {
  return (rows || ptgRows()).filter(r => ptgLaneOf(r.key) === lane && ptgGroupKey(r) === gkey);
}
// A column's cards in their sorted order, with each blocker set that has 2+ cards in this
// column (counting hidden ones) folded into one item at the position of its first card.
function ptgLaneItems(cards) {
  const all = ptgRows();
  const byKey = new Map();
  cards.forEach(r => { const g = ptgGroupKey(r); if (g) byKey.set(g, (byKey.get(g) || []).concat([r])); });
  const items = [], placed = new Set();
  cards.forEach(r => {
    const g = ptgGroupKey(r);
    if (!g) { items.push({ card: r }); return; }
    if (placed.has(g)) return;
    const lane = ptgLaneOf(r.key);
    const total = ptgGroupMembers(g, lane, all).length;
    if (total < 2) { items.push({ card: r }); return; }
    placed.add(g);
    items.push({ group: { key: g, lane, total, blockers: ptgBlockers(r), cards: byKey.get(g) } });
  });
  return items;
}
// NR1LB keys in a group header / card chip open the ticket in Jira (new tab).
function ptgBlockerLinks(blockers, withStatus) {
  return blockers.map(b => `<a class="lb" href="${esc(ticketUrl(b.k))}" target="_blank" rel="noopener" draggable="false">${esc(b.k)}</a>` +
    (withStatus && b.s ? ` (${esc(b.s)})` : '')).join(' + ');
}
function ptgGroupHtml(g) {
  const names = ptgBlockerLinks(g.blockers, true);
  const n = g.total > g.cards.length ? t('ptb_group_hidden', g.cards.length, g.total) : String(g.cards.length);
  return `<div class="ptb-group" draggable="true" data-ptb-group="${esc(g.cards.map(r => r.key).join(','))}"
      data-ptb-gkey="${esc(g.key)}" data-ptb-glane="${esc(g.lane)}" title="${esc(t('ptb_group_tip'))}">
    <div class="ptb-group-hd"><span>🔗 ${t('ptb_group_head', names)}</span><span class="n">${esc(n)}</span></div>
    ${g.cards.map(r => ptgCardHtml(r, true)).join('')}
  </div>`;
}
function ptgCardHtml(r, inGroup) {
  const risk = bugIsRisk(r.key);
  const bl = inGroup ? [] : ptgBlockers(r);
  return `<div class="ptb-card${r.known && r.done ? ' done' : ''}${risk ? ' risk' : ''}" draggable="${inGroup ? 'false' : 'true'}" tabindex="0" role="button"
      data-ptb-card="${esc(r.key)}" title="${esc(r.summary)}">
    <div class="k">${esc(r.key)}${bugFlagBadge(r.key)}</div>
    ${bl.length ? `<div class="blk">🔗 ${t('ptb_group_head', ptgBlockerLinks(bl, false))}</div>` : ''}
    <div class="who">👤 ${esc(ptgWho(r))}</div>
    <div class="st">${ptgStatusBadge(r)}${PTG_ACTIVE.kind === 'bug' && r.pretest ? `<span class="badge pt-chip">Pretest</span>` : ''}</div>
    ${risk ? ptgRiskNoteHtml(r.key) : ''}
    ${ptgSubCardHtml(r.key)}
  </div>`;
}
function ptgLaneHtml(lane, cards) {
  const today = ptgToday();
  const openN = cards.filter(r => r.known && !r.done).length;
  let cls = 'ptb-lane', head;
  if (!lane) {
    cls += ' unplanned';
    head = `<div class="t"><div class="d">${esc(t('ptb_unplanned'))}</div>
      <div class="sub">${esc(t('ptb_unplanned_sub'))}</div></div>`;
  } else {
    const d = ptgDaysBetween(today, lane.date);
    if (d < 0 && openN) cls += ' past';
    else if (d >= 0 && d <= 3) cls += ' soon';
    head = `<div class="t"><div class="d">${esc(lane.date.slice(5).replace('-', '/'))} ${esc(ptgWeekday(lane.date))}</div>
      <div class="sub"><span class="rel">${esc(ptgRel(lane.date))}</span>${lane.label ? ' · ' + esc(lane.label) : ''}</div></div>`;
  }
  const date = lane ? lane.date : '';
  return `<div class="${cls}" data-ptb-lane="${esc(date)}">
    <div class="ptb-lane-hd">${head}<span class="n">${cards.length}</span>
      ${lane ? `<button type="button" class="ic edit" data-ptb-edit-lane="${esc(date)}" title="${esc(t('ptb_edit_lane'))}">✎</button>
      <button type="button" class="ic" data-ptb-del-lane="${esc(date)}" title="${esc(t('ptb_del_lane'))}">✕</button>` : ''}
    </div>
    <div class="ptb-lane-body" data-ptb-drop="${esc(date)}">
      ${cards.length ? ptgLaneItems(cards).map(it => it.group ? ptgGroupHtml(it.group) : ptgCardHtml(it.card)).join('') : `<div class="ptb-hint">${esc(t('ptb_drop_here'))}</div>`}
    </div>
  </div>`;
}
function ptgColumns(rows) {
  const pr = p => { const i = PRIORITY_ORDER.indexOf(p); return i < 0 ? 99 : i; };
  const cols = [{ lane: null, cards: [] }].concat(ptgLanes().map(l => ({ lane: l, cards: [] })));
  const byDate = new Map(cols.map(c => [c.lane ? c.lane.date : '', c]));
  rows.forEach(r => byDate.get(ptgLaneOf(r.key)).cards.push(r));
  cols.forEach(c => c.cards.sort((a, b) =>
    ((a.known && a.done) - (b.known && b.done)) || (bugIsRisk(b.key) - bugIsRisk(a.key)) || pr(a.priority) - pr(b.priority) || a.key.localeCompare(b.key)));
  return cols;
}

function ptgText(cols) {
  const out = [`Pretest bugs — ${ptgToday()}`];
  cols.forEach(c => {
    if (!c.cards.length) return;
    const name = c.lane ? `${c.lane.date}${c.lane.label ? ' ' + c.lane.label : ''}` : t('ptb_unplanned');
    out.push('', `■ ${name} (${c.cards.length})`);
    c.cards.forEach(r => out.push(`  - ${bugIsRisk(r.key) ? '⚠' + (bugRiskLabel(r.key) ? '[' + bugRiskLabel(r.key) + ']' : '') + ' ' : ''}${r.key} [${r.known ? r.status : '?'}]${ptgGroupKey(r) ? ' 🔗' + ptgGroupKey(r) : ''} ${r.assignee || '—'} · ${r.summary}`));
  });
  return out.join('\n');
}

// --- the detail dialog ---
function ptgDetailHtml(r) {
  const j = ptgJira(r.key);
  let jira;
  if (!JIRA_COMMENTS) jira = `<div class="item" style="color:var(--muted)">${esc(t('ptg_jira_missing'))}</div>`;
  else if (!j || !(j.items || []).length) jira = `<div class="item" style="color:var(--muted)">${esc(t('ptg_jira_none'))}</div>`;
  else {
    jira = j.items.slice().reverse().map(c => `<div class="item">
        <div class="hd"><b>${esc(c.by || '?')}</b> · ${esc(ptgFmtAt(c.at))}</div>
        <div class="body">${ptgLinkify(c.text)}</div></div>`).join('');
    if (j.total > j.items.length) {
      jira += `<div class="item"><a href="${ticketUrl(r.key)}" target="_blank">${esc(t('ptg_jira_more', j.items.length, j.total))}</a></div>`;
    }
  }
  let due = esc(t('ptg_no_due'));
  if (r.due) {
    const d = ptgDaysBetween(ptgToday(), r.due);
    const cls = r.done ? '' : d < 0 ? 'over' : d <= 3 ? 'soon' : '';
    due = `<span class="ptg-due ${cls}">${esc(r.due)}${r.done ? '' : ' · ' + esc(ptgRel(r.due))}</span>`;
  }
  const cur = ptgLaneOf(r.key);
  const laneSel = `<select data-ptb-move="${esc(r.key)}">
      <option value="">${esc(t('ptb_unplanned'))}</option>
      ${ptgLanes().map(l => `<option value="${esc(l.date)}"${l.date === cur ? ' selected' : ''}>${esc(l.date)}${l.label ? ' · ' + esc(l.label) : ''}</option>`).join('')}
    </select> <span class="save-state" data-ptb-state></span>`;
  return `<div class="hd">
      <a href="${ticketUrl(r.key)}" target="_blank">${esc(r.key)}</a>${bugFlagBadge(r.key)}
      <button type="button" class="close" data-ptb-close aria-label="close">✕</button>
    </div>
    <div class="sum">${esc(r.summary)}</div>
    <dl class="ptb-facts">
      <dt>${esc(t('ptb_f_plat'))}</dt><dd>${r.src.length ? r.src.map(s => `<span class="pt-src">${esc(s)}</span>`).join('') : '—'}${r.pretest ? ' <span class="badge pt-chip">Pretest</span>' : ''}</dd>
      <dt>Priority</dt><dd>${esc(r.priority || '—')}</dd>
      <dt>${esc(t('ptb_f_team'))}</dt><dd>${esc(r.team)}</dd>
      <dt>${esc(t('ptb_f_who'))}</dt><dd>${esc(ptgWho(r))}</dd>
      <dt>${esc(t('ptb_f_status'))}</dt><dd>${ptgStatusBadge(r)}</dd>
      <dt>${esc(t('ptb_f_jira_due'))}</dt><dd>${due}</dd>
      <dt>${esc(t('ptb_f_lane'))}</dt><dd>${laneSel}</dd>
      <dt>${esc(t('ptb_f_risk'))}</dt><dd>
        <div class="ptb-risk-row">
        <button type="button" class="btn small ptb-risk-btn${bugIsRisk(r.key) ? ' on' : ''}" data-ptb-risk="${esc(r.key)}">${esc(t(bugIsRisk(r.key) ? 'ptb_risk_off' : 'ptb_risk_on'))}</button>
        <input type="text" data-ptb-risk-label list="ptbRiskTags" maxlength="40"
               placeholder="${esc(t('ptb_risk_label_ph'))}" value="${esc(bugRiskLabel(r.key))}">
        <datalist id="ptbRiskTags">${bugRiskLabels().map(g => `<option value="${esc(g)}">`).join('')}</datalist>
        <button type="button" class="btn small" data-ptb-risk-save>${esc(t('ptb_risk_label_save'))}</button>
        <span class="save-state" data-ptb-risk-state></span>
        </div>
        <div class="caption" style="margin:4px 0 0">${esc(t('ptb_risk_hint'))}</div></dd>
    </dl>
    <div class="ptg-detail">
      ${(subs => subs.length ? `<div><h4>${esc(ptgSubHead(subs))}</h4>${ptgSubRowsHtml(subs)}</div>` : '')(ptgSubtasks(r.key))}
      <div><h4>${esc(t('ptg_jira_cmts'))}</h4><div class="ptg-jira">${jira}</div></div>
      <div><h4>${esc(t('ptg_dash_cmts'))}</h4>${bugCommentPanelHtml(r.key)}</div>
    </div>`;
}

// --- saving ---
let ptDlQueue = Promise.resolve();
async function ptDlCommitNow(apply) {
  const token = getGithubToken(false);
  if (!token) { alert(t('ptb_need_token')); return false; }
  const apiBase = `https://api.github.com/repos/${GITHUB_REPO}/contents/${GITHUB_PT_DL_PATH}`;
  const hdr = { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' };
  try {
    // Two tries: a 409 means someone else committed between our GET and our PUT.
    for (let attempt = 0; attempt < 2; attempt++) {
      const getResp = await fetch(apiBase + '?ref=main&t=' + Date.now(), { headers: hdr, cache: 'no-store' });
      let sha, remote = {};
      if (getResp.ok) {
        const meta = await getResp.json();
        sha = meta.sha;
        try { remote = JSON.parse(decodeURIComponent(escape(atob((meta.content || '').replace(/\n/g, ''))))); }
        catch (e) { remote = {}; }
      } else if (getResp.status !== 404) {
        throw new Error(ghErr('GET', getResp.status));
      }
      // No file yet (404): start from what this page holds rather than from nothing.
      if (!sha) remote = { lanes: PT_DL.lanes, cards: PT_DL.cards };
      const state = { lanes: (remote.lanes || []).map(l => Object.assign({}, l)),
                      cards: Object.assign({}, remote.cards || {}) };
      apply(state);
      state.lanes.sort((a, b) => a.date.localeCompare(b.date));
      const payload = {
        updated_at: new Date().toISOString(),
        updated_by: traceUserName(false) || t('notes_meta_unknown'),
        lanes: state.lanes, cards: state.cards,
      };
      const b64 = btoa(unescape(encodeURIComponent(JSON.stringify(payload, null, 2))));
      const putResp = await fetch(apiBase, {
        method: 'PUT',
        headers: Object.assign({ 'Content-Type': 'application/json' }, hdr),
        body: JSON.stringify({ message: 'Update pretest bug board via dashboard', content: b64, sha, branch: 'main' }),
      });
      if (putResp.status === 409 && attempt === 0) continue;
      if (!putResp.ok) throw new Error(ghErr('PUT', putResp.status, (await putResp.text()).slice(0, 200)));
      Object.assign(PT_DL, payload);
      return true;
    }
    return false;
  } catch (err) {
    alert(t('ptb_save_error', String((err && err.message) || err)));
    return false;
  }
}
// One commit at a time: each GET has to see the previous PUT.
function ptDlCommit(apply) {
  const run = ptDlQueue.then(() => ptDlCommitNow(apply));
  ptDlQueue = run.catch(() => false);
  return run;
}
// raw.githubusercontent sits behind a CDN that keeps handing out the pre-commit copy for
// up to ~5 minutes, so a reload right after a drag showed the cards back where they were.
// Anyone holding a token (i.e. anyone who can move cards) reads through the Contents API,
// which is never cached; everyone else falls back to raw.
async function ptDlFetchFresh() {
  let token = null;
  try { token = localStorage.getItem('cpaaDashboardGhToken'); } catch (e) { /* no storage */ }
  if (token) {
    try {
      const resp = await fetch(`https://api.github.com/repos/${GITHUB_REPO}/contents/${GITHUB_PT_DL_PATH}?ref=main&t=${Date.now()}`,
        { headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' }, cache: 'no-store' });
      if (resp.ok) {
        const meta = await resp.json();
        return JSON.parse(decodeURIComponent(escape(atob((meta.content || '').replace(/\n/g, '')))));
      }
    } catch (e) { /* fall through to the public copy */ }
  }
  const resp = await fetch(`https://raw.githubusercontent.com/${GITHUB_REPO}/main/${GITHUB_PT_DL_PATH}?t=${Date.now()}`, { cache: 'no-store' });
  return resp.ok ? resp.json() : null;
}
async function ptDlRefresh() {
  try {
    const fresh = await ptDlFetchFresh();
    if (!fresh || typeof fresh !== 'object') return false;
    // raw.githubusercontent is CDN-cached; never step back to an older copy.
    if (PT_DL.updated_at && (!fresh.updated_at || new Date(fresh.updated_at) <= new Date(PT_DL.updated_at))) return false;
    Object.assign(PT_DL, { lanes: fresh.lanes || [], cards: fresh.cards || {},
                           updated_at: fresh.updated_at, updated_by: fresh.updated_by });
    return true;
  } catch (e) { return false; }
}

// --- Board summary ----------------------------------------------------------------
// "🧾 Summary" on the board: a written status of every open pretest bug, built from the
// board's own dates, the risk marks and the notes — CP / AA counts, what lands after the
// danger date (default 12/08, editable), what is overdue or still unscheduled, every risk
// with its reason, and which Harman (NR1LB) tickets the Harman-dependent bugs wait on and
// how many bugs / test cases each one holds up. Copied as HTML so it pastes into the
// 整體現狀 editor with its lists intact.
const PTG_NR1LB_RE = /NR1LB-\d+/g;
function ptgCutoff() {
  try { const v = localStorage.getItem('cpaaPtCutoff'); if (/^\d{4}-\d{2}-\d{2}$/.test(v || '')) return v; } catch (e) { /* no storage */ }
  return '2026-12-08';
}
function ptgMD(date) {
  if (!date) return '';
  // Month/day is enough inside this year; another year is spelled out (2027/02/12).
  return date.slice(0, 4) === ptgToday().slice(0, 4) ? date.slice(5).replace('-', '/') : date.replace(/-/g, '/');
}
function ptgFlat(s, n) {
  const f = String(s || '')
    .replace(/\[((?:\\.|[^\]])*)\]\((https?:[^)\s]+)\)/g, '$1')   // markdown links -> their text
    .replace(/\\([\[\]_*`])/g, '$1')
    .replace(/\s+/g, ' ').trim();
  return n && f.length > n ? f.slice(0, n - 1) + '…' : f;
}
// Every NR1LB key a ticket points at: Jira links first (they carry a status), then
// anything written in its summary, dashboard notes or Jira comments.
function ptgNr1lbRefs(key, summary) {
  const out = new Map();
  const tk = ptTicket(key) || {};
  (tk.lk || []).forEach(l => {
    const k = typeof l === 'string' ? l : l.k;
    if (/^NR1LB-\d+$/.test(k || '')) out.set(k, { k, s: (l && l.s) || '', via: 'link' });
  });
  const texts = [summary || ''];
  bugComments(key).forEach(c => texts.push(c.text || ''));
  const j = ptgJira(key);
  ((j && j.items) || []).forEach(c => texts.push(c.text || ''));
  texts.join('\n').replace(PTG_NR1LB_RE, k => { if (!out.has(k)) out.set(k, { k, s: '', via: 'text' }); return k; });
  return [...out.values()];
}
// Why a ticket is a risk: its newest dashboard note, else the newest Jira comment.
function ptgRiskReason(key) {
  const list = bugComments(key);
  const c = list[list.length - 1];
  if (c) return { text: ptgFlat(c.text, 220), by: c.by, at: (c.at || '').slice(0, 10), src: 'note' };
  const j = ptgJira(key);
  const jc = j && j.items && j.items[j.items.length - 1];
  if (jc) return { text: ptgFlat(jc.text, 220), by: jc.by, at: (jc.at || '').slice(0, 10), src: 'jira' };
  return null;
}
// Test cases (CP / AA, de-duplicated) whose bug list names any of the given tickets.
function ptgCasesFor(keys) {
  const set = new Set(keys);
  const plats = (PRETEST_CASES && PRETEST_CASES.platforms) || {};
  const out = { CP: 0, AA: 0 };
  Object.keys(out).forEach(p => ((plats[p] && plats[p].cases) || []).forEach(c => {
    if ((c.bugs || []).some(k => set.has(k))) out[p]++;
  }));
  return out;
}

function ptgSummaryBlocks(cutoff) {
  const today = ptgToday();
  const all = ptgRows();
  const open = all.filter(r => r.known && !r.done);
  const lanes = ptgLanes();
  const ref = r => `${r.key} (${ptgWho(r)}${r.status ? ' · ' + r.status : ''})`;
  const blocks = [];

  // 1. CP / AA (Pretest board) — Pretest / Highest (Bug board)
  const grp = (name, rows, extra) => {
    const byLane = lanes.map(l => [l, rows.filter(r => ptgLaneOf(r.key) === l.date).length]).filter(x => x[1]);
    const unplanned = rows.filter(r => !ptgLaneOf(r.key)).length;
    const ts = rows.filter(r => r.isTs).length;
    const risk = rows.filter(r => bugIsRisk(r.key)).length;
    return {
      text: t('pts_plat_line', name, rows.length, ts, rows.length - ts, risk),
      sub: (extra || []).concat([
        t('pts_plat_lanes', byLane.map(([l, n]) => `${ptgMD(l.date)}${l.label ? ' ' + l.label : ''}: ${n}`).join(', ') || '—'),
        t('pts_plat_unplanned', unplanned),
      ]),
    };
  };
  if (PTG_ACTIVE.kind === 'bug') {
    const pt = open.filter(r => r.pretest), hi = open.filter(r => !r.pretest);
    blocks.push({ h: t('pts_h_overall', open.length), items: [
      grp('Pretest', pt, [t('pts_bug_pt_split', pt.filter(r => r.src.includes('CP')).length, pt.filter(r => r.src.includes('AA')).length)]),
      grp(t('pts_bug_hi'), hi),
    ] });
  } else {
    const both = open.filter(r => r.src.includes('CP') && r.src.includes('AA')).length;
    blocks.push({ h: t('pts_h_overall', open.length), items: [
      grp('CarPlay (CP)', open.filter(r => r.src.includes('CP'))),
      grp('Android Auto (AA)', open.filter(r => r.src.includes('AA'))),
    ].concat(both ? [{ text: t('pts_both', both) }] : []) });
  }

  // Counts only: the summary says how many, the board itself says which.
  // 2. Dates: after the danger line, on it, overdue, unscheduled
  const laneAfter = r => { const d = ptgLaneOf(r.key); return d && d > cutoff; };
  const late = open.filter(laneAfter);
  const onCut = open.filter(r => ptgLaneOf(r.key) === cutoff);
  const overdue = open.filter(r => { const d = ptgLaneOf(r.key); return d && d < today; });
  const unplanned = open.filter(r => !ptgLaneOf(r.key));
  const unDueLate = unplanned.filter(r => r.due && r.due > cutoff).length;
  const unNoDue = unplanned.filter(r => !r.due).length;
  const dItems = [
    { text: late.length ? t('pts_late', ptgMD(cutoff), late.length) : t('pts_late_none', ptgMD(cutoff)) },
    { text: t('pts_on_cut', ptgMD(cutoff), onCut.length) },
    { text: t('pts_overdue', overdue.length) },
    { text: t('pts_unplanned', unplanned.length), sub: unplanned.length ? [
      t('pts_un_due_late_n', ptgMD(cutoff), unDueLate),
      t('pts_un_no_due_n', unNoDue),
      t('pts_un_due_ok', unplanned.length - unDueLate - unNoDue),
    ] : [] },
  ];
  blocks.push({ h: t('pts_h_dates', ptgMD(cutoff)), items: dItems });

  // 3. Risks, counted per tag
  const risks = open.filter(r => bugIsRisk(r.key));
  const byTag = new Map();
  risks.forEach(r => { const g = bugRiskLabel(r.key) || t('pts_no_tag'); if (!byTag.has(g)) byTag.set(g, []); byTag.get(g).push(r); });
  const tags = [...byTag.entries()].sort((a, b) => b[1].length - a[1].length || a[0].localeCompare(b[0]));
  const parts = list => list.filter(([n]) => n).map(([n, key]) => t(key, n, ptgMD(cutoff))).join(' · ');
  const rItems = tags.map(([g, rows]) => {
    const extra = parts([
      [rows.filter(r => !ptgLaneOf(r.key)).length, 'pts_n_unsched'],
      [rows.filter(laneAfter).length, 'pts_n_after'],
      [rows.filter(r => ptgLaneOf(r.key) === cutoff).length, 'pts_n_on_cut'],
      [rows.filter(r => !ptgRiskReason(r.key)).length, 'pts_n_no_reason'],
    ]);
    return { text: t('pts_risk_tag_n', g, rows.length) + (extra ? `${LANG === 'en' ? ' (' : '('}${extra})` : '') };
  });
  blocks.push({ h: t('pts_h_risk', risks.length), items: rItems.length ? rItems : [{ text: t('pts_risk_none') }] });

  // 4. Harman (NR1LB): per Harman ticket, how many bugs and test cases it holds up
  const lb = new Map();   // NR1LB key -> { status, rows }
  open.forEach(r => ptgNr1lbRefs(r.key, r.summary).forEach(x => {
    if (!lb.has(x.k)) lb.set(x.k, { s: '', rows: [] });
    const e = lb.get(x.k);
    if (x.s) e.s = x.s;
    e.rows.push(r);
  }));
  const lbDone = st => /^(done|closed|resolved|fixed|released)$/i.test(st || '');
  const hItems = [...lb.entries()].sort((a, b) => lbDone(a[1].s) - lbDone(b[1].s) ||
      b[1].rows.length - a[1].rows.length || a[0].localeCompare(b[0])).map(([k, e]) => {
    const cs = ptgCasesFor(e.rows.map(r => r.key));
    const extra = parts([
      [e.rows.filter(r => !ptgLaneOf(r.key) || laneAfter(r)).length, 'pts_n_unsched_or_after'],
      [e.rows.filter(r => !bugIsRisk(r.key)).length, 'pts_n_not_risk'],
    ]);
    return { text: t('pts_lb_line', k, e.s, e.rows.length, cs.CP, cs.AA) + (extra ? `${LANG === 'en' ? ' (' : '('}${extra})` : '') +
                   (lbDone(e.s) ? ' — ' + t('pts_lb_done_short') : '') };
  });
  const harmanNoLb = risks.filter(r => /harman/i.test(bugRiskLabel(r.key)) && !ptgNr1lbRefs(r.key, r.summary).length);
  if (harmanNoLb.length) hItems.push({ text: t('pts_lb_missing', harmanNoLb.length) });
  const allCs = ptgCasesFor([...new Set([...lb.values()].flatMap(e => e.rows.map(r => r.key)))]);
  const lbBugs = new Set([...lb.values()].flatMap(e => e.rows.map(r => r.key))).size;
  blocks.push({ h: t('pts_h_harman_n', lb.size, lbBugs, allCs.CP, allCs.AA), items: hItems.length ? hItems : [{ text: t('pts_lb_none') }] });
  return blocks;
}

function ptgSummaryRender(cutoff) {
  const blocks = ptgSummaryBlocks(cutoff);
  const title = t(PTG_ACTIVE.kind === 'bug' ? 'pts_title_bug' : 'pts_title', ptgToday(), ptgMD(cutoff));
  const li = it => `<li>${esc(it.text)}${(it.sub && it.sub.length) ? `<ul>${it.sub.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}</li>`;
  const html = `<p><strong>${esc(title)}</strong></p>` + blocks.map((b, i) =>
    `<p><strong>${i + 1}. ${esc(b.h)}</strong></p><ul>${b.items.map(li).join('')}</ul>`).join('');
  const text = [title].concat(blocks.map((b, i) => [`${i + 1}. ${b.h}`]
    .concat(b.items.map(it => ['- ' + it.text].concat((it.sub || []).map(x => '    - ' + x)).join('\n'))).join('\n'))).join('\n\n');
  return { html, text };
}

// The summary can be written in Chinese, English, or both (Chinese block, then English),
// independent of the page language. LANG is switched only while the text is built.
function ptgSummaryInLang(cutoff, lang) {
  const keep = LANG;
  try { LANG = lang; return ptgSummaryRender(cutoff); } finally { LANG = keep; }
}
function ptgSummaryFor(cutoff, mode) {
  if (mode !== 'both') return ptgSummaryInLang(cutoff, mode === 'en' ? 'en' : 'zh');
  const zh = ptgSummaryInLang(cutoff, 'zh'), en = ptgSummaryInLang(cutoff, 'en');
  return { html: zh.html + '<hr>' + en.html, text: zh.text + '\n\n----------\n\n' + en.text };
}
function ptgSummaryLangPref() {
  let v = null;
  try { v = localStorage.getItem('cpaaPtSummaryLang'); } catch (e) { /* no storage */ }
  return ['zh', 'en', 'both'].includes(v) ? v : (LANG === 'en' ? 'en' : 'zh');
}

function ptgOpenSummary(ctx) {
  document.querySelectorAll('.ptb-modal').forEach(m => m.remove());
  const modal = document.createElement('div');
  modal.className = 'ptb-modal';
  modal.innerHTML = `<div class="ptb-dialog pts-dialog" role="dialog" aria-modal="true">
    <div class="hd"><strong style="font-size:15px">${esc(t(ctx.kind === 'bug' ? 'pts_heading_bug' : 'pts_heading'))}</strong>
      <button type="button" class="close" data-pts-close aria-label="close">✕</button></div>
    <div class="ptg-controls">
      <span class="lbl">${esc(t('pts_cutoff'))}</span>
      <input type="date" data-pts-cutoff value="${esc(ptgCutoff())}">
      <span class="lbl">${esc(t('pts_lang'))}</span>
      <select data-pts-lang>${[['zh', '中文'], ['en', 'English'], ['both', t('pts_lang_both')]].map(([v, n]) =>
        `<option value="${v}"${ptgSummaryLangPref() === v ? ' selected' : ''}>${esc(n)}</option>`).join('')}</select>
      <button type="button" class="btn small primary" data-pts-copy>${esc(t('pts_copy'))}</button>
      <span class="save-state" data-pts-state></span>
    </div>
    <p class="caption" style="margin:0 0 8px; font-size:12px">${esc(t('pts_caption'))}</p>
    <div class="pts-body notes-html"></div>
  </div>`;
  document.body.appendChild(modal);
  let cur = null;
  const draw = () => {
    ptgUse(ctx);
    cur = ptgSummaryFor(modal.querySelector('[data-pts-cutoff]').value || ptgCutoff(),
                        modal.querySelector('[data-pts-lang]').value);
    modal.querySelector('.pts-body').innerHTML = cur.html;
  };
  const close = () => { document.removeEventListener('keydown', onEsc); modal.remove(); };
  const onEsc = ev => { if (ev.key === 'Escape') close(); };
  document.addEventListener('keydown', onEsc);
  modal.addEventListener('change', ev => {
    if (ev.target.matches('[data-pts-lang]')) {
      try { localStorage.setItem('cpaaPtSummaryLang', ev.target.value); } catch (e) { /* no storage */ }
      draw();
      return;
    }
    if (!ev.target.matches('[data-pts-cutoff]')) return;
    const v = ev.target.value;
    if (/^\d{4}-\d{2}-\d{2}$/.test(v)) { try { localStorage.setItem('cpaaPtCutoff', v); } catch (e) { /* no storage */ } }
    draw();
  });
  modal.addEventListener('click', async ev => {
    if (ev.target === modal || ev.target.closest('[data-pts-close]')) { close(); return; }
    if (!ev.target.closest('[data-pts-copy]')) return;
    const st = modal.querySelector('[data-pts-state]');
    try {
      if (window.ClipboardItem && navigator.clipboard && navigator.clipboard.write) {
        await navigator.clipboard.write([new ClipboardItem({
          'text/html': new Blob([cur.html], { type: 'text/html' }),
          'text/plain': new Blob([cur.text], { type: 'text/plain' }),
        })]);
      } else {
        await navigator.clipboard.writeText(cur.text);
      }
      st.textContent = t('pts_copied');
    } catch (err) {
      const ta = document.createElement('textarea');
      ta.value = cur.text; document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy'); st.textContent = t('pts_copied'); } catch (e2) { st.textContent = ''; }
      ta.remove();
    }
  });
  draw();
}

function ptGroupMount(box, kind) {
  const ctx = PTG_CTX[kind || 'pretest'];
  ptgUse(ctx);
  // Every listener switches the shared helpers to this board before it runs.
  const on = (el, type, fn) => el.addEventListener(type, ev => { ptgUse(ctx); return fn(ev); });
  const platOpts = (ctx.kind === 'bug'
    ? [['__pt', t('ptg_plat_pt')], ['__hi', t('ptg_plat_hi')], ['CP', 'Pretest · CP'], ['AA', 'Pretest · AA']]
    : [['CP', 'CP'], ['AA', 'AA']]);
  box.innerHTML = `
    <div class="ptg-controls">
      <select data-ptg-team></select>
      <select data-ptg-plat>
        <option value="">${esc(t(ctx.kind === 'bug' ? 'ptg_plat_all_bug' : 'ptg_plat_all'))}</option>
        ${platOpts.map(([v, l]) => `<option value="${v}"${PTG.plat === v ? ' selected' : ''}>${esc(l)}</option>`).join('')}
      </select>
      <select data-ptg-who></select>
      <select data-ptg-scope>
        <option value="open"${PTG.scope === 'open' ? ' selected' : ''}>${esc(t('ptg_scope_open'))}</option>
        <option value="all"${PTG.scope === 'all' ? ' selected' : ''}>${esc(t('ptg_scope_all'))}</option>
      </select>
      <select data-ptg-risk></select>
      <select data-ptg-blk>
        ${[['', 'ptg_blk_any'], ['nostat', 'ptg_blk_nostat'], ['nolink', 'ptg_blk_nolink'], ['only', 'ptg_blk_only']]
          .map(([v, k]) => `<option value="${v}"${(PTG.blk || '') === v ? ' selected' : ''}>${esc(t(k))}</option>`).join('')}
      </select>
      <input type="text" class="grow" data-ptg-q placeholder="${esc(t('ptg_search'))}" value="${esc(PTG.q)}">
      <button type="button" class="btn small" data-ptg-copy>${esc(t('ptg_copy'))}</button>
      <button type="button" class="btn small primary" data-ptg-summary>${esc(t('ptg_summary_btn'))}</button>
    </div>
    <div class="ptg-controls">
      <span class="lbl">${esc(t('ptb_new_date'))}</span>
      <input type="date" data-ptb-new-date>
      <input type="text" data-ptb-new-label placeholder="${esc(t('ptb_new_label'))}" style="min-width:200px">
      <button type="button" class="btn small" data-ptb-add>${esc(t('ptb_add'))}</button>
      <button type="button" class="btn small" data-ptb-token title="${esc(t('notes_change_token'))}">🔑</button>
      <span class="save-state" data-ptb-state></span>
    </div>
    <div class="ptg-summary"></div>
    <div class="ptb-board"></div>`;
  const $ = sel => box.querySelector(sel);
  const stateEl = $('[data-ptb-state]');
  const setState = msg => {
    stateEl.textContent = msg;
    if (msg === t('ptb_saved')) setTimeout(() => { if (stateEl.textContent === msg) stateEl.textContent = ''; }, 1800);
  };

  function drawSelects() {
    ptgUse(ctx);
    const base = ptgBaseRows();
    const count = (list, f) => { const m = new Map(); list.forEach(r => m.set(f(r), (m.get(f(r)) || 0) + 1)); return m; };
    const teams = count(base, r => r.team);
    if (PTG.team && !teams.has(PTG.team)) PTG.team = '';
    const rank = k => { const i = TEAM_ORDER.indexOf(k); return i < 0 ? 99 : i; };
    $('[data-ptg-team]').innerHTML = `<option value="">${esc(t('ptg_team_all'))} (${base.length})</option>` +
      [...teams.entries()].sort((a, b) => rank(a[0]) - rank(b[0]) || a[0].localeCompare(b[0]))
        .map(([k, n]) => `<option value="${esc(k)}"${k === PTG.team ? ' selected' : ''}>${esc(k)} (${n})</option>`).join('');
    const tags = bugRiskLabels();
    // The yellow flags (bug_flags.json) share this dropdown, stored as 'flag:<label>'.
    const flags = bugFlagLabels();
    if (PTG.risk && PTG.risk !== '*' && !tags.includes(PTG.risk) &&
        !flags.some(g => 'flag:' + g === PTG.risk)) PTG.risk = '';
    $('[data-ptg-risk]').innerHTML = `<option value="">${esc(t('ptg_risk_any'))}</option>` +
      `<option value="*"${PTG.risk === '*' ? ' selected' : ''}>${esc(t('ptg_risk_only'))}</option>` +
      tags.map(g => `<option value="${esc(g)}"${g === PTG.risk ? ' selected' : ''}>⚠ ${esc(g)}</option>`).join('') +
      flags.map(g => `<option value="${esc('flag:' + g)}"${'flag:' + g === PTG.risk ? ' selected' : ''}>🏷 ${esc(g)}</option>`).join('');
    // The assignee list follows the team choice.
    const inTeam = PTG.team ? base.filter(r => r.team === PTG.team) : base;
    const people = count(inTeam, r => r.assignee);
    if (PTG.who && !people.has(PTG.who)) PTG.who = '';
    $('[data-ptg-who]').innerHTML = `<option value="">${esc(t('ptg_who_all'))} (${inTeam.length})</option>` +
      [...people.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
        .map(([k, n]) => `<option value="${esc(k)}"${k === PTG.who ? ' selected' : ''}>${esc(k === 'Unassigned' ? t('ptg_unassigned') : k)} (${n})</option>`).join('');
  }
  function draw() {
    ptgUse(ctx);
    const rows = ptgFiltered();
    const cols = ptgColumns(rows);
    const today = ptgToday();
    const ts = rows.filter(r => r.isTs).length;
    const late = rows.filter(r => r.known && !r.done && ptgLaneOf(r.key) && ptgLaneOf(r.key) < today).length;
    const unknown = PTG.scope === 'open' && !PTG.team && !PTG.who && !PTG.risk && !PTG.blk
      ? ptAllBugs().filter(b => !b.known && PTG.plat !== '__hi' && (!PTG.plat || PTG.plat === '__pt' || b.src.includes(PTG.plat))).length : 0;
    $('.ptg-summary').innerHTML = [
      `<span>${t('ptg_total', rows.length)}</span>`,
      `<span>${t('ptg_ts', ts, rows.length - ts)}</span>`,
      `<span>${esc(t('ptg_unplanned_n', cols[0].cards.length))}</span>`,
      (n => n ? `<span class="warn">${esc(t('ptg_risk_n', n))}</span>` : '')(rows.filter(r => bugIsRisk(r.key)).length),
      late ? `<span class="warn">${esc(t('ptg_late_n', late))}</span>` : '',
      unknown ? `<span>${esc(t('ptg_unknown_n', unknown))}</span>` : '',
      PT_DL.updated_at ? `<span>${esc(t('ptb_f_updated', `${PT_DL.updated_at.slice(0, 10)} ${PT_DL.updated_by || ''}`))}</span>` : '',
    ].filter(Boolean).join('');
    const board = $('.ptb-board');
    const scrollX = board.scrollLeft;
    board.innerHTML = cols.map(c => ptgLaneHtml(c.lane, c.cards)).join('');
    board.scrollLeft = scrollX;
    box._ptgCols = cols;
  }
  const redrawAll = () => { drawSelects(); draw(); };
  PTB_REDRAW[ctx.kind] = () => { if (box.isConnected) redrawAll(); };

  // Moves a card on screen at once, then saves; a failed save puts it back.
  // Several cards (a blocker group) go in one commit.
  async function moveCards(keys, date) {
    const todo = keys.filter(k => ptgLaneOf(k) !== date);
    if (!todo.length) return true;
    const before = new Map(todo.map(k => [k, ptgLaneOf(k)]));
    const setLocal = pick => {
      PT_DL.cards = Object.assign({}, PT_DL.cards);
      todo.forEach(k => { const d = pick(k); if (d) PT_DL.cards[k] = d; else delete PT_DL.cards[k]; });
    };
    setLocal(() => date);
    draw();
    setState(t('ptb_saving'));
    const ok = await ptDlCommit(s => todo.forEach(k => { if (date) s.cards[k] = date; else delete s.cards[k]; }));
    if (!ok) { setLocal(k => before.get(k)); setState(''); } else setState(t('ptb_saved'));
    draw();
    if (ok) ptbSyncOthers(ctx.kind);
    return ok;
  }
  const moveCard = (key, date) => moveCards([key], date);
  async function laneChange(apply) {
    setState(t('ptb_saving'));
    const ok = await ptDlCommit(apply);
    setState(ok ? t('ptb_saved') : '');
    draw();
    if (ok) ptbSyncOthers(ctx.kind);
    return ok;
  }

  on(box, 'change', e => {
    const el = e.target;
    if (el.matches('[data-ptg-team]')) { PTG.team = el.value; ptgSavePrefs(); redrawAll(); }
    else if (el.matches('[data-ptg-who]')) { PTG.who = el.value; ptgSavePrefs(); draw(); }
    else if (el.matches('[data-ptg-plat]')) { PTG.plat = el.value; ptgSavePrefs(); redrawAll(); }
    else if (el.matches('[data-ptg-scope]')) { PTG.scope = el.value; ptgSavePrefs(); redrawAll(); }
    else if (el.matches('[data-ptg-risk]')) { PTG.risk = el.value; ptgSavePrefs(); draw(); }
    else if (el.matches('[data-ptg-blk]')) { PTG.blk = el.value; ptgSavePrefs(); draw(); }
  });
  on(box, 'input', e => {
    if (e.target.matches('[data-ptg-q]')) { PTG.q = e.target.value; draw(); }
  });

  on(box, 'click', async e => {
    if (e.target.closest('a.lb')) return;   // NR1LB link: let the browser open it, no card dialog
    if (e.target.closest('[data-ptb-token]')) { getGithubToken(true); return; }
    if (e.target.closest('[data-ptg-summary]')) { ptgOpenSummary(ctx); return; }
    const copy = e.target.closest('[data-ptg-copy]');
    if (copy) {
      const text = ptgText(box._ptgCols || []);
      try { await navigator.clipboard.writeText(text); }
      catch (err) {
        const ta = document.createElement('textarea');
        ta.value = text; document.body.appendChild(ta); ta.select();
        try { document.execCommand('copy'); } catch (e2) { /* nothing more to try */ }
        ta.remove();
      }
      const old = copy.textContent; copy.textContent = t('ptg_copied');
      setTimeout(() => { copy.textContent = old; }, 1500);
      return;
    }
    if (e.target.closest('[data-ptb-add]')) {
      const date = $('[data-ptb-new-date]').value;
      const label = $('[data-ptb-new-label]').value.trim();
      if (!/^\d{4}-\d{2}-\d{2}$/.test(date)) { alert(t('ptb_add_need_date')); return; }
      if ((PT_DL.lanes || []).some(l => l.date === date)) { alert(t('ptb_add_exists', date)); return; }
      const ok = await laneChange(s => {
        if (!s.lanes.some(l => l.date === date)) s.lanes.push(label ? { date, label } : { date });
      });
      if (ok) { $('[data-ptb-new-date]').value = ''; $('[data-ptb-new-label]').value = ''; }
      return;
    }
    const edit = e.target.closest('[data-ptb-edit-lane]');
    if (edit) {
      const date = edit.dataset.ptbEditLane;
      const lane = (PT_DL.lanes || []).find(l => l.date === date);
      const label = prompt(t('ptb_edit_prompt', date), (lane && lane.label) || '');
      if (label === null) return;
      await laneChange(s => {
        const l = s.lanes.find(x => x.date === date);
        if (!l) return;
        if (label.trim()) l.label = label.trim(); else delete l.label;
      });
      return;
    }
    const del = e.target.closest('[data-ptb-del-lane]');
    if (del) {
      const date = del.dataset.ptbDelLane;
      const n = Object.values(PT_DL.cards || {}).filter(d => d === date).length;
      if (!confirm(t('ptb_del_confirm', date, n))) return;
      await laneChange(s => {
        s.lanes = s.lanes.filter(l => l.date !== date);
        Object.keys(s.cards).forEach(k => { if (s.cards[k] === date) delete s.cards[k]; });
      });
      return;
    }
    const sub = e.target.closest('[data-ptb-sub]');
    if (sub) { ptgSubFold(sub.dataset.ptbSub); draw(); ptbSyncOthers(ctx.kind); return; }
    const card = e.target.closest('[data-ptb-card]');
    if (card) openDetail(card.dataset.ptbCard);
  });
  on(box, 'keydown', e => {
    if (e.target.closest && e.target.closest('a.lb, [data-ptb-sub]')) return;
    const card = e.target.closest && e.target.closest('[data-ptb-card]');
    if (card && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); openDetail(card.dataset.ptbCard); }
  });

  // Drag and drop between columns.
  // dragKey holds the keys being dragged: one card, or every card of a blocker group.
  let dragKey = null;
  const clearOver = except => box.querySelectorAll('.ptb-lane-body.over').forEach(el => { if (el !== except) el.classList.remove('over'); });
  const dragEl = e => e.target.closest && (e.target.closest('[data-ptb-card][draggable="true"]') || e.target.closest('[data-ptb-group]'));
  on(box, 'dragstart', e => {
    const el = dragEl(e);
    if (!el) return;
    // A group carries every member in its column, the filtered-out ones included.
    dragKey = el.dataset.ptbGroup
      ? ptgGroupMembers(el.dataset.ptbGkey, el.dataset.ptbGlane).map(r => r.key)
      : [el.dataset.ptbCard];
    if (!dragKey.length && el.dataset.ptbGroup) dragKey = el.dataset.ptbGroup.split(',');
    e.dataTransfer.effectAllowed = 'move';
    try { e.dataTransfer.setData('text/plain', dragKey.join(',')); } catch (err) { /* old browsers */ }
    el.classList.add('dragging');
  });
  on(box, 'dragend', e => {
    const el = dragEl(e);
    if (el) el.classList.remove('dragging');
    clearOver(null);
    dragKey = null;
  });
  on(box, 'dragover', e => {
    const drop = e.target.closest && e.target.closest('[data-ptb-lane]');
    if (!drop || !dragKey) return;
    e.preventDefault();
    e.dataTransfer.dropEffect = 'move';
    const body = drop.querySelector('[data-ptb-drop]');
    clearOver(body);
    body.classList.add('over');
  });
  on(box, 'dragleave', e => {
    const drop = e.target.closest && e.target.closest('[data-ptb-lane]');
    if (drop && !drop.contains(e.relatedTarget)) drop.querySelector('[data-ptb-drop]').classList.remove('over');
  });
  on(box, 'drop', e => {
    const drop = e.target.closest && e.target.closest('[data-ptb-lane]');
    if (!drop) return;
    e.preventDefault();
    clearOver(null);
    const keys = dragKey || (e.dataTransfer.getData('text/plain') || '').split(',').filter(Boolean);
    dragKey = null;
    if (keys.length) moveCards(keys, drop.dataset.ptbLane);
  });

  // The detail dialog lives on <body>, so no column's scroll box can clip it.
  let riskChanged = false;
  function openDetail(key) {
    const r = ptgRows().find(x => x.key === key);
    if (!r) return;
    closeDetail();
    const modal = document.createElement('div');
    modal.className = 'ptb-modal';
    modal.innerHTML = `<div class="ptb-dialog" role="dialog" aria-modal="true">${ptgDetailHtml(r)}</div>`;
    document.body.appendChild(modal);
    const rerender = () => {
      ptgUse(ctx);
      const fresh = ptgRows().find(x => x.key === key) || r;
      modal.querySelector('.ptb-dialog').innerHTML = ptgDetailHtml(fresh);
      draw();   // a new note changes what a risk card shows
    };
    on(modal, 'click', async ev => {
      if (ev.target === modal || ev.target.closest('[data-ptb-close]')) { closeDetail(); return; }
      const riskBtn = ev.target.closest('[data-ptb-risk]') || ev.target.closest('[data-ptb-risk-save]');
      if (riskBtn) {
        // The toggle flips the mark (taking whatever tag is typed along with it);
        // "save tag" always leaves the ticket marked, with the tag as typed.
        const isSave = riskBtn.matches('[data-ptb-risk-save]');
        const on = isSave ? true : !bugIsRisk(key);
        const label = (modal.querySelector('[data-ptb-risk-label]').value || '').trim();
        const st = modal.querySelector('[data-ptb-risk-state]');
        riskBtn.disabled = true;
        st.textContent = t('ptb_saving');
        const ok = await commitBugRisk(key, on, label);
        riskBtn.disabled = false;
        if (!ok) { st.textContent = ''; return; }
        riskChanged = true;
        rerender();
        drawSelects();   // a new tag joins the Risk filter
        const st2 = modal.querySelector('[data-ptb-risk-state]');
        if (st2) st2.textContent = t('ptb_saved');
        rerenderRiskLists();
        return;
      }
      // The dashboard thread: same file and calls as the Bug list's 💬.
      const post = ev.target.closest('[data-bug-cmt-post]');
      if (post) {
        const cbox = post.closest('.cmt-box');
        const input = cbox.querySelector('textarea');
        const text = (input.value || '').trim();
        if (!text) return;
        const who = traceUserName(false) || t('notes_meta_unknown');
        const comment = { id: bugCommentId(), text, by: who, at: new Date().toISOString() };
        post.disabled = true;
        const ok = await commitBugComments(map => { map[key] = (map[key] || []).concat([comment]); },
                                           cbox.querySelector('.cmt-status'));
        post.disabled = false;
        if (ok) rerender();
        return;
      }
      const delc = ev.target.closest('[data-bug-cmt-del]');
      if (delc) {
        const id = delc.dataset.bugCmtDel;
        if (!confirm(t('bug_comment_delete_confirm'))) return;
        delc.disabled = true;
        const ok = await commitBugComments(map => {
          const left = (map[key] || []).filter(c => c.id !== id);
          if (left.length) map[key] = left; else delete map[key];
        }, delc.closest('.cmt-box').querySelector('.cmt-status'));
        if (ok) rerender(); else delc.disabled = false;
      }
    });
    // Moving from inside the dialog — the way to do it without a mouse to drag with.
    on(modal, 'change', async ev => {
      const sel = ev.target.closest('[data-ptb-move]');
      if (!sel) return;
      const st = modal.querySelector('[data-ptb-state]');
      st.textContent = t('ptb_saving');
      const ok = await moveCard(key, sel.value);
      st.textContent = ok ? t('ptb_saved') : '';
      if (!ok) sel.value = ptgLaneOf(key);
    });
    on(modal, 'keydown', ev => {
      if (ev.key === 'Enter' && ev.target.matches('[data-ptb-risk-label]')) {
        ev.preventDefault();
        modal.querySelector('[data-ptb-risk-save]').click();
      }
    });
    modal._esc = ev => { if (ev.key === 'Escape') closeDetail(); };
    document.addEventListener('keydown', modal._esc);
  }
  function closeDetail() {
    document.querySelectorAll('.ptb-modal').forEach(m => {
      if (m._esc) document.removeEventListener('keydown', m._esc);
      m.remove();
    });
    // The lists further down the Pretest tab show the badge too (the other tabs were
    // redrawn when the mark was saved).
    if (riskChanged) { riskChanged = false; renderPretestPanel(); }
  }

  redrawAll();
  // Pick up board changes and dashboard notes saved since this page was built.
  ptDlRefresh().then(changed => { if (changed) Object.values(PTB_REDRAW).forEach(f => f()); });
  refreshBugComments();
}

// --- Pretest open bugs, week by week -------------------------------------------------
// One row per ISO week (Monday start, Taipei dates). Three numbers per week:
//   opened — tickets in today's Pretest list whose Jira created date falls in the week;
//   open   — open at the end of the week: the backfill's next-Monday figure, else the
//            last daily snapshot up to next Monday's, else (this week) the live count;
//   closed — net: open at the start + opened − open at the end. A reopen cancels a close,
//            so a week can be negative. It is never measured directly; Jira's export
//            only says where a ticket is now.
function ptDayIso(d) { return d.toISOString().slice(0, 10); }
function ptAddDays(iso, n) {
  const d = new Date(iso + 'T00:00:00Z');
  d.setUTCDate(d.getUTCDate() + n);
  return ptDayIso(d);
}
function ptMondayOf(iso) { return ptDayIso(fcWeekStart(new Date(iso + 'T00:00:00Z'))); }

// The week-end bar is stacked by how stuck each open ticket was at that moment, so forty
// open bugs can be read as "thirty of them not moving" instead of just "forty". Red is
// work that is sitting still, yellow is work in somebody's hands; every other open status
// (Need info, Ready for review) is grey rather than folded into red, because calling it
// blocked would overstate it. "Ready for integration" joined yellow on 2026-11-13, when it
// also stopped counting as done in build_data.py: the fix is written but not yet in a build
// anyone can test, so it is work in hand rather than work finished.
// The status names live here and only here — update_history.py
// records raw Jira statuses precisely so a status nobody has bucketed yet lands in grey
// instead of disappearing.
const PT_TREND_RED = ['blocked', 'to do', 'reopen'];
const PT_TREND_YELLOW = ['in progress', 'ready for integration'];
const PT_TREND_SEGS = [['red', 'var(--critical)'], ['yellow', 'var(--warning)'], ['other', 'var(--muted)']];

function ptTrendBucket(status) {
  const s = String(status || '').trim().toLowerCase();
  if (PT_TREND_RED.includes(s)) return 'red';
  if (PT_TREND_YELLOW.includes(s)) return 'yellow';
  return 'other';
}
// A split whose parts do not add up to the figure the line is drawn from would make the
// bar lie about its own height, so whatever is left over goes to grey rather than being
// quietly dropped.
function ptTrendBalance(split, total) {
  if (!split) return null;
  const out = { red: split.red || 0, yellow: split.yellow || 0, other: split.other || 0 };
  if (total != null) out.other += total - (out.red + out.yellow + out.other);
  return out.other < 0 ? null : out;
}
function ptTrendSplitOfStatuses(byStatus, total) {
  if (!byStatus) return null;
  const out = { red: 0, yellow: 0, other: 0 };
  Object.keys(byStatus).forEach(st => { out[ptTrendBucket(st)] += byStatus[st] || 0; });
  return ptTrendBalance(out, total);
}

function ptTrendRows() {
  const bugs = ptAllBugs();
  const newBy = {};
  bugs.forEach(b => {
    const tk = ptTicket(b.key);
    // Jira writes the timestamp in Taipei time (+0800), so its first ten characters are
    // already the local calendar day.
    const c = tk && tk.created ? String(tk.created).slice(0, 10) : '';
    if (!/^\d{4}-\d{2}-\d{2}$/.test(c)) return;
    const wk = ptMondayOf(c);
    newBy[wk] = (newBy[wk] || 0) + 1;
  });
  const back = (PT_BACKFILL && PT_BACKFILL.open_at) || {};
  const snaps = Object.keys(HISTORY)
    .filter(d => HISTORY[d] && HISTORY[d].pretest && HISTORY[d].pretest.all).sort();
  const thisWeek = ptMondayOf(ptDayIso(new Date(Date.now() + 8 * 3600000)));
  const firstNew = Object.keys(newBy).sort()[0];
  const first = [firstNew, ...Object.keys(back), ...snaps.map(ptMondayOf)].filter(Boolean).sort()[0];
  if (!first) return [];
  const openNow = bugs.filter(b => b.known && !b.done);
  const liveOpen = openNow.length;
  const liveSplit = () => {
    const out = { red: 0, yellow: 0, other: 0 };
    openNow.forEach(b => { out[ptTrendBucket(b.status)] += 1; });
    return out;
  };
  const backSplit = (PT_BACKFILL && PT_BACKFILL.open_by_bucket) || {};

  const endOf = wk => {
    if (wk === thisWeek) return { v: liveOpen, src: 'live', split: liveSplit() };
    const next = ptAddDays(wk, 7);
    if (back[next] != null) {
      return { v: back[next], src: 'backfill', split: ptTrendBalance(backSplit[next], back[next]) };
    }
    // The latest snapshot dated inside the week (Mon-Sun). Next Monday's is NOT used:
    // the workflow re-runs on every dispatch and overwrites the day's entry, so by
    // Monday afternoon it already holds Monday's closes — counting it as "end of last
    // week" moved those into the previous week and left the new week's bars at zero.
    const inWeek = snaps.filter(d => d >= wk && d < next);
    if (inWeek.length) {
      const pt = HISTORY[inWeek[inWeek.length - 1]].pretest.all;
      return { v: pt.open, src: 'snapshot', split: ptTrendSplitOfStatuses(pt.open_by_status, pt.open) };
    }
    return null;
  };

  const rows = [];
  let prev = back[first] != null ? { v: back[first] } : (first === firstNew ? { v: 0 } : null);
  for (let wk = first; wk <= thisWeek; wk = ptAddDays(wk, 7)) {
    const end = endOf(wk);
    const opened = newBy[wk] || 0;
    const start = prev ? prev.v : null;
    rows.push({
      iso: wk, sunday: ptAddDays(wk, 6), wk: fcWeekMeta(new Date(wk + 'T00:00:00Z')),
      start, opened, open: end ? end.v : null, src: end ? end.src : null,
      split: end ? end.split : null,
      closed: start != null && end ? start + opened - end.v : null,
      partial: wk === thisWeek,
    });
    prev = end;
  }
  return rows;
}

function ptTrendSrc(src) {
  return src ? t('pt_trend_src_' + src) : '—';
}
function ptMd(iso) { return +iso.slice(5, 7) + '/' + +iso.slice(8, 10); }

function ptTrendTip(e, r) {
  const tip = fcTipEl();
  const line = (label, val, sw) =>
    `<div class="r"><span>${sw ? `<i class="fc-sw" style="background:${sw}"></i>` : ''}${esc(label)}</span><b>${val}</b></div>`;
  tip.innerHTML =
    `<h4>${esc(r.wk.tag)} <span style="color:var(--muted);font-weight:400">${ptMd(r.iso)}–${ptMd(r.sunday)}` +
    `${r.src ? ' · ' + esc(ptTrendSrc(r.src)) : ''}</span></h4>` +
    (r.start != null ? line(t('pt_trend_tip_start'), r.start) : '') +
    line(t('pt_trend_opened'), '+' + r.opened, 'var(--flow-arr)') +
    (r.closed == null ? ''
      : r.closed < 0 ? line(t('pt_trend_tip_reopened'), '+' + (-r.closed), 'var(--flow-clo)')
      : line(t('pt_trend_closed'), '−' + r.closed, 'var(--flow-clo)')) +
    `<div class="r" style="margin-top:4px;border-top:1px solid var(--grid);padding-top:4px">` +
    `<span>${esc(r.partial ? t('pt_trend_tip_now') : t('pt_trend_open'))}</span><b>${r.open == null ? '—' : r.open}</b></div>` +
    // The stack, indented under the total it adds up to. Grey is listed only when it has
    // something in it, which is three weeks out of sixteen.
    (r.split
      ? line(t('pt_trend_seg_red'), r.split.red, 'var(--critical)') +
        line(t('pt_trend_seg_yellow'), r.split.yellow, 'var(--warning)') +
        (r.split.other ? line(t('pt_trend_seg_other'), r.split.other, 'var(--muted)') : '')
      : '');
  tip.style.opacity = 1;
  const b = tip.getBoundingClientRect();
  tip.style.left = Math.min(window.innerWidth - b.width - 10, e.clientX + 14) + 'px';
  tip.style.top = Math.max(8, e.clientY - b.height - 10) + 'px';
}

function renderPtTrend() {
  const host = document.getElementById('ptTrend');
  if (!host) return;
  const rows = ptTrendRows();
  if (!rows.length) { host.innerHTML = `<p class="empty-state">${esc(t('pt_trend_empty'))}</p>`; return; }

  // Opened, net closed and open are all counts of bugs, so they share one axis.
  const PAD = { t: 24, r: 30, b: 46, l: 36 };
  // Three bars per week: opened, net closed, and the week-end stack.
  const BAR = 12, IN = 2, GAP = 16, SEG_GAP = 2, COL = BAR * 3 + IN * 2 + GAP;
  const W = PAD.l + PAD.r + rows.length * COL, H = 300, plotH = H - PAD.t - PAD.b;
  const vals = rows.flatMap(r => [r.opened, r.closed, r.open]).filter(v => v != null);
  const hi = Math.max(10, ...vals), lo = Math.min(0, ...vals);
  const step = hi > 40 ? 10 : 5;
  const top = Math.ceil(hi / step) * step;
  // Room under zero only when a week actually went negative, and only as much as it needs.
  const bot = lo < 0 ? Math.min(lo, -2) * 1.4 : 0;
  const y = v => PAD.t + (top - v) / (top - bot) * plotH;
  const colX = i => PAD.l + i * COL + GAP / 2;
  const barX = (i, k) => colX(i) + k * (BAR + IN);
  const mid = i => colX(i) + (BAR * 3 + IN * 2) / 2;
  // The open figure belongs to the third bar, so its line, dots and labels sit over that
  // bar rather than over the middle of the group.
  const openMid = i => barX(i, 2) + BAR / 2;

  let g = '';
  for (let v = 0; v <= top; v += step) {
    g += `<line x1="${PAD.l}" x2="${W - PAD.r}" y1="${y(v)}" y2="${y(v)}" stroke="var(--grid)" stroke-width="1"/>` +
         `<text x="${PAD.l - 7}" y="${y(v) + 4}" text-anchor="end" fill="var(--muted)" font-size="11">${v}</text>`;
  }
  g += `<line x1="${PAD.l}" x2="${W - PAD.r}" y1="${y(0)}" y2="${y(0)}" stroke="var(--text-secondary)" stroke-width="1" opacity=".5"/>`;

  const bar = (x, v, col, faded) => {
    if (!v) return '';
    const y1 = y(Math.max(v, 0)), y2 = y(Math.min(v, 0));
    return `<rect x="${x}" y="${y1}" width="${BAR}" height="${Math.max(1, y2 - y1)}" rx="2.5" fill="${col}"${faded ? ' opacity=".45"' : ''}/>`;
  };
  // Segments are parted by a 2px gap in the card colour so two fills never read as one
  // block, and no segment is thinner than a hairline: one stuck ticket in a tall week
  // still has to be visible. A week with no breakdown gets a single grey bar instead of
  // an invented split.
  const stack = (x, r, faded) => {
    if (!r.open) return '';
    const segs = (r.split ? PT_TREND_SEGS.map(([k, col]) => [r.split[k] || 0, col])
                          : [[r.open, 'var(--muted)']]).filter(seg => seg[0] > 0);
    let acc = 0, out = '';
    segs.forEach(([v, col], k) => {
      const top = y(acc + v), base = y(acc);
      acc += v;
      const h = Math.max(1.5, base - top - (k ? SEG_GAP : 0));
      out += `<rect x="${x}" y="${top}" width="${BAR}" height="${h}" rx="2" fill="${col}"` +
             `${faded ? ' opacity=".45"' : ''}/>`;
    });
    return out;
  };

  rows.forEach((r, i) => {
    g += bar(barX(i, 0), r.opened, 'var(--flow-arr)', r.partial) +
         bar(barX(i, 1), r.closed, 'var(--flow-clo)', r.partial) +
         stack(barX(i, 2), r, r.partial);
    g += `<text x="${mid(i)}" y="${H - PAD.b + 15}" text-anchor="middle" font-size="10"` +
         ` fill="${r.partial ? 'var(--text-secondary)' : 'var(--muted)'}"${r.partial ? ' font-weight="600"' : ''}>${esc(r.wk.short)}</text>`;
    if (i === 0 || r.wk.month !== rows[i - 1].wk.month) {
      g += `<text x="${mid(i)}" y="${H - PAD.b + 30}" text-anchor="middle" font-size="10" font-weight="600"` +
           ` fill="var(--text-secondary)">${r.wk.my}-${String(r.wk.month).padStart(2, '0')}</text>`;
    }
    if (r.partial) {
      g += `<text x="${mid(i)}" y="${PAD.t - 10}" text-anchor="middle" font-size="9" fill="var(--text-secondary)">${esc(t('pt_trend_inprogress'))}</text>`;
    }
  });

  // The open line rides the top of the stack whose height it traces. Nothing in this
  // layer is painted in the card colour: no casing under the line, and the dots are rings
  // rather than discs. That pair is what used to rub out the top of the bar underneath,
  // and the segment sitting there can be a single ticket — four pixels — so a solid 6px
  // dot would swallow it whole. Hollow, you read the marker and the segment through it.
  // The casing was there in case the line crossed a bar, which needs a week whose
  // "opened" count beats its own open figure — it has not happened yet, and if it ever
  // does the line simply runs over a solid fill, which is still legible.
  const runs = [[]];
  rows.forEach((r, i) => {
    if (r.open == null) { if (runs[runs.length - 1].length) runs.push([]); return; }
    runs[runs.length - 1].push([openMid(i), y(r.open)]);
  });
  runs.filter(run => run.length > 1).forEach(run => {
    g += `<polyline points="${run.map(pt => pt.join(',')).join(' ')}" fill="none"` +
         ` stroke="var(--text-primary)" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>`;
  });
  rows.forEach((r, i) => {
    if (r.open == null) return;
    g += `<circle cx="${openMid(i)}" cy="${y(r.open)}" r="3.5" fill="none"` +
         ` stroke="var(--text-primary)" stroke-width="1.5"${r.partial ? ' opacity=".45"' : ''}/>`;
  });
  // Direct labels on two weeks only: the peak and where it stands now.
  const withOpen = rows.map((r, i) => ({ r, i })).filter(o => o.r.open != null);
  const last = withOpen[withOpen.length - 1];
  const peak = withOpen.reduce((a, b) => (b.r.open > a.r.open ? b : a), withOpen[0]);
  [peak, last].filter((o, k, arr) => o && arr.indexOf(o) === k).forEach(o => {
    g += `<text x="${openMid(o.i)}" y="${y(o.r.open) - 9}" text-anchor="middle" font-size="11" font-weight="600"` +
         ` fill="var(--text-primary)" paint-order="stroke" stroke="var(--surface-1)" stroke-width="3">${o.r.open}</text>`;
  });
  rows.forEach((r, i) => {
    g += `<rect class="pt-trend-hit" data-i="${i}" x="${colX(i) - GAP / 2}" y="${PAD.t}" width="${COL}" height="${plotH}" fill="transparent"/>`;
  });

  const sw = col => `<i class="fc-sw" style="background:${col}"></i>`;
  const lineSw = `<svg width="22" height="10" style="overflow:visible"><line x1="0" y1="5" x2="22" y2="5" stroke="var(--text-primary)" stroke-width="2"/>` +
                 `<circle cx="11" cy="5" r="3.5" fill="var(--surface-1)" stroke="var(--text-primary)" stroke-width="1.5"/></svg>`;
  const backDays = Object.keys((PT_BACKFILL && PT_BACKFILL.open_at) || {}).sort();
  const note = backDays.length
    ? ' ' + t('pt_trend_backfill_note', PT_BACKFILL.computed_at || '', ptAddDays(backDays[backDays.length - 1], -1))
    : '';

  host.innerHTML = `
    <div class="fc-legend">
      <span>${sw('var(--flow-arr)')}${esc(t('pt_trend_opened'))}</span>
      <span>${sw('var(--flow-clo)')}${esc(t('pt_trend_closed'))}</span>
      <span>${lineSw}${esc(t('pt_trend_open'))}</span>
      <span>${sw('var(--critical)')}${esc(t('pt_trend_seg_red'))}</span>
      <span>${sw('var(--warning)')}${esc(t('pt_trend_seg_yellow'))}</span>
      <span>${sw('var(--muted)')}${esc(t('pt_trend_seg_other'))}</span>
    </div>
    <div class="fc-chart-host">
      <svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(t('pt_trend_heading'))}">${g}</svg>
    </div>
    <p class="caption" style="margin:10px 0 0">${esc(t('pt_trend_caption') + ' ' + t('pt_trend_split_note') + note)}</p>
    <details>
      <summary>${esc(t('pt_trend_table'))}</summary>
      <div class="table-wrap"><table>
        <thead><tr>
          <th>${esc(t('pt_trend_th_week'))}</th><th>${esc(t('pt_trend_th_range'))}</th>
          <th class="num">${esc(t('pt_trend_tip_start'))}</th><th class="num">${esc(t('pt_trend_opened'))}</th>
          <th class="num">${esc(t('pt_trend_closed'))}</th><th class="num">${esc(t('pt_trend_open'))}</th>
          <th class="num">${esc(t('pt_trend_th_split'))}</th><th>${esc(t('pt_trend_th_src'))}</th>
        </tr></thead>
        <tbody>${rows.slice().reverse().map(r => `<tr>
          <td>${esc(r.wk.tag)}</td><td>${ptMd(r.iso)}–${ptMd(r.sunday)}</td>
          <td class="num">${r.start == null ? '—' : r.start}</td><td class="num">+${r.opened}</td>
          <td class="num">${r.closed == null ? '—' : (r.closed < 0 ? esc(t('pt_trend_tip_reopened')) + ' +' + (-r.closed) : '−' + r.closed)}</td>
          <td class="num">${r.open == null ? '—' : r.open}</td>
          <td class="num">${r.split ? `${r.split.red} / ${r.split.yellow} / ${r.split.other}` : '—'}</td>
          <td>${esc(ptTrendSrc(r.src))}</td>
        </tr>`).join('')}</tbody>
      </table></div>
    </details>`;

  host.querySelectorAll('.pt-trend-hit').forEach(el => {
    el.addEventListener('mousemove', e => ptTrendTip(e, rows[+el.dataset.i]));
    el.addEventListener('mouseleave', fcHideTip);
  });
  // Newest weeks matter most: when the chart is wider than the card, start scrolled right.
  // The tab is usually hidden when this runs, and a hidden box has no width to scroll,
  // so wait until it is first on screen.
  const sc = host.querySelector('.fc-chart-host');
  const toEnd = () => { sc.scrollLeft = sc.scrollWidth; };
  if (sc.clientWidth) toEnd();
  else if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => {
      if (es.some(en => en.isIntersecting)) { toEnd(); io.disconnect(); }
    });
    io.observe(sc);
  }
}

// --- Uploading a new Facets / PCTS result workbook from the page -------------------
// Same token-and-commit route the notes use. The browser reads the workbook first with
// the rules build_pretest.py applies (result sheet, header row in the first 12 rows,
// result spelling), shows what it read next to what the page shows now, and only on
// confirm commits it under the standard file name and dispatches the refresh workflow,
// which re-runs build_pretest.py. Checking first matters: a wrong file would otherwise
// only show up minutes later as an empty or broken Pretest tab. The xlsx is unzipped
// with the browser's own DecompressionStream, so the page still loads nothing external.
// The file names must keep matching PLATFORMS[*].globs in build_pretest.py.
const PT_UP_SPECS = {
  CP: { name: 'CarPlay', label: 'CarPlay Facets', file: n => `NR1L_CarPlay Facets Test Case-Round${n}.xlsx`,
        sheets: ['Test Result-EN', 'Test Result'], idCol: 'ID', looks: /facets/i, notLooks: /android|pcts/i },
  AA: { name: 'Android Auto', label: 'Android Auto PCTS', file: n => `NR1L_Android Auto PCTS Test Case-Round${n}.xlsx`,
        sheets: ['Test Result-EN', 'Test Result'], idCol: 'Case ID', looks: /pcts/i, notLooks: /carplay|facets/i },
};
const PT_UP_MAX_BYTES = 25 * 1024 * 1024;
const PT_UP_RESULTS = {
  pass: 'Pass', fail: 'Fail', block: 'Block', blocked: 'Block',
  not_executed: 'Not executed', 'not executed': 'Not executed', 'not start': 'Not executed',
  not_applicable: 'N/A', 'not applicable': 'N/A', 'n/a': 'N/A', na: 'N/A',
};

function ptUpCell(v) { return v == null ? '' : String(v).replace(/\s+/g, ' ').trim(); }
function ptUpNormResult(v) {
  const s = ptUpCell(v).toLowerCase();
  if (!s) return '';
  const base = s.replace(/\s*[(（].*$/, '').trim();
  return PT_UP_RESULTS[base] || PT_UP_RESULTS[s] || 'Other';
}

// Minimal zip reader: central directory -> entries; stored or deflated members only,
// which is all Excel writes.
function ptUpUnzip(buf) {
  const dv = new DataView(buf);
  const dec = new TextDecoder();
  let eocd = -1;
  for (let i = buf.byteLength - 22; i >= Math.max(0, buf.byteLength - 65557); i--) {
    if (dv.getUint32(i, true) === 0x06054b50) { eocd = i; break; }
  }
  if (eocd < 0) throw new Error(t('pt_up_err_notxlsx'));
  const count = dv.getUint16(eocd + 10, true);
  let p = dv.getUint32(eocd + 16, true);
  const entries = {};
  for (let i = 0; i < count; i++) {
    if (dv.getUint32(p, true) !== 0x02014b50) throw new Error(t('pt_up_err_notxlsx'));
    const nlen = dv.getUint16(p + 28, true), xlen = dv.getUint16(p + 30, true), clen = dv.getUint16(p + 32, true);
    entries[dec.decode(new Uint8Array(buf, p + 46, nlen))] = {
      method: dv.getUint16(p + 10, true), csize: dv.getUint32(p + 20, true), off: dv.getUint32(p + 42, true),
    };
    p += 46 + nlen + xlen + clen;
  }
  return async name => {
    const e = entries[name];
    if (!e) return null;
    const start = e.off + 30 + dv.getUint16(e.off + 26, true) + dv.getUint16(e.off + 28, true);
    const data = new Uint8Array(buf, start, e.csize);
    if (e.method === 0) return dec.decode(data);
    if (e.method !== 8) throw new Error(t('pt_up_err_notxlsx'));
    return new Response(new Blob([data]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).text();
  };
}

async function ptUpReadWorkbook(file) {
  const read = ptUpUnzip(await file.arrayBuffer());
  const xml = str => new DOMParser().parseFromString(str, 'application/xml');
  const wbStr = await read('xl/workbook.xml');
  if (!wbStr) throw new Error(t('pt_up_err_notxlsx'));
  const target = {};
  const relStr = await read('xl/_rels/workbook.xml.rels');
  if (relStr) [...xml(relStr).getElementsByTagName('Relationship')].forEach(r => { target[r.getAttribute('Id')] = r.getAttribute('Target') || ''; });
  const sheets = [...xml(wbStr).getElementsByTagName('sheet')].map(el => {
    const tg = target[el.getAttribute('r:id')] || '';
    return { name: el.getAttribute('name'), path: tg.startsWith('/') ? tg.slice(1) : 'xl/' + tg.replace(/^\.\//, '') };
  });
  const ssStr = await read('xl/sharedStrings.xml');
  // Only <t> directly under <si> or a rich-text run <r>; phonetic guides (<rPh>) are not text.
  const shared = ssStr ? [...xml(ssStr).getElementsByTagName('si')].map(si =>
    [...si.getElementsByTagName('t')].filter(x => x.parentNode === si || x.parentNode.localName === 'r')
      .map(x => x.textContent).join('')) : [];
  const colIdx = ref => { let n = 0; for (const ch of ref) { const c = ch.charCodeAt(0); if (c < 65 || c > 90) break; n = n * 26 + (c - 64); } return n - 1; };
  const readSheet = async name => {
    const sh = sheets.find(x => x.name === name);
    const str = sh && await read(sh.path);
    if (!str) return [];
    return [...xml(str).getElementsByTagName('row')].map((rw, ri) => {
      const cells = [];
      [...rw.getElementsByTagName('c')].forEach((c, i) => {
        const ref = c.getAttribute('r');
        const tp = c.getAttribute('t');
        const v = c.getElementsByTagName('v')[0];
        let val;
        if (tp === 's') val = v ? (shared[+v.textContent] || '') : '';
        else if (tp === 'inlineStr') val = [...c.getElementsByTagName('t')].map(x => x.textContent).join('');
        else val = v ? v.textContent : '';
        cells[ref ? colIdx(ref) : i] = val;
      });
      return { r: +rw.getAttribute('r') || ri + 1, cells };
    });
  };
  return { sheetNames: sheets.map(x => x.name), readSheet };
}

// build_pretest.py's find_header + read_cases + read_suite, reduced to the counts.
function ptUpParse(rows, spec) {
  const want = [spec.idCol, 'Test Result', 'Test Section'].map(w => w.toLowerCase());
  let hdr = null;
  for (const row of rows) {
    if (row.r > 12) break;
    const labels = {};
    row.cells.forEach((v, j) => {
      const s = ptUpCell(v).toLowerCase().replace(/,+$/, '').replace(/:+$/, '');
      if (s) labels[s] = j;
    });
    if (want.every(w => w in labels)) { hdr = { row, labels }; break; }
  }
  if (!hdr) return null;
  const cId = hdr.labels[want[0]], cRes = hdr.labels['test result'];
  const sig = ptUpCell(hdr.row.cells[cId]).toLowerCase();
  const counts = { Pass: 0, Fail: 0, Block: 0, 'Not executed': 0, 'N/A': 0, Other: 0 };
  let total = 0;
  rows.forEach(row => {
    if (row.r <= hdr.row.r) return;
    const id = ptUpCell(row.cells[cId]);
    if (!id || id.toLowerCase() === sig) return;
    counts[ptUpNormResult(row.cells[cRes]) || 'Other']++;
    total++;
  });
  let suite = '';
  rows.some(row => row.r < hdr.row.r && row.cells.some(v => {
    const m = ptUpCell(v).match(/((?:PCTS|Facets)[\s\-]*\d+(?:\.\d+)*)/i);
    if (m) suite = m[1].replace(/\s+/g, ' ').replace(/-/g, ' ').trim();
    return !!m;
  }));
  return { counts, total, executed: counts.Pass + counts.Fail + counts.Block, suite };
}

function ptUploadWire() {
  const input = document.getElementById('ptUpFile');
  if (!input) return;
  const tokBtn = document.getElementById('ptUpTokenBtn');
  if (tokBtn) tokBtn.addEventListener('click', () => getGithubToken(true));
  document.querySelectorAll('[data-pt-up]').forEach(b => b.addEventListener('click', () => {
    input.dataset.pid = b.dataset.ptUp;
    input.value = '';
    input.click();
  }));
  input.addEventListener('change', () => { if (input.files[0]) ptUpCheck(input.dataset.pid, input.files[0]); });
}

function ptUpBoxClose() {
  const box = document.getElementById('ptUpBox');
  if (box) { box.hidden = true; box.innerHTML = ''; }
}

async function ptUpCheck(pid, file) {
  const box = document.getElementById('ptUpBox');
  const spec = PT_UP_SPECS[pid];
  box.hidden = false;
  box.innerHTML = `<p class="pt-up-note">${esc(t('pt_up_reading', file.name))}</p>`;
  try {
    if (!/\.xlsx$/i.test(file.name)) throw new Error(t('pt_up_err_ext'));
    if (file.size > PT_UP_MAX_BYTES) throw new Error(t('pt_up_err_size', (file.size / 1048576).toFixed(1)));
    if (typeof DecompressionStream === 'undefined') throw new Error(t('pt_up_err_browser'));
    const wb = await ptUpReadWorkbook(file);
    const tryParse = async sp => {
      const sheet = sp.sheets.find(x => wb.sheetNames.includes(x));
      if (!sheet) return { err: 'sheet' };
      const parsed = ptUpParse(await wb.readSheet(sheet), sp);
      return parsed ? { sheet, parsed } : { err: 'header', sheet };
    };
    const res = await tryParse(spec);
    if (res.err) {
      const otherId = pid === 'CP' ? 'AA' : 'CP';
      const alt = await tryParse(PT_UP_SPECS[otherId]);
      if (!alt.err) throw new Error(t('pt_up_err_other', spec.label, PT_UP_SPECS[otherId].label));
      if (res.err === 'sheet') throw new Error(t('pt_up_err_sheet', spec.sheets.join(' / '), wb.sheetNames.join(', ')));
      throw new Error(t('pt_up_err_header', res.sheet, [spec.idCol, 'Test Result', 'Test Section'].join(', ')));
    }
    if (!res.parsed.total) throw new Error(t('pt_up_err_empty', res.sheet));
    ptUpPreview(pid, file, res);
  } catch (err) {
    box.innerHTML = `<h4>${esc(t('pt_up_err_title'))}</h4>
      <p class="pt-up-err">${esc(String((err && err.message) || err))}</p>
      <div class="pt-up-actions"><button type="button" class="btn small" id="ptUpClose">${esc(t('pt_up_close'))}</button></div>`;
    document.getElementById('ptUpClose').addEventListener('click', ptUpBoxClose);
  }
}

function ptUpPreview(pid, file, res) {
  const box = document.getElementById('ptUpBox');
  const spec = PT_UP_SPECS[pid];
  const cur = ((PRETEST_CASES && PRETEST_CASES.platforms) || {})[pid] || null;
  const m = file.name.match(/round\s*[-_ ]?(\d+)/i);
  const startRound = m ? +m[1] : ((cur && cur.round) || 1);
  const line = (c, ex, total) => `${total} ${t('pt_up_cases')} · Pass ${c.Pass || 0} · Fail ${c.Fail || 0} · Block ${c.Block || 0}` +
    ` · N/A ${c['N/A'] || 0} · ${t('pt_up_ne_short')} ${c['Not executed'] || 0}` +
    ` — ${t('pt_up_rate')} ${ex ? ((c.Pass || 0) / ex * 100).toFixed(1) + '%' : '—'}`;
  const p = res.parsed;
  const suspect = (p.suite && !spec.looks.test(p.suite)) || spec.notLooks.test(file.name);
  box.innerHTML = `
    <h4>${esc(t('pt_up_check_title', spec.label))}</h4>
    <table>
      <tr><td>${esc(t('pt_up_file'))}</td><td>${esc(file.name)} · ${esc(res.sheet)}${p.suite ? ' · ' + esc(p.suite) : ''}</td></tr>
      <tr><td>${esc(t('pt_up_new'))}</td><td><b>${esc(line(p.counts, p.executed, p.total))}</b></td></tr>
      ${cur ? `<tr><td>${esc(t('pt_up_now'))}</td><td>${esc(line(cur.counts, cur.executed, cur.total))}${cur.round ? ' · Round ' + cur.round : ''}</td></tr>` : ''}
    </table>
    ${suspect ? `<p class="pt-up-warn">${esc(t('pt_up_suspect', spec.label))}</p>` : ''}
    <div class="pt-up-row">
      <span>${esc(t('pt_up_save_as'))}</span>
      <label>Round <input type="number" min="1" max="99" step="1" id="ptUpRound" value="${startRound}"></label>
      <code id="ptUpPath"></code>
    </div>
    <p class="pt-up-note" id="ptUpRoundNote"></p>
    <p class="pt-up-note">${esc(t('pt_up_other_note', PT_UP_SPECS[pid === 'CP' ? 'AA' : 'CP'].label))}</p>
    <div class="pt-up-actions">
      <button type="button" class="btn primary" id="ptUpGo">${esc(t('pt_up_confirm'))}</button>
      <button type="button" class="btn" id="ptUpCancel">${esc(t('pt_up_cancel'))}</button>
    </div>`;
  const roundEl = document.getElementById('ptUpRound');
  const round = () => Math.max(1, Math.min(99, parseInt(roundEl.value, 10) || 1));
  const sync = () => {
    const n = round();
    document.getElementById('ptUpPath').textContent = spec.file(n);
    const note = document.getElementById('ptUpRoundNote');
    const curR = cur && cur.round;
    note.className = curR && n < curR ? 'pt-up-warn' : 'pt-up-note';
    note.textContent = !curR ? '' : n === curR ? t('pt_up_round_same', n)
      : n > curR ? t('pt_up_round_higher', n, curR) : t('pt_up_round_lower', n, curR);
  };
  roundEl.addEventListener('input', sync);
  sync();
  document.getElementById('ptUpCancel').addEventListener('click', ptUpBoxClose);
  document.getElementById('ptUpGo').addEventListener('click', e => ptUpCommit(pid, file, round(), e.currentTarget));
}

async function ptUpCommit(pid, file, round, btn, retried) {
  const token = getGithubToken(false);
  if (!token) return;
  const spec = PT_UP_SPECS[pid];
  const path = spec.file(round);
  const box = document.getElementById('ptUpBox');
  btn.disabled = true;
  btn.textContent = t('pt_up_uploading');
  try {
    const b64 = await new Promise((ok, bad) => {
      const fr = new FileReader();
      fr.onload = () => ok(String(fr.result).split(',')[1] || '');
      fr.onerror = () => bad(fr.error);
      fr.readAsDataURL(file);
    });
    const api = `https://api.github.com/repos/${GITHUB_REPO}/contents/${encodeURIComponent(path)}`;
    const getResp = await fetch(api + '?ref=main', { headers: ghHeaders(token), cache: 'no-store' });
    // A stored token that has expired is the usual first failure: ask for a new one
    // right here and try once more, instead of sending people to find a 🔑 elsewhere.
    if (getResp.status === 401 && !retried) {
      if (!getGithubToken(true) || getGithubToken(false) === token) throw new Error(ghErr('GET', 401));
      return ptUpCommit(pid, file, round, btn, true);
    }
    let sha;
    if (getResp.ok) sha = (await getResp.json()).sha;
    else if (getResp.status !== 404) throw new Error(ghErr('GET', getResp.status));
    const putResp = await fetch(api, {
      method: 'PUT',
      headers: { ...ghHeaders(token), 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: `Upload ${spec.label} results (Round ${round}) via dashboard`, content: b64, sha, branch: 'main' }),
    });
    if (!putResp.ok) throw new Error(ghErr('PUT', putResp.status, (await putResp.text()).slice(0, 200)));
    box.innerHTML = `<p class="pt-up-note">${esc(t('pt_up_done', path))}</p>
      <div class="pt-up-actions"><button type="button" class="btn small" id="ptUpClose">${esc(t('pt_up_close'))}</button></div>`;
    document.getElementById('ptUpClose').addEventListener('click', ptUpBoxClose);
    const strip = document.getElementById('refreshStatus');
    runRefreshWorkflow(token);
    if (strip) strip.scrollIntoView({ behavior: 'smooth', block: 'start' });
  } catch (err) {
    btn.disabled = false;
    btn.textContent = t('pt_up_confirm');
    alert(t('pt_up_fail', String((err && err.message) || err)));
  }
}

// "與上一輪比較": build_pretest.py puts platforms[X].compare (previous round's workbook vs
// the current one, matched on case ID); this draws it as tiles plus collapsible lists.
function ptcResBadge(res) {
  const cls = res === 'Pass' ? 'done' : (res === 'Fail' ? 'todo' : (res === 'Block' ? 'progress' : 'unknown'));
  return `<span class="badge ${cls}">${esc(res || '—')}</span>`;
}
function ptcListHtml(key, rows, open, withPrev) {
  const head = `<tr><th>${esc(t('ptc_th_case'))}</th><th>${esc(t('ptc_th_sec'))}</th><th>${esc(t('ptc_th_title'))}</th>
    <th>${esc(t('ptc_th_res'))}</th>${withPrev ? `<th>${esc(t('ptc_th_remark'))}</th><th>${esc(t('ptc_th_bug'))}</th>` : ''}</tr>`;
  const body = rows.map(r => `<tr><td style="white-space:nowrap"><b>${esc(r.id)}</b>${r.conn ? `<div class="caption" style="margin:0">${esc(r.conn)}</div>` : ''}</td><td>${esc(r.sec || '')}</td><td>${esc(r.title || '')}</td>
    <td style="white-space:nowrap">${r.prev ? ptcResBadge(r.prev) + ' → ' : ''}${ptcResBadge(r.res)}</td>
    ${withPrev ? `<td class="rm">${esc(r.remark || '')}</td>
    <td style="white-space:nowrap">${(r.bugs || []).filter(k => /^[A-Z][A-Z0-9]+-\d+$/.test(k)).map(k => `<a href="${esc(ticketUrl(k))}" target="_blank" rel="noopener">${esc(k)}</a>`).join('<br>')}</td>` : ''}</tr>`).join('');
  return `<details class="ptc-list"${open ? ' open' : ''}><summary>${esc(t(key))}<span class="n">${rows.length}</span></summary>
    ${rows.length ? `<div class="table-wrap"><table><thead>${head}</thead><tbody>${body}</tbody></table></div>`
                  : `<p class="caption" style="margin:0 12px 10px">${esc(t('ptc_none'))}</p>`}</details>`;
}
function ptcPlatformHtml(p, tagColor) {
  const c = p.compare;
  const pct = (a, b) => b ? Math.round(a / b * 100) + '%' : '—';
  const suite = c.suite && p.suite && c.suite !== p.suite ? ` · ${esc(c.suite)} → ${esc(p.suite)}` : '';
  return `<div class="ptc-plat">
    <h3><span class="pt-tag" style="background:${tagColor}">${esc(p.id)}</span>${esc(p.name)} · ${esc(t('ptc_title', c.round, p.round))}${suite}</h3>
    <div class="stat-row">
      <div class="stat-tile"><div class="label">${esc(t('ptc_tile_regress'))}</div><div class="value" style="color:var(--critical)">${c.regress.length}</div>
        <div class="sub">Pass → Fail / Block</div></div>
      <div class="stat-tile"><div class="label">${esc(t('ptc_tile_improve'))}</div><div class="value" style="color:var(--good)">${c.improve.length}</div>
        <div class="sub">Fail / Block → Pass</div></div>
      <div class="stat-tile"><div class="label">${esc(t('ptc_tile_rate'))}</div>
        <div class="value">${pct(c.common_pass_prev, c.common_exec_prev)} → ${pct(c.common_pass_cur, c.common_exec_cur)}</div>
        <div class="sub">${esc(t('ptc_tile_rate_sub', c.common))}</div></div>
      <div class="stat-tile"><div class="label">${esc(t('ptc_tile_scope'))}</div><div class="value">${c.total} → ${p.total}</div>
        <div class="sub">${esc(t('ptc_tile_scope_sub', c.removed.length, c.added.length))}</div></div>
    </div>
    ${ptcListHtml('ptc_regress', c.regress, true, true)}
    ${ptcListHtml('ptc_improve', c.improve, false, true)}
    ${c.changed.length ? ptcListHtml('ptc_changed', c.changed, false, true) : ''}
    ${c.removed.length ? ptcListHtml('ptc_removed', c.removed, false, false) : ''}
    ${c.added.length ? ptcListHtml('ptc_added', c.added, false, false) : ''}
  </div>`;
}
function ptcCardHtml(plats, order) {
  const have = order.filter(k => plats[k] && plats[k].compare);
  if (!have.length) return '';
  const colors = { CP: 'var(--series-cp)', AA: 'var(--series-aa, #e8710a)' };
  return `<section class="card ptc-card">
    <h2>${esc(t('ptc_heading'))}</h2>
    <p class="caption">${esc(t('ptc_caption'))}</p>
    ${have.map(k => ptcPlatformHtml(plats[k], colors[k] || 'var(--muted)')).join('')}
  </section>`;
}

// --- Pretest analysis views ("CP 分析" / "AA 分析") ----------------------------------
// Everything is worked out from the current round's workbook, its compare block and the
// Jira data on the page, so it follows every refresh. Owner of a failing case:
//   H = one of its bugs is "is blocked by" an NR1LB ticket, or carries a Harman risk tag
//   M = otherwise one of its bugs is still open on our side
//   F = it has bugs and all of them are fixed / ready for test / closed
//   J = no bug at all (verdict, waiver, "same as FCA" …)
const PT_PLAN_NOTES = {
  CP: makeTabNotes({ id: 'ptPlanCP', path: 'pretest_plan_cp.json', initial: RAW.pretest_plan_cp,
    headingKey: 'pta_plan_heading_CP', captionKey: 'pta_plan_caption', commitMessage: 'Update CP pretest plan via dashboard' }),
  AA: makeTabNotes({ id: 'ptPlanAA', path: 'pretest_plan_aa.json', initial: RAW.pretest_plan_aa,
    headingKey: 'pta_plan_heading_AA', captionKey: 'pta_plan_caption', commitMessage: 'Update AA pretest plan via dashboard' }),
};
const PTA_COLOR = { H: 'var(--critical)', M: 'var(--series-cp)', F: 'var(--good)', J: '#98a2b3' };
const PTA_FIXED_RE = /^(done|closed|resolved|fixed|released|verified|ready for test|ready for integration|eng build|non-issue|waiver)$/i;
const PTA_FILTER = { CP: '', AA: '' };
function ptaBug(k) {
  const tk = ptTicket(k);
  if (!tk) return { k, known: false, cls: 'M', lbs: [], tag: false };
  const lbs = (tk.lk || []).filter(l => l && typeof l === 'object' && /^NR1LB-\d+$/.test(l.k || '') && /blocked by/i.test(l.r || ''));
  const tag = /harman/i.test(bugRiskLabel(k) || '');
  const fixed = !!tk.done || PTA_FIXED_RE.test(String(tk.status || '').trim());
  return { k, known: true, tk, lbs, tag, cls: fixed ? 'F' : (lbs.length || tag ? 'H' : 'M') };
}
function ptaAnalyze(p) {
  const ck = c => c.id + '|' + (c.conn || '');
  const cmp = p.compare || null;
  const reg = new Map(((cmp && cmp.regress) || []).map(r => [ck(r), r]));
  const added = new Set(((cmp && cmp.added) || []).map(ck));
  const changed = new Map(((cmp && cmp.changed) || []).map(r => [ck(r), r]));
  const bad = r => r === 'Fail' || r === 'Block';
  const rows = p.cases.filter(c => bad(c.res)).map(c => {
    const key = ck(c);
    const bugs = (c.bugs || []).filter(k => /^NR1L[A-Z]*-\d+$/.test(k) || ptTicket(k)).map(ptaBug);
    const cls = bugs.some(b => b.cls === 'H') ? 'H' : bugs.some(b => b.cls === 'M') ? 'M' : bugs.length ? 'F' : 'J';
    let kind = 'carried', prev = null;
    if (!cmp) kind = '';
    else if (reg.has(key)) { kind = 'reg'; prev = 'Pass'; }
    else if (added.has(key)) kind = 'new';
    else if (changed.has(key)) { prev = changed.get(key).prev; kind = bad(prev) ? 'carried' : 'new'; }
    else prev = c.res;
    return { c, key, bugs, cls, kind, prev };
  });
  const secs = new Map();
  rows.forEach(r => {
    const name = r.c.sec || '—';
    if (!secs.has(name)) secs.set(name, { name, n: 0, reg: 0, H: 0, M: 0, F: 0, J: 0 });
    const x = secs.get(name); x.n++; x[r.cls]++; if (r.kind === 'reg') x.reg++;
  });
  const lbs = new Map();
  rows.forEach(r => r.bugs.forEach(b => {
    if (b.cls !== 'H') return;
    const list = b.lbs.length ? b.lbs : [{ k: '*tag*', s: '', t: '' }];
    list.forEach(l => {
      if (!lbs.has(l.k)) lbs.set(l.k, { k: l.k, s: l.s || '', t: l.t || '', cases: new Set(), bugs: new Set() });
      const e = lbs.get(l.k); e.cases.add(r.key); e.bugs.add(b.k); if (l.s) e.s = l.s; if (l.t) e.t = l.t;
    });
  }));
  const who = new Map();
  rows.forEach(r => r.bugs.forEach(b => {
    if (b.cls !== 'M' || !b.known) return;
    const a = b.tk.assignee || 'Unassigned';
    if (!who.has(a)) who.set(a, { a, bugs: new Set(), cases: new Set() });
    who.get(a).bugs.add(b.k); who.get(a).cases.add(r.key);
  }));
  const n = cls => rows.filter(r => r.cls === cls).length;
  return { p, cmp, rows, secs: [...secs.values()].sort((a, b) => b.n - a.n || a.name.localeCompare(b.name)),
           lbs: [...lbs.values()].sort((a, b) => (a.k === '*tag*') - (b.k === '*tag*') || b.cases.size - a.cases.size || a.k.localeCompare(b.k)),
           who: [...who.values()].sort((a, b) => b.bugs.size - a.bugs.size || b.cases.size - a.cases.size),
           cnt: { H: n('H'), M: n('M'), F: n('F'), J: n('J') },
           kinds: { reg: rows.filter(r => r.kind === 'reg').length, carried: rows.filter(r => r.kind === 'carried').length, new: rows.filter(r => r.kind === 'new').length } };
}
// A filter is "k=v;k=v" (cls, kind, sec, lb, who); '' shows every failing case.
function ptaParse(f) { const o = {}; (f || '').split(';').filter(Boolean).forEach(x => { const i = x.indexOf('='); o[x.slice(0, i)] = x.slice(i + 1); }); return o; }
function ptaF(o) { return Object.entries(o).filter(([, v]) => v !== '' && v != null).map(([k, v]) => `${k}=${v}`).join(';'); }
function ptaMatch(r, o) {
  if (o.cls && r.cls !== o.cls) return false;
  if (o.kind && r.kind !== o.kind) return false;
  if (o.sec && (r.c.sec || '—') !== o.sec) return false;
  if (o.lb) {
    if (o.lb === '*tag*') { if (!r.bugs.some(b => b.cls === 'H' && !b.lbs.length)) return false; }
    else if (!r.bugs.some(b => b.cls === 'H' && b.lbs.some(l => l.k === o.lb))) return false;
  }
  if (o.who && !r.bugs.some(b => b.cls === 'M' && b.known && (b.tk.assignee || 'Unassigned') === o.who)) return false;
  if (o.bug && !r.bugs.some(b => b.k === o.bug)) return false;
  return true;
}
function ptaFilterLabel(o) {
  const parts = [];
  if (o.kind) parts.push(t('pta_f_kind_' + o.kind));
  if (o.cls) parts.push(t('pta_cls_' + o.cls));
  if (o.sec) parts.push(o.sec);
  if (o.lb) parts.push(o.lb === '*tag*' ? t('pta_lb_tag') : o.lb);
  if (o.who) parts.push(o.who);
  if (o.bug) parts.push(o.bug);
  return parts.join(' · ');
}
const ptaPct = (a, b) => b ? (a / b * 100).toFixed(1) + '%' : '—';
function ptaListHtml(A, pid) {
  const o = ptaParse(PTA_FILTER[pid]);
  const order = { H: 0, M: 1, F: 2, J: 3 };
  const rows = A.rows.filter(r => ptaMatch(r, o)).sort((a, b) => order[a.cls] - order[b.cls] || (a.c.sec || '').localeCompare(b.c.sec || '') || a.c.id.localeCompare(b.c.id));
  const badge = res => `<span class="badge ${res === 'Pass' ? 'done' : res === 'Fail' ? 'todo' : res === 'Block' ? 'progress' : 'unknown'}">${esc(res || '—')}</span>`;
  const bugHtml = b => `<span class="bugk"><a href="${esc(ticketUrl(b.k))}" target="_blank" rel="noopener">${esc(b.k)}</a>
      <small>${esc(b.known ? b.tk.status : t('pt_bug_unknown'))}${b.known && b.tk.assignee ? ' · ' + esc(b.tk.assignee) : ''}</small>
      ${b.lbs.map(l => ` → <a href="${esc(ticketUrl(l.k))}" target="_blank" rel="noopener">${esc(l.k)}</a>`).join('')}</span>`;
  return `<div class="pta-fbar">${PTA_FILTER[pid]
      ? `<b>${esc(t('pta_list_shown', ptaFilterLabel(o), rows.length))}</b><button type="button" class="btn small" data-pta-f="">${esc(t('pta_list_clear'))}</button>`
      : `<b>${esc(t('pta_list_all', rows.length))}</b>`}</div>
    <div class="table-wrap"><table><thead><tr><th>${esc(t('pta_th_case'))}</th><th>${esc(t('pta_th_sec'))}</th><th>${esc(t('pta_th_test'))}</th>
      <th>${esc(t('pta_th_res'))}</th><th>${esc(t('pta_th_owner'))}</th><th>${esc(t('pta_th_bug'))}</th><th>${esc(t('pta_th_remark'))}</th></tr></thead>
    <tbody>${rows.map(r => `<tr><td style="white-space:nowrap"><b>${esc(r.c.id)}</b>${r.c.conn ? `<div class="caption" style="margin:0">${esc(r.c.conn)}</div>` : ''}</td>
      <td>${esc(r.c.sec || '')}</td><td>${esc(r.c.title || '')}</td>
      <td style="white-space:nowrap">${r.prev && r.prev !== r.c.res ? badge(r.prev) + ' → ' : ''}${badge(r.c.res)}</td>
      <td><span class="pta-own" style="background:${PTA_COLOR[r.cls]}">${esc(t('pta_cls_' + r.cls))}</span></td>
      <td>${r.bugs.map(bugHtml).join('')}</td><td class="rm">${esc(r.c.remark || '')}</td></tr>`).join('')}</tbody></table></div>`;
}
function ptaViewHtml(p) {
  const A = ptaAnalyze(p), pid = p.id, c = p.counts, ex = p.executed, nF = A.rows.length, cmp = A.cmp;
  const f = o => esc(ptaF(o));
  const proj = A.cnt.F + A.cnt.J;
  // 1. tiles
  const rateSub = cmp ? t('pta_c_rate_sub', cmp.common, ptaPct(cmp.common_pass_prev, cmp.common_exec_prev), ptaPct(cmp.common_pass_cur, cmp.common_exec_cur))
                      : t('pta_c_rate_first', c.Pass, ex);
  const prevRate = cmp && cmp.counts ? ptaPct(cmp.counts.Pass, cmp.executed) : '';
  const tiles = `<div class="stat-row">
    <div class="stat-tile" data-pta-f=""><div class="label">${esc(t('pta_c_rate'))}</div>
      <div class="value">${prevRate ? `<small>${prevRate} → </small>` : ''}<span style="color:var(--critical)">${ptaPct(c.Pass, ex)}</span></div>
      <div class="sub">${esc(rateSub)}</div></div>
    <div class="stat-tile" data-pta-f="${f({ kind: cmp ? 'reg' : '' })}"><div class="label">${esc(t('pta_c_kind'))}</div>
      ${cmp ? `<div class="value"><span data-pta-f="kind=reg" style="color:var(--critical)">${A.kinds.reg}</span><small> / </small><span data-pta-f="kind=carried">${A.kinds.carried}</span></div>
      <div class="sub">${esc(t('pta_c_kind_sub', A.kinds.reg, A.kinds.carried))}${A.kinds.new ? `<span data-pta-f="kind=new">${esc(t('pta_c_kind_new', A.kinds.new))}</span>` : ''}</div>`
           : `<div class="value">${nF}</div><div class="sub">${esc(t('pta_c_kind_none', nF))}</div>`}</div>
    <div class="stat-tile" data-pta-f="cls=H"><div class="label">${esc(t('pta_c_owner', nF))}</div>
      <div class="value"><small>Harman </small><span style="color:var(--critical)">${A.cnt.H}</span><small> / ${nF}</small></div>
      <div class="sub">${['M', 'F', 'J'].map(k => `<span data-pta-f="cls=${k}">${esc(t('pta_cls_' + k))} ${A.cnt[k]}</span>`).join(' · ')}</div></div>
    <div class="stat-tile" data-pta-f="${f({ cls: '' })}"><div class="label">${esc(t('pta_c_proj'))}</div>
      <div class="value"><span style="color:var(--series-cp)">${c.Pass + proj}</span><small> / ${ex}</small></div>
      <div class="sub"><span data-pta-f="cls=F">${esc(t('pta_c_proj_sub', proj, ptaPct(c.Pass + proj, ex)))}</span></div></div>
  </div>`;
  // 2. sections
  const max = Math.max(1, ...A.secs.map(x => x.n));
  const secHtml = A.secs.map(x => `<div class="pta-sec">
      <div class="lab"><b data-pta-f="${f({ sec: x.name })}">${esc(x.name)}</b><b>${x.n}</b>${x.reg ? `<span class="muted" data-pta-f="${f({ sec: x.name, kind: 'reg' })}">· ${esc(t('pta_reg_n', x.reg))}</span>` : ''}</div>
      <div class="pta-bar" style="width:${Math.max(4, x.n / max * 100)}%">${['H', 'M', 'F', 'J'].filter(k => x[k]).map(k =>
        `<span style="flex:${x[k]};background:${PTA_COLOR[k]}" title="${esc(t('pta_cls_' + k))} ${x[k]}" data-pta-f="${f({ sec: x.name, cls: k })}">${x[k]}</span>`).join('')}</div>
    </div>`).join('');
  const legend = `<div class="pta-leg">${['H', 'M', 'F', 'J'].map(k => `<span data-pta-f="cls=${k}"><i style="background:${PTA_COLOR[k]}"></i>${esc(t('pta_cls_' + k))}</span>`).join('')}</div>`;
  // 3. Harman table
  const short = (x, n) => { x = String(x || '').replace(/^(\[[^\]]*\]\s*)+/, ''); return x.length > n ? x.slice(0, n - 1) + '…' : x; };
  const lbShown = A.lbs.filter(e => e.k !== '*tag*').slice(0, 7).concat(A.lbs.filter(e => e.k === '*tag*'));
  const lbRows = lbShown.map(e => `<tr>
      <td>${e.k === '*tag*' ? esc(t('pta_lb_tag')) : `<a href="${esc(ticketUrl(e.k))}" target="_blank" rel="noopener">${esc(e.k)}</a>`}</td>
      <td title="${esc(e.t || '')}">${esc(e.k === '*tag*' ? [...e.bugs].join(', ') : short(e.t, 46))}</td>
      <td class="n" data-pta-f="${f({ lb: e.k })}">${e.cases.size}</td><td>${esc(e.s || '')}</td></tr>`).join('');
  const lbHtml = A.lbs.length ? `<div class="table-wrap"><table style="table-layout:fixed;width:100%"><colgroup><col style="width:27%"><col style="width:43%"><col style="width:11%"><col style="width:19%"></colgroup><thead><tr><th>${esc(t('pta_th_lb'))}</th><th>${esc(t('pta_th_issue'))}</th>
      <th>${esc(t('pta_th_cases'))}</th><th>${esc(t('pta_th_status'))}</th></tr></thead><tbody>${lbRows}</tbody></table></div>
      <p class="caption" style="margin:6px 0 0">${esc(t('pta_lb_note'))}</p>`
    : `<p class="caption">${esc(t('pta_lb_none'))}</p>`;
  // 4. suggested actions
  const lbDone = st => /^(done|closed|resolved|fixed|released)$/i.test(st || '');
  const acts = [];
  if (A.cnt.F) acts.push([`cls=F`, t('pta_a_retest', A.cnt.F)]);
  if (A.cnt.J) acts.push([`cls=J`, t('pta_a_judge', A.cnt.J)]);
  A.lbs.filter(e => e.k !== '*tag*' && lbDone(e.s)).forEach(e => acts.push([ptaF({ lb: e.k }), t('pta_a_lbdone', e.k, e.cases.size)]));
  A.lbs.filter(e => e.k !== '*tag*' && !lbDone(e.s)).slice(0, 3).forEach(e => acts.push([ptaF({ lb: e.k }), t('pta_a_lb', e.k, e.s, e.cases.size)]));
  A.who.slice(0, 2).forEach(w => acts.push([ptaF({ who: w.a }), t('pta_a_who', w.a, w.bugs.size, w.cases.size)]));
  const regTop = A.secs.filter(x => x.reg).sort((a, b) => b.reg - a.reg)[0];
  if (regTop) acts.push([ptaF({ sec: regTop.name, kind: 'reg' }), t('pta_a_reg', regTop.name, regTop.reg)]);
  const actHtml = `<ol class="pta-act">${acts.map(([fl, txt]) => `<li data-pta-f="${esc(fl)}">${esc(txt)}</li>`).join('')}</ol>`;
  return `<div class="pta" data-pta="${pid}">
    <div class="pta-head"><span class="pt-tag" style="background:${pid === 'CP' ? 'var(--series-cp)' : 'var(--series-aa)'}">${esc(pid)}</span>${esc(t('pta_title', p.name, p.suite || '', p.round))}</div>
    ${tiles}
    <div class="pta-grid">
      <section class="card"><h2>${esc(t('pta_h_sec', nF))}</h2>${secHtml}${legend}</section>
      <section class="card pta-lb"><h2>${esc(t('pta_h_lb', A.cnt.H, nF))}</h2>${lbHtml}</section>
      <section class="card"><h2>${esc(t('pta_h_act'))}</h2>${actHtml}</section>
    </div>
    <div class="pta-concl">${esc(t('pta_concl', nF, A.cnt.H, A.cnt.M, A.cnt.F, A.cnt.J, ptaPct(c.Pass + proj, ex)))}</div>
    <section class="card pta-list" data-pta-list="${pid}"><h2>${esc(t('pta_list_h'))}</h2><div data-pta-list-body>${ptaListHtml(A, pid)}</div></section>
    ${PT_PLAN_NOTES[pid] ? PT_PLAN_NOTES[pid].cardHtml() : ''}
  </div>`;
}
// --- Harman dependency (4th view of the Pretest results) -----------------------------
// Rows = every NR1LB ticket that blocks a failing Pretest case on either platform (plus
// bugs tagged Harman with no NR1LB link), with the CP / AA case counts worked out live;
// the hand-written fields live in harman_deps.json. "Download MD slides" builds a .pptx
// from the MD template embedded in the page (templates/md_slide_template.pptx).
const GITHUB_HD_PATH = 'harman_deps.json';
const HD = Object.assign({ updated_at: null, updated_by: null, items: {}, extra: [] }, RAW.harman_deps || {});
let HD_EDIT = false;
const HD_PRIOS = ['Highest', 'High', 'Medium', 'Low'];
function hdCaseIds(v) { return [...new Set(String(v || '').split(/[\s,;、，]+/).filter(Boolean))]; }
function hdRows(plats) {
  const rows = new Map();
  ['CP', 'AA'].forEach(pid => {
    if (!plats[pid]) return;
    const A = ptaAnalyze(plats[pid]);
    A.rows.forEach(r => r.bugs.forEach(b => {
      if (b.cls !== 'H') return;
      const links = b.lbs.length ? b.lbs : [{ k: b.k, s: b.known ? b.tk.status : '', t: b.known ? b.tk.summary : '', tag: true }];
      links.forEach(l => {
        if (!rows.has(l.k)) rows.set(l.k, { key: l.k, jira: l.k, tag: !!l.tag, status: l.s || '', title: l.t || '', CP: new Set(), AA: new Set(), md: new Set(), prio: '' });
        const e = rows.get(l.k);
        e[pid].add(r.key); e.md.add(b.k);
        if (l.s) e.status = l.s; if (l.t) e.title = l.t;
        const bp = b.known ? b.tk.priority : '';
        if (bp && (HD_PRIOS.indexOf(bp) >= 0) && (!e.prio || HD_PRIOS.indexOf(bp) < HD_PRIOS.indexOf(e.prio))) e.prio = bp;
      });
    }));
  });
  const NB = RAW.nr1lb || {};
  const ownerOf = (key, m) => {
    if (m.owner === 'H' || m.owner === 'M') return { owner: m.owner, ownerAuto: false };
    const team = (NB[key] || {}).team || '';
    return { owner: /pm team/i.test(team) ? 'M' : 'H', ownerAuto: true };
  };
  const out = [...rows.values()].map(e => {
    const m = HD.items[e.key] || {};
    const nb = NB[e.key];
    if (nb) { if (nb.s) e.status = nb.s; if (nb.t) e.title = nb.t; e.team = nb.team || ''; e.stCat = nb.cat || ''; }
    Object.assign(e, ownerOf(e.key, m), { ownerSet: m.owner || '' });
    const clean = String(e.title || '').replace(/^(\[[^\]]*\]\s*)+/, '') || String(e.title || '');
    return Object.assign(e, { auto: true, cat: m.cat || 'CPAA Pretest', item: m.item || (e.tag ? t('hd_tag_item', clean || e.key) : clean),
      priority: m.priority || e.prio, target: m.target || '', impact: m.impact || '', hide: !!m.hide, keep: !!m.keep });
  });
  // A hand-added row has no failing case to count from, so its case IDs can be typed in
  // (cpCases / aaCases). The workbook wins as soon as it links a case to the ticket.
  (HD.extra || []).forEach((x, i) => {
    const hit = rows.get(x.jira);
    const typed = { CP: hdCaseIds(x.cpCases), AA: hdCaseIds(x.aaCases) };
    const nb = NB[x.jira] || {};
    const own = ownerOf(x.jira, x);
    out.push({ key: 'x:' + (x.id || i), id: x.id || String(i), auto: false, jira: x.jira || '', status: nb.s || (hit ? hit.status : ''), title: '',
      team: nb.team || '', stCat: nb.cat || '', owner: own.owner, ownerAuto: own.ownerAuto, ownerSet: x.owner || '',
      CP: hit ? hit.CP : new Set(typed.CP), AA: hit ? hit.AA : new Set(typed.AA), typedCases: !hit && !!(typed.CP.length || typed.AA.length),
      cpCases: typed.CP.join(' '), aaCases: typed.AA.join(' '), md: new Set(), cat: x.cat || 'CPAA Pretest', item: x.item || '',
      priority: x.priority || '', target: x.target || '', impact: x.impact || '', hide: !!x.hide, keep: !!x.keep });
  });
  // keep: one-off exception set in harman_deps.json (NR1LB-238) - closed by Harman without a
  // fix, so it stays on the list. Every other Done ticket is hidden as usual.
  out.forEach(r => { r.done = hdIsDone(r) && !r.keep; });
  const catOrder = [];
  out.forEach(r => { if (!catOrder.includes(r.cat)) catOrder.push(r.cat); });
  if (catOrder.includes('CPAA Pretest')) { catOrder.splice(catOrder.indexOf('CPAA Pretest'), 1); catOrder.unshift('CPAA Pretest'); }
  return out.sort((a, b) => (a.owner === 'M') - (b.owner === 'M') || catOrder.indexOf(a.cat) - catOrder.indexOf(b.cat) || (b.CP.size + b.AA.size) - (a.CP.size + a.AA.size)
                         || HD_PRIOS.indexOf(a.priority) - HD_PRIOS.indexOf(b.priority) || a.key.localeCompare(b.key));
}
// A Harman ticket whose Jira status is done (statusCategory "done" from nr1lb.json, or a
// done-like status name when the ticket was not fetched) has nothing left to chase, so the
// view and the slides leave it out. Edit mode still lists it, dimmed, so its fields can be
// looked at; if it is reopened it comes back by itself.
function hdIsDone(r) {
  if (r.stCat) return r.stCat === 'done';
  return /^(done|closed|resolved|rejected|cancell?ed|non-issue)$/i.test(String(r.status || '').trim());
}
function hdJiraHtml(r) {
  if (!r.jira) return 'NA';
  const a = `<a href="${esc(ticketUrl(r.jira))}" target="_blank" rel="noopener">${esc(r.jira)}</a>`;
  return r.tag ? `NA<br><small>(${a})</small>` : a;
}
function hdImpactLines(r) {
  const lines = [];
  if (r.status) lines.push({ t: t('hd_status', r.status), cls: 'st' });
  String(r.impact || '').split('\n').map(x => x.trim()).filter(Boolean).forEach(x =>
    lines.push(x.startsWith('!') ? { t: x.slice(1).trim(), cls: 'em' } : { t: x, cls: '' }));
  return lines;
}
function hdTableHtml(plats) {
  const all = hdRows(plats);
  const rows = all.filter(r => HD_EDIT || (!r.hide && !r.done));
  const doneN = all.filter(r => r.done && !r.hide).length;
  const doneNote = doneN && !HD_EDIT ? `<p class="caption" style="margin:0 0 8px">${esc(t('hd_done_hidden', doneN))}</p>` : '';
  if (!rows.length && !HD_EDIT) return doneNote + `<p class="caption">${esc(t('hd_none'))}</p>`;
  const head = `<tr><th>${esc(t('hd_th_cat'))}</th><th>${esc(t('hd_th_item'))}</th><th>${esc(t('hd_th_jira'))}</th><th>${esc(t('hd_th_owner'))}</th><th>${esc(t('hd_th_prio'))}</th>
    <th>${esc(t('hd_th_target'))}</th><th>${esc(t('hd_th_cases'))}</th><th>${esc(t('hd_th_impact'))}</th>${HD_EDIT ? `<th>${esc(t('hd_th_hide'))}</th>` : ''}</tr>`;
  const cases = r => r.typedCases ? ['CP', 'AA'].filter(p => plats[p]).map(p =>
      `<b title="${esc([...r[p]].join(', '))}"${r[p].size ? ' style="color:var(--critical);font-weight:inherit"' : ''}>${p} ${r[p].size}</b>`).join(' / ') + `<div class="team">${esc(t('hd_cases_typed'))}</div>`
    : ['CP', 'AA'].filter(p => plats[p]).map(p => r[p].size
      ? `<span data-hd-go="${p}" data-hd-lb="${esc(r.tag ? '*tag*' : r.jira)}">${p} ${r[p].size}</span>` : `${p} 0`).join(' / ');
  let body = '';
  if (HD_EDIT) {
    const cats = [...new Set(hdRows(plats).map(r => r.cat).concat(['CPAA Pretest', 'ITU-T']))];
    body = rows.map(r => `<tr data-hd-row="${esc(r.key)}"${r.hide || r.done ? ' class="hidden-row"' : ''}>
      <td><input type="text" data-hd-k="cat" value="${esc(r.cat)}" list="hdCats"></td>
      <td><input type="text" data-hd-k="item" value="${esc(r.item)}"></td>
      <td>${r.auto ? hdJiraHtml(r) : `<input type="text" data-hd-k="jira" value="${esc(r.jira)}" placeholder="NR1LB-xxx">`}</td>
      <td><select data-hd-k="owner"><option value="">${esc(t('hd_own_auto', t('hd_own_' + (r.ownerAuto ? r.owner : ((r.team && /pm team/i.test(r.team)) ? 'M' : 'H')))))}</option>
        ${['H', 'M'].map(o => `<option value="${o}"${r.ownerSet === o ? ' selected' : ''}>${esc(t('hd_own_' + o))}</option>`).join('')}</select>
        ${r.team ? `<div class="team">${esc(t('hd_team', r.team))}</div>` : ''}</td>
      <td><select data-hd-k="priority"><option value=""></option>${HD_PRIOS.map(x => `<option${x === r.priority ? ' selected' : ''}>${x}</option>`).join('')}</select></td>
      <td><input type="text" data-hd-k="target" value="${esc(r.target)}" placeholder="R7B / Dec 28 / TBD"></td>
      <td class="cases">${cases(r)}${r.auto ? '' : ['CP', 'AA'].map(p => `<input type="text" data-hd-k="${p.toLowerCase()}Cases" value="${esc(r[p.toLowerCase() + 'Cases'])}" placeholder="${esc(t('hd_cases_ph', p))}">`).join('')}</td>
      <td>${r.status ? `<div class="caption" style="margin:0 0 3px">${esc(t('hd_status', r.status))}${r.done ? ' · ' + esc(t('hd_done_tag')) : ''}</div>` : ''}<textarea data-hd-k="impact" placeholder="${esc(t('hd_impact_hint'))}">${esc(r.impact)}</textarea></td>
      <td style="text-align:center"><input type="checkbox" data-hd-k="hide"${r.hide ? ' checked' : ''}>${r.keep ? `<label class="team" style="display:block"><input type="checkbox" data-hd-k="keep"${r.keep ? ' checked' : ''}> ${esc(t('hd_keep'))}</label>` : ''}${r.auto ? '' : `<br><button type="button" class="btn small" data-hd-del="${esc(r.id)}">${esc(t('hd_del'))}</button>`}</td>
    </tr>`).join('') + `<datalist id="hdCats">${cats.map(x => `<option value="${esc(x)}">`).join('')}</datalist>`;
  } else {
    // View mode: one table per action owner (Harman first, then MD), like the slides.
    const groups = ['H', 'M'].map(o => [o, rows.filter(r => r.owner === o)]).filter(([, g]) => g.length);
    const tbl = g => g.map((r, i) => {
      const span = (i === 0 || g[i - 1].cat !== r.cat) ? g.slice(i).findIndex(x => x.cat !== r.cat) : 0;
      const n = span < 0 ? g.length - i : span;
      return `<tr>${n ? `<td class="cat" rowspan="${n}">${esc(r.cat)}</td>` : ''}
        <td class="item">${esc(r.item)}</td><td>${hdJiraHtml(r)}</td>
        <td><span class="hd-own ${r.owner}">${esc(t('hd_own_' + r.owner))}</span>${r.team ? `<div class="team">${esc(t('hd_team', r.team))}</div>` : ''}</td>
        <td class="pr-${esc(r.priority || '')}">${esc(r.priority || '')}</td>
        <td class="${/tbd/i.test(r.target) ? 'tg-red' : ''}">${esc(r.target || '')}</td><td class="cases">${cases(r)}</td>
        <td class="imp">${hdImpactLines(r).map(l => `<div class="${l.cls}">${esc(l.t)}</div>`).join('')}</td></tr>`;
    }).join('');
    return doneNote + groups.map(([o, g]) => `<div class="hd-grp"><span class="hd-own ${o}">${esc(t('hd_own_' + o))}</span>${esc(t('hd_grp_' + o, g.length))}</div>
      <div class="table-wrap"><table class="hd-table"><thead>${head}</thead><tbody>${tbl(g)}</tbody></table></div>`).join('');
  }
  return `<div class="table-wrap"><table class="hd-table"><thead>${head}</thead><tbody>${body}</tbody></table></div>`;
}
function hdViewHtml(plats) {
  const src = ['CP', 'AA'].filter(p => plats[p]).map(p => `${p} Round ${plats[p].round || '?'}`);
  return `<div class="hd" data-hd>
    <div class="pta-head" style="justify-content:space-between">
      <span>${esc(t('hd_heading'))}</span>
      <span class="hd-bar">
        ${HD_EDIT ? `<button type="button" class="btn small" data-hd-act="add">${esc(t('hd_add'))}</button>
          <button type="button" class="btn small" data-hd-act="cancel">${esc(t('hd_cancel'))}</button>
          <button type="button" class="btn small primary" data-hd-act="save">${esc(t('hd_save'))}</button>`
        : `<button type="button" class="btn small" data-hd-act="edit">${esc(t('hd_edit'))}</button>
          <button type="button" class="btn small primary" data-hd-act="dl">${esc(t('hd_dl'))}</button>`}
        <span class="save-state" data-hd-state></span>
      </span>
    </div>
    <p class="caption" style="margin:0 0 4px">${esc(t('hd_caption', src[0] || '', src[1] || ''))}</p>
    ${HD.updated_at ? `<p class="caption" style="margin:0 0 10px">${esc(t('hd_meta', HD.updated_at.slice(0, 10), HD.updated_by || '?'))}</p>` : ''}
    <div data-hd-body>${hdTableHtml(plats)}</div>
    ${HD_EDIT ? '' : hhHtml(plats)}
  </div>`;
}
// --- History of the table above: harman_history.json, written by scripts/harman_history.py.
// Tickets that are Done / hidden right now come from the live rows; the ones that no longer
// block anything are only in the file.
const HH = Object.assign({ since: '', last: '', rows: {}, notes: {}, before: [], edits: [], log: [] }, RAW.harman_history || {});
function hhLink(k) { return /^[A-Z0-9]+-\d+$/.test(k) ? `<a href="${esc(ticketUrl(k))}" target="_blank" rel="noopener">${esc(k)}</a>` : esc(k); }
function hhStatus(k, fallback) { return ((RAW.nr1lb || {})[k] || ptTicket(k) || {}).s || (ptTicket(k) || {}).status || fallback || ''; }
function hhLeftRows(plats) {
  const live = hdRows(plats), out = new Map();
  live.filter(r => r.done || r.hide).forEach(r => {
    const k = r.jira || r.key, h = HH.rows[k] || {}, state = r.done ? 'done' : 'hidden';
    // An open ticket that blocks the same bug of ours is where the work goes on.
    const nx = r.done ? live.filter(x => !x.done && !x.hide && [...x.md].some(b => r.md.has(b))).map(x => x.jira) : [];
    const hid = HH.edits.filter(e => e.ch.some(c => c[0] === k && c[1] === 'hide' && c[3]));
    out.set(k, { k, state, item: r.item, priority: r.priority, target: r.target, impact: r.impact, status: r.status, bugs: [...r.md],
      left: state === 'done' ? (((RAW.nr1lb || {})[k] || {}).res || h.left || '') : ((hid.length ? hid[hid.length - 1].t.slice(0, 10) : '') || h.left || ''),
      next: nx.length ? nx : (h.next || []) });
  });
  const shown = new Set(live.map(r => r.jira || r.key));
  Object.entries(HH.rows).forEach(([k, h]) => {
    if (!shown.has(k)) out.set(k, Object.assign({ next: [] }, h, { k, state: h.state === 'on' ? 'gone' : h.state, status: hhStatus(k, h.status) }));
  });
  // Hand-filled tickets that no failing case points at any more: only harman_deps.json has them.
  Object.entries(HD.items || {}).forEach(([k, m]) => {
    if (shown.has(k) || (out.has(k) && !m.hide) || !(m.hide || m.target || m.impact)) return;
    const hid = HH.edits.filter(e => e.ch.some(c => c[0] === k && c[1] === 'hide' && c[3]));
    const was = out.get(k) || {};
    if (was.state === 'done') return;
    out.set(k, { k, state: m.hide ? 'hidden' : 'gone', item: m.item, priority: m.priority, target: m.target, impact: m.impact, status: hhStatus(k),
      bugs: was.bugs || [], next: was.next || [], left: m.hide && hid.length ? hid[hid.length - 1].t.slice(0, 10) : was.left || '' });
  });
  return [...out.values()].sort((a, b) => (b.left || '').localeCompare(a.left || '') || a.k.localeCompare(b.k));
}
function hhLogRows() {
  const val = (f, v) => f === 'hide' || f === 'keep' ? t(v ? 'hh_yes' : 'hh_no') : f === 'owner' ? (v ? t('hd_own_' + v) : t('hh_auto')) : (v || t('hh_empty'));
  const fld = f => ({ cat: t('hd_th_cat'), item: t('hd_th_item'), jira: 'Jira', owner: t('hd_th_owner'), priority: t('hd_th_prio'), target: t('hd_th_target'),
    impact: t('hd_th_impact'), hide: t('hd_th_hide'), keep: t('hd_keep'), cpCases: t('hd_cases_ph', 'CP'), aaCases: t('hd_cases_ph', 'AA') })[f] || f;
  const cs = v => `CP ${v[0]} / AA ${v[1]}`;
  const ab = (a, b) => `<span class="hh-old">${esc(a)}</span> → ${esc(b)}`;
  const out = [];
  HH.edits.forEach(e => {
    if (e.add.length) out.push({ d: e.t, ks: e.add, by: e.by, h: esc(t('hh_ev_add')) });
    if (e.del.length) out.push({ d: e.t, ks: e.del, by: e.by, h: esc(t('hh_ev_del')) });
    e.ch.forEach(c => out.push({ d: e.t, ks: [c[0]], by: e.by, h: `<b>${esc(fld(c[1]))}</b>: ${ab(val(c[1], c[2]), val(c[1], c[3]))}` }));
  });
  HH.log.forEach(x => {
    const h = x.f === 'status' ? `<b>${esc(t('hh_ev_status'))}</b>: ${ab(x.a, x.b)}`
      : x.f === 'owner' ? `<b>${esc(t('hd_th_owner'))}</b>: ${ab(val('owner', x.a), val('owner', x.b))}`
      : x.f === 'cases' ? `<b>${esc(t('hd_th_cases'))}</b>: ${ab(cs(x.a), cs(x.b))}`
      : esc(t('hh_ev_' + x.f)) + (x.b && x.f !== 'done' ? ` (${esc(x.b)})` : '');
    out.push({ d: x.d, ks: [x.k], by: '', h });
  });
  return out.map((x, i) => [x, i]).sort((a, b) => b[0].d.localeCompare(a[0].d) || b[1] - a[1]).map(x => x[0]);
}
function hhHtml(plats) {
  const left = hhLeftRows(plats), log = hhLogRows();
  if (!left.length && !log.length && !HH.before.length) return '';
  const zh = LANG === 'zh';
  const nextHtml = r => {
    const note = HH.notes[r.k] || {}, ks = [...new Set([...(r.next || []), ...(note.next || [])])];
    return ks.map(k => { const s = hhStatus(k); return `<div>${hhLink(k)}${s ? ` <small>${esc(s)}</small>` : ''}</div>`; }).join('')
      + (r.next && r.next.length ? `<div class="team">${esc(t('hh_same_bug', (r.bugs || []).join(', ')))}</div>` : '') || '—';
  };
  const rowsHtml = left.map(r => {
    const n = HH.notes[r.k] || {};
    const rec = [r.priority, r.target && `${t('hd_th_target')} ${r.target}`].filter(Boolean).join(' · ');
    return `<tr><td>${hhLink(r.k)}<div class="team">${esc(r.status || '')}</div></td><td class="item">${esc(r.item || '')}</td>
      <td class="imp">${rec ? `<div class="st">${esc(rec)}</div>` : ''}${hdImpactLines({ impact: r.impact }).map(l => `<div class="${l.cls}">${esc(l.t)}</div>`).join('') || (rec ? '' : `<div class="st">${esc(t('hh_no_rec'))}</div>`)}</td>
      <td><b class="hh-st ${esc(r.state)}">${esc(t('hh_st_' + r.state))}</b>${r.left ? ` ${esc(r.left)}` : ''}${n.zh ? `<div>${esc(zh ? n.zh : n.en)}</div>` : ''}</td>
      <td>${nextHtml(r)}</td></tr>`;
  }).join('');
  const table = (heads, body) => `<div class="table-wrap"><table class="hd-table"><thead><tr>${heads.map(h => `<th>${esc(h)}</th>`).join('')}</tr></thead><tbody>${body}</tbody></table></div>`;
  return `<div class="hh">
    <div class="pta-head">${esc(t('hh_heading'))}</div>
    <p class="caption" style="margin:0 0 8px">${esc(HH.since ? t('hh_caption', HH.since, HH.last) : t('hh_caption_new'))}</p>
    ${left.length ? `<div class="hd-grp">${esc(t('hh_left', left.length))}</div>` + table([t('hd_th_jira'), t('hd_th_item'), t('hh_th_rec'), t('hh_th_why'), t('hh_th_next')], rowsHtml) : ''}
    ${log.length ? `<details><summary>${esc(t('hh_log', log.length))}</summary>` + table([t('hh_th_when'), t('hd_th_jira'), t('hh_th_what')],
      log.map(x => `<tr><td style="white-space:nowrap">${esc(x.d)}${x.by ? `<div class="team">${esc(x.by)}</div>` : ''}</td><td>${x.ks.map(hhLink).join('<br>')}</td><td class="hh-what">${x.h}</td></tr>`).join('')) + '</details>' : ''}
    ${HH.before.length ? `<details><summary>${esc(t('hh_before', HH.before.length))}</summary><p class="caption">${esc(t('hh_before_note'))}</p>` + table([t('hd_th_jira'), t('hd_th_item'), t('hh_th_bug'), t('hh_th_closed')],
      HH.before.map(x => `<tr><td>${hhLink(x.k)}<div class="team">${esc(hhStatus(x.k, 'Done'))}</div></td><td class="item">${esc(x.t)}</td><td>${x.bugs.map(hhLink).join('<br>')}</td><td style="white-space:nowrap">${esc(x.d)}</td></tr>`).join('')) + '</details>' : ''}
  </div>`;
}
// Reads the edit-mode inputs back into HD (items for auto rows, extra for added rows).
function hdCollect(root) {
  const items = Object.assign({}, HD.items), extra = [];
  root.querySelectorAll('[data-hd-row]').forEach(tr => {
    const key = tr.dataset.hdRow;
    const v = k => { const el = tr.querySelector(`[data-hd-k="${k}"]`); return !el ? undefined : el.type === 'checkbox' ? el.checked : el.value.trim(); };
    const rec = { cat: v('cat'), item: v('item'), priority: v('priority'), target: v('target'), impact: (tr.querySelector('[data-hd-k="impact"]') || {}).value || '', hide: v('hide'), owner: v('owner') || '' };
    if (v('keep')) rec.keep = true;
    if (key.startsWith('x:')) extra.push(Object.assign({ id: key.slice(2), jira: v('jira'), cpCases: v('cpCases') || '', aaCases: v('aaCases') || '' }, rec));
    else items[key] = rec;
  });
  return { items, extra };
}
async function hdFetchFresh() {
  let token = null;
  try { token = localStorage.getItem('cpaaDashboardGhToken'); } catch (e) { /* no storage */ }
  try {
    if (token) {
      const resp = await fetch(`https://api.github.com/repos/${GITHUB_REPO}/contents/${GITHUB_HD_PATH}?ref=main&t=${Date.now()}`,
        { headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' }, cache: 'no-store' });
      if (resp.ok) { const meta = await resp.json(); return JSON.parse(decodeURIComponent(escape(atob((meta.content || '').replace(/\n/g, ''))))); }
    }
    const resp = await fetch(`https://raw.githubusercontent.com/${GITHUB_REPO}/main/${GITHUB_HD_PATH}?t=${Date.now()}`, { cache: 'no-store' });
    return resp.ok ? resp.json() : null;
  } catch (e) { return null; }
}
async function hdCommit(next) {
  const token = getGithubToken(false);
  if (!token) return false;
  const apiBase = `https://api.github.com/repos/${GITHUB_REPO}/contents/${GITHUB_HD_PATH}`;
  const hdr = { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' };
  try {
    for (let attempt = 0; attempt < 2; attempt++) {
      const g = await fetch(apiBase + '?ref=main&t=' + Date.now(), { headers: hdr, cache: 'no-store' });
      let sha, remote = {};
      if (g.ok) { const meta = await g.json(); sha = meta.sha; try { remote = JSON.parse(decodeURIComponent(escape(atob((meta.content || '').replace(/\n/g, ''))))); } catch (e) { remote = {}; } }
      else if (g.status !== 404) throw new Error(ghErr('GET', g.status));
      const payload = { updated_at: new Date().toISOString(), updated_by: traceUserName(false) || t('notes_meta_unknown'),
                        items: Object.assign({}, remote.items || {}, next.items), extra: next.extra };
      const b64 = btoa(unescape(encodeURIComponent(JSON.stringify(payload, null, 2))));
      const put = await fetch(apiBase, { method: 'PUT', headers: Object.assign({ 'Content-Type': 'application/json' }, hdr),
        body: JSON.stringify({ message: 'Update Harman dependency list via dashboard', content: b64, sha, branch: 'main' }) });
      if (put.status === 409 && attempt === 0) continue;
      if (!put.ok) throw new Error(ghErr('PUT', put.status, (await put.text()).slice(0, 200)));
      Object.assign(HD, payload);
      return true;
    }
    return false;
  } catch (err) { alert(t('hd_save_error', String((err && err.message) || err))); return false; }
}
// --- .pptx in the MD format ---
const PX = n => Math.round(n * 914400);   // inches -> EMU
function pxEsc(v) { return xlEsc(v == null ? '' : v); }
function pxRun(text, o) {
  o = o || {};
  const fill = `<a:solidFill><a:srgbClr val="${o.color || '1F2937'}"/></a:solidFill>`;
  return `<a:r><a:rPr lang="en-US" altLang="zh-TW" sz="${Math.round((o.size || 11) * 100)}"${o.bold ? ' b="1"' : ''} dirty="0">${fill}<a:latin typeface="Arial"/><a:ea typeface="Microsoft JhengHei"/>${o.link ? `<a:hlinkClick r:id="${o.link}"/>` : ''}</a:rPr><a:t>${pxEsc(text)}</a:t></a:r>`;
}
function pxCell(paras, o) {
  o = o || {};
  const ln = s2 => `<a:${s2} w="6350"><a:solidFill><a:srgbClr val="BFBFBF"/></a:solidFill></a:${s2}>`;
  const ps = (paras.length ? paras : [['']]).map(runs => `<a:p><a:pPr algn="${o.align || 'l'}"/>${runs.map(x => typeof x === 'string' ? pxRun(x, o.run) : pxRun(x.t, Object.assign({}, o.run, x))).join('')}<a:endParaRPr lang="en-US" sz="${Math.round(((o.run && o.run.size) || 11) * 100)}" dirty="0"/></a:p>`).join('');
  const attrs = (o.rowSpan ? ` rowSpan="${o.rowSpan}"` : '') + (o.vMerge ? ' vMerge="1"' : '');
  return `<a:tc${attrs}><a:txBody><a:bodyPr/><a:lstStyle/>${ps}</a:txBody><a:tcPr marL="68580" marR="68580" marT="34290" marB="34290" anchor="${o.anchor || 'ctr'}">${ln('lnL')}${ln('lnR')}${ln('lnT')}${ln('lnB')}<a:solidFill><a:srgbClr val="${o.fill || 'FFFFFF'}"/></a:solidFill></a:tcPr></a:tc>`;
}
function hdSlideXml(tpl, title, sub, rows, plats, links) {
  const widths = [1.2, 2.35, 1.15, 0.85, 0.85, 1.0, 1.1, 3.9];
  const heads = [t('hd_th_cat'), t('hd_th_item'), t('hd_th_jira'), t('hd_th_owner'), t('hd_th_prio'), t('hd_th_target'), t('hd_th_cases'), t('hd_th_impact')];
  const plat = ['CP', 'AA'].filter(p => plats[p]);
  let trs = `<a:tr h="${PX(0.36)}">${heads.map(h => pxCell([[h]], { fill: '0D2A6B', run: { color: 'FFFFFF', bold: true, size: 12 } })).join('')}</a:tr>`;
  rows.forEach((r, i) => {
    const first = i === 0 || rows[i - 1].cat !== r.cat;
    const nxt = rows.slice(i).findIndex(x => x.cat !== r.cat);
    const span = first ? (nxt < 0 ? rows.length - i : nxt) : 0;
    const cat = first ? pxCell([[{ t: r.cat, bold: true, color: '0D2A6B' }]], { fill: 'E4ECF7', rowSpan: span > 1 ? span : 0, anchor: 't' })
                      : pxCell([['']], { fill: 'E4ECF7', vMerge: true });
    let jira;
    if (!r.jira) jira = [['NA']];
    else {
      const id = 'rIdH' + (links.length + 1); links.push({ id, url: ticketUrl(r.jira) });
      jira = r.tag ? [[{ t: 'NA', color: '1F2937' }], [{ t: r.jira, color: '0563C1', link: id, size: 9.5 }]] : [[{ t: r.jira, color: '0563C1', link: id }]];
    }
    const imp = hdImpactLines(r).map(l => [{ t: l.t, color: l.cls === 'em' ? 'E00000' : l.cls === 'st' ? '595959' : '1F2937', bold: l.cls === 'em', size: 10.5 }]);
    const casesP = [plat.map(p => ({ t: `${p} ${r[p].size}`, color: r[p].size ? 'C00000' : '595959', bold: !!r[p].size })).reduce((acc, x, k) => acc.concat(k ? [{ t: ' / ', color: '595959' }, x] : [x]), [])];
    const own = pxCell([[{ t: t('hd_own_' + r.owner), bold: true, color: r.owner === 'M' ? '1F4E9E' : 'C00000' }]].concat(r.owner === 'M' && r.team ? [[{ t: r.team, size: 9, color: '595959' }]] : []));
    trs += `<a:tr h="${PX(0.5)}">${cat}${pxCell([[{ t: r.item, bold: true }]])}${pxCell(jira)}${own}${pxCell([[{ t: r.priority || '', bold: true, color: r.priority === 'Highest' ? 'E00000' : '1F2937' }]])}${pxCell([[{ t: r.target || '', bold: true, color: /tbd/i.test(r.target) ? 'E00000' : '0D2A6B' }]])}${pxCell(casesP, { align: 'ctr' })}${pxCell(imp, { anchor: 't' })}</a:tr>`;
  });
  const tbl = `<p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="3" name="Harman dependency table"/><p:cNvGraphicFramePr><a:graphicFrameLocks noGrp="1"/></p:cNvGraphicFramePr><p:nvPr/></p:nvGraphicFramePr><p:xfrm><a:off x="${PX(0.45)}" y="${PX(1.35)}"/><a:ext cx="${PX(widths.reduce((a, b) => a + b, 0))}" cy="${PX(0.36 + 0.5 * rows.length)}"/></p:xfrm><a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/table"><a:tbl><a:tblPr firstRow="1"/><a:tblGrid>${widths.map(w => `<a:gridCol w="${PX(w)}"/>`).join('')}</a:tblGrid>${trs}</a:tbl></a:graphicData></a:graphic></p:graphicFrame>`;
  const subBox = `<p:sp><p:nvSpPr><p:cNvPr id="4" name="Subtitle"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="${PX(0.6)}" y="${PX(0.98)}"/><a:ext cx="${PX(11.5)}" cy="${PX(0.3)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr><p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0"/><a:lstStyle/><a:p>${pxRun(sub, { size: 11, color: 'D9E2F3' })}</a:p></p:txBody></p:sp>`;
  return tpl.replace('<a:t>__TITLE__</a:t>', `<a:t>${pxEsc(title)}</a:t>`).replace('</p:spTree>', subBox + tbl + '</p:spTree>');
}
function hdPptx(plats) {
  const T = RAW.md_pptx;
  if (!T) { alert('templates/md_slide_template.pptx missing'); return; }
  const rows = hdRows(plats).filter(r => !r.hide && !r.done);
  // Fill each slide by estimated row height (~5.2" between the title and the footer band).
  const lines = (txt, perLine) => String(txt || '').split('\n').reduce((n, x) => n + Math.max(1, Math.ceil(x.length / perLine)), 0);
  const rowH = r => 0.18 + 0.135 * Math.max(2, lines(r.item, 24), hdImpactLines(r).reduce((n, l) => n + lines(l.t, 62), 0));
  // One run of slides per action owner (Harman first, then MD), each paginated by height.
  const pages = [];
  ['H', 'M'].forEach(o => {
    const g = rows.filter(r => r.owner === o);
    if (!g.length) return;
    const start = pages.length;
    let cur = [], h = 0.36;
    g.forEach(r => {
      const rh = rowH(r);
      if (cur.length && h + rh > 5.0) { pages.push({ o, rows: cur }); cur = []; h = 0.36; }
      cur.push(r); h += rh;
    });
    if (cur.length) pages.push({ o, rows: cur });
    const n = pages.length - start;
    pages.slice(start).forEach((pg, i) => { pg.idx = i + 1; pg.of = n; });
  });
  if (!pages.length) pages.push({ o: 'H', rows: [], idx: 1, of: 1 });
  const files = {};
  Object.entries(T).forEach(([n, v]) => { files[n] = v.t !== undefined ? v.t : Uint8Array.from(atob(v.b), ch => ch.charCodeAt(0)); });
  const slideName = Object.keys(files).find(n => /^ppt\/slides\/slide\d+\.xml$/.test(n));
  const tplSlide = files[slideName], tplRels = files[slideName.replace('slides/', 'slides/_rels/') + '.rels'];
  delete files[slideName]; delete files[slideName.replace('slides/', 'slides/_rels/') + '.rels'];
  const date = ptgToday();
  const src = ['CP', 'AA'].filter(p => plats[p]).map(p => `Pretest ${p} Round ${plats[p].round || '?'}`).join(', ');
  let ct = files['[Content_Types].xml'].replace(/<Override PartName="\/ppt\/slides\/slide\d+\.xml"[^>]*\/>/g, '');
  let prels = files['ppt/_rels/presentation.xml.rels'].replace(/<Relationship [^>]*\/relationships\/slide"[^>]*\/>/g, '');
  let ids = '';
  pages.forEach((pg, i) => {
    const links = [];
    const title = t('hd_slide_' + pg.o);
    const sub = t('hd_slide_sub', date, src) + (pg.of > 1 ? ` · ${pg.idx}/${pg.of}` : '') + (pg.o === 'M' ? ' · ' + t('hd_slide_pm') : '');
    files[`ppt/slides/slide${i + 1}.xml`] = hdSlideXml(tplSlide, title, sub, pg.rows, plats, links);
    files[`ppt/slides/_rels/slide${i + 1}.xml.rels`] = tplRels.replace('</Relationships>',
      links.map(l => `<Relationship Id="${l.id}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink" Target="${pxEsc(l.url)}" TargetMode="External"/>`).join('') + '</Relationships>');
    ct = ct.replace('</Types>', `<Override PartName="/ppt/slides/slide${i + 1}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/></Types>`);
    prels = prels.replace('</Relationships>', `<Relationship Id="rIdS${i + 1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide${i + 1}.xml"/></Relationships>`);
    ids += `<p:sldId id="${256 + i}" r:id="rIdS${i + 1}"/>`;
  });
  files['[Content_Types].xml'] = ct;
  files['ppt/_rels/presentation.xml.rels'] = prels;
  files['ppt/presentation.xml'] = files['ppt/presentation.xml'].replace(/<p:sldIdLst>[\s\S]*?<\/p:sldIdLst>/, `<p:sldIdLst>${ids}</p:sldIdLst>`);
  const order = ['[Content_Types].xml'].concat(Object.keys(files).filter(n => n !== '[Content_Types].xml'));
  const blob = zipStore(order.map(n => ({ name: n, data: files[n] })), 'application/vnd.openxmlformats-officedocument.presentationml.presentation');
  dlBlob(blob, `Harman_Dependency_${date.replace(/-/g, '')}.pptx`);
}
function hdWire(panel, plats, gotoAnalysis) {
  const root = panel.querySelector('[data-hd]');
  if (!root) return;
  const redraw = () => { const host = root.parentElement; host.innerHTML = hdViewHtml(plats); hdWire(panel, plats, gotoAnalysis); };
  root.addEventListener('click', async e => {
    if (e.target.closest('a')) return;
    const go = e.target.closest('[data-hd-go]');
    if (go) { gotoAnalysis(go.dataset.hdGo, ptaF({ lb: go.dataset.hdLb })); return; }
    const del = e.target.closest('[data-hd-del]');
    if (del) {
      const cur = hdCollect(root); HD.items = cur.items; HD.extra = cur.extra.filter(x => x.id !== del.dataset.hdDel); redraw(); return;
    }
    const b = e.target.closest('[data-hd-act]');
    if (!b) return;
    const act = b.dataset.hdAct;
    if (act === 'edit') { HD_EDIT = true; redraw(); }
    else if (act === 'cancel') { HD_EDIT = false; const fresh = await hdFetchFresh(); if (fresh) Object.assign(HD, fresh); redraw(); }
    else if (act === 'add') { const cur = hdCollect(root); HD.items = cur.items; HD.extra = cur.extra.concat([{ id: 'n' + Date.now().toString(36), cat: 'CPAA Pretest', jira: '', item: '' }]); redraw(); }
    else if (act === 'save') {
      const st = root.querySelector('[data-hd-state]'); st.textContent = t('hd_saving'); b.disabled = true;
      const ok = await hdCommit(hdCollect(root));
      b.disabled = false;
      if (ok) { HD_EDIT = false; redraw(); const st2 = panel.querySelector('[data-hd-state]'); if (st2) st2.textContent = t('hd_saved'); }
      else st.textContent = '';
    } else if (act === 'dl') hdPptx(plats);
  });
}

// --- Flextech dependency (5th view) ----------------------------------------------------
// Open tickets tied to the Flextech certification benches: any bug whose risk tag mentions
// Flextech, plus keys added by hand in flextech_deps.json (minus ones removed there).
// Each row carries a description and an always-editable note; Save commits the file.
const GITHUB_FX_PATH = 'flextech_deps.json';
const FX = Object.assign({ updated_at: null, updated_by: null, keys: [], removed: [], items: {} }, RAW.flextech_deps || {});
const FX_DONE_RE = /^(done|closed|resolved|fixed|released|verified|non-issue|cancel+ed|rejected|won't fix|duplicate)$/i;
function fxKeys() {
  const tagged = Object.keys(BUG_RISKS.risks || {}).filter(k => /flex/i.test(bugRiskLabel(k)));
  const removed = new Set(FX.removed || []);
  return [...new Set([...tagged, ...(FX.keys || [])])].filter(k => !removed.has(k));
}
function fxCaseMap(plats) {
  const m = new Map();
  ['CP', 'AA'].forEach(pid => (plats[pid] ? plats[pid].cases : []).forEach(c => {
    if (c.res !== 'Fail' && c.res !== 'Block') return;
    (c.bugs || []).forEach(k => {
      if (!m.has(k)) m.set(k, { CP: 0, AA: 0 });
      m.get(k)[pid]++;
    });
  }));
  return m;
}
function fxRows(plats) {
  const cases = fxCaseMap(plats);
  let done = 0;
  const rows = fxKeys().map(k => {
    const tk = ptTicket(k);
    const st = tk ? String(tk.status || '') : '';
    const isDone = tk && (tk.done || FX_DONE_RE.test(st.trim()));
    if (isDone) { done++; return null; }
    return { k, tk, st, tag: /flex/i.test(bugRiskLabel(k)), cases: cases.get(k) || { CP: 0, AA: 0 }, it: FX.items[k] || {} };
  }).filter(Boolean).sort((a, b) => (b.cases.CP + b.cases.AA) - (a.cases.CP + a.cases.AA) || a.k.localeCompare(b.k));
  return { rows, done };
}
function fxViewHtml(plats) {
  const { rows, done } = fxRows(plats);
  const plat = ['CP', 'AA'].filter(p => plats[p]);
  const body = rows.map(r => `<tr data-fx-row="${esc(r.k)}">
      <td><a href="${esc(ticketUrl(r.k))}" target="_blank" rel="noopener">${esc(r.k)}</a>${r.tag ? `<div class="tag">${esc(t('fx_by_tag'))}: ${esc(bugRiskLabel(r.k))}</div>` : ''}</td>
      <td>${esc(r.tk ? r.tk.summary : t('fx_unknown'))}</td>
      <td style="white-space:nowrap">${esc(r.st || '—')}</td>
      <td>${esc(r.tk ? (r.tk.assignee || '') : '')}</td>
      <td class="cases">${(r.cases.CP + r.cases.AA) ? plat.map(p => r.cases[p] ? `<span data-fx-go="${p}" data-fx-k="${esc(r.k)}">${p} ${r.cases[p]}</span>` : `${p} 0`).join(' / ') : '—'}</td>
      <td>${esc(r.it.desc || '')}</td>
      <td><textarea data-fx-note placeholder="${esc(t('fx_note_ph'))}">${esc(r.it.note || '')}</textarea>
        ${r.tag ? '' : `<button type="button" class="btn small" data-fx-remove="${esc(r.k)}" style="margin-top:4px">${esc(t('fx_remove'))}</button>`}</td>
    </tr>`).join('');
  return `<div class="hd" data-fx>
    <div class="pta-head" style="justify-content:space-between">
      <span>${esc(t('fx_heading'))}</span>
      <span class="hd-bar">
        <input type="text" data-fx-addkey placeholder="${esc(t('fx_add_ph'))}" style="width:120px">
        <button type="button" class="btn small" data-fx-act="add">${esc(t('fx_add'))}</button>
        <button type="button" class="btn small primary" data-fx-act="save">${esc(t('fx_save'))}</button>
        <span class="save-state" data-fx-state></span>
      </span>
    </div>
    <p class="caption" style="margin:0 0 4px">${esc(t('fx_caption'))}</p>
    ${FX.updated_at ? `<p class="caption" style="margin:0 0 10px">${esc(t('fx_meta', FX.updated_at.slice(0, 10), FX.updated_by || '?'))}</p>` : ''}
    ${rows.length ? `<div class="table-wrap"><table class="fx-table"><thead><tr>
        <th>${esc(t('fx_th_key'))}</th><th>${esc(t('fx_th_sum'))}</th><th>${esc(t('fx_th_status'))}</th><th>${esc(t('fx_th_who'))}</th>
        <th>${esc(t('fx_th_cases'))}</th><th>${esc(t('fx_th_desc'))}</th><th>${esc(t('fx_th_note'))}</th></tr></thead><tbody>${body}</tbody></table></div>`
      : `<p class="caption">${esc(t('fx_none'))}</p>`}
    ${done ? `<p class="caption" style="margin:6px 0 0">${esc(t('fx_done_hidden', done))}</p>` : ''}
  </div>`;
}
async function fxFetchFresh() {
  let token = null;
  try { token = localStorage.getItem('cpaaDashboardGhToken'); } catch (e) { /* no storage */ }
  try {
    if (token) {
      const resp = await fetch(`https://api.github.com/repos/${GITHUB_REPO}/contents/${GITHUB_FX_PATH}?ref=main&t=${Date.now()}`,
        { headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' }, cache: 'no-store' });
      if (resp.ok) { const meta = await resp.json(); return JSON.parse(decodeURIComponent(escape(atob((meta.content || '').replace(/\n/g, ''))))); }
    }
    const resp = await fetch(`https://raw.githubusercontent.com/${GITHUB_REPO}/main/${GITHUB_FX_PATH}?t=${Date.now()}`, { cache: 'no-store' });
    return resp.ok ? resp.json() : null;
  } catch (e) { return null; }
}
// apply(remoteState) edits a copy of the file as it stands on GitHub; one retry on 409.
async function fxCommit(apply) {
  const token = getGithubToken(false);
  if (!token) return false;
  const apiBase = `https://api.github.com/repos/${GITHUB_REPO}/contents/${GITHUB_FX_PATH}`;
  const hdr = { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' };
  try {
    for (let attempt = 0; attempt < 2; attempt++) {
      const g = await fetch(apiBase + '?ref=main&t=' + Date.now(), { headers: hdr, cache: 'no-store' });
      let sha, remote = {};
      if (g.ok) { const meta = await g.json(); sha = meta.sha; try { remote = JSON.parse(decodeURIComponent(escape(atob((meta.content || '').replace(/\n/g, ''))))); } catch (e) { remote = {}; } }
      else if (g.status !== 404) throw new Error(ghErr('GET', g.status));
      const state = { keys: [...(remote.keys || FX.keys || [])], removed: [...(remote.removed || FX.removed || [])],
                      items: JSON.parse(JSON.stringify(remote.items || FX.items || {})) };
      apply(state);
      const payload = { updated_at: new Date().toISOString(), updated_by: traceUserName(false) || t('notes_meta_unknown'), ...state };
      const b64 = btoa(unescape(encodeURIComponent(JSON.stringify(payload, null, 2))));
      const put = await fetch(apiBase, { method: 'PUT', headers: Object.assign({ 'Content-Type': 'application/json' }, hdr),
        body: JSON.stringify({ message: 'Update Flextech dependency list via dashboard', content: b64, sha, branch: 'main' }) });
      if (put.status === 409 && attempt === 0) continue;
      if (!put.ok) throw new Error(ghErr('PUT', put.status, (await put.text()).slice(0, 200)));
      Object.assign(FX, payload);
      return true;
    }
    return false;
  } catch (err) { alert(t('hd_save_error', String((err && err.message) || err))); return false; }
}
function fxWire(panel, plats, gotoAnalysis) {
  const root = panel.querySelector('[data-fx]');
  if (!root) return;
  const redraw = () => { root.parentElement.innerHTML = fxViewHtml(plats); fxWire(panel, plats, gotoAnalysis); };
  const dirty = () => [...root.querySelectorAll('[data-fx-row]')].filter(tr => {
    const ta = tr.querySelector('[data-fx-note]');
    return ta.value !== ((FX.items[tr.dataset.fxRow] || {}).note || '');
  });
  const state = root.querySelector('[data-fx-state]');
  root.addEventListener('input', e => {
    if (!e.target.matches('[data-fx-note]')) return;
    const tr = e.target.closest('[data-fx-row]');
    e.target.classList.toggle('dirty', e.target.value !== ((FX.items[tr.dataset.fxRow] || {}).note || ''));
    const n = dirty().length; state.textContent = n ? t('fx_unsaved', n) : '';
  });
  root.addEventListener('click', async e => {
    if (e.target.closest('a')) return;
    const go = e.target.closest('[data-fx-go]');
    if (go) { gotoAnalysis(go.dataset.fxGo, ptaF({ bug: go.dataset.fxK })); return; }
    const rm = e.target.closest('[data-fx-remove]');
    const act = e.target.closest('[data-fx-act]');
    if (!rm && !act) return;
    let apply = null;
    if (rm) { const k = rm.dataset.fxRemove; apply = st => { st.keys = st.keys.filter(x => x !== k); if (!st.removed.includes(k)) st.removed.push(k); }; }
    else if (act.dataset.fxAct === 'add') {
      const k = (root.querySelector('[data-fx-addkey]').value || '').trim().toUpperCase();
      if (!/^[A-Z][A-Z0-9]+-\d+$/.test(k)) return;
      apply = st => { if (!st.keys.includes(k)) st.keys.push(k); st.removed = st.removed.filter(x => x !== k); };
    }
    // Every save also carries the notes typed so far, so nothing typed is lost on a redraw.
    const notes = dirty().map(tr => [tr.dataset.fxRow, tr.querySelector('[data-fx-note]').value]);
    const full = st => { notes.forEach(([k, v]) => { st.items[k] = Object.assign({}, st.items[k], { note: v }); }); if (apply) apply(st); };
    state.textContent = t('hd_saving');
    const ok = await fxCommit(full);
    if (ok) { redraw(); const s2 = panel.querySelector('[data-fx-state]'); if (s2) s2.textContent = t('hd_saved'); }
    else state.textContent = '';
  });
}

function ptaTabsHtml(order) {
  let v = 'overview';
  try { v = localStorage.getItem('cpaaPtView') || 'overview'; } catch (e) { /* no storage */ }
  if (v !== 'overview' && v !== 'HD' && v !== 'FX' && !order.includes(v)) v = 'overview';
  return { v, html: `<div class="chips pta-tabs" data-pta-tabs>
    <button type="button" class="chip${v === 'overview' ? ' active' : ''}" data-pta-view="overview">${esc(t('pta_tab_overview'))}</button>
    ${order.map(k => `<button type="button" class="chip${v === k ? ' active' : ''}" data-pta-view="${k}">${esc(t('pta_tab', k))}</button>`).join('')}
    <button type="button" class="chip${v === 'HD' ? ' active' : ''}" data-pta-view="HD">${esc(t('hd_tab'))}</button>
    <button type="button" class="chip${v === 'FX' ? ' active' : ''}" data-pta-view="FX">${esc(t('fx_tab'))}</button>
  </div>` };
}
function ptaWire(panel, plats, order) {
  const tabs = panel.querySelector('[data-pta-tabs]');
  if (!tabs) return;
  const show = v => {
    panel.querySelectorAll('[data-pta-pane]').forEach(el => { el.hidden = el.dataset.ptaPane !== v; });
    tabs.querySelectorAll('[data-pta-view]').forEach(b => b.classList.toggle('active', b.dataset.ptaView === v));
    try { localStorage.setItem('cpaaPtView', v); } catch (e) { /* no storage */ }
  };
  tabs.addEventListener('click', e => { const b = e.target.closest('[data-pta-view]'); if (b) show(b.dataset.ptaView); });
  const gotoAnalysis = (pid, filter) => {
    const root = panel.querySelector(`[data-pta="${pid}"]`);
    if (!root) return;
    show(pid);
    PTA_FILTER[pid] = filter || '';
    root.querySelector('[data-pta-list-body]').innerHTML = ptaListHtml(ptaAnalyze(plats[pid]), pid);
    root.querySelector('[data-pta-list]').scrollIntoView({ behavior: 'smooth', block: 'start' });
  };
  hdWire(panel, plats, gotoAnalysis);
  fxWire(panel, plats, gotoAnalysis);
  fxFetchFresh().then(fresh => {
    if (!fresh) return;
    if (FX.updated_at && fresh.updated_at && new Date(fresh.updated_at) <= new Date(FX.updated_at)) return;
    const host = panel.querySelector('[data-pta-pane="FX"]');
    if (host && host.querySelector('textarea.dirty')) return;   // don't throw away typing
    Object.assign(FX, fresh);
    if (host) { host.innerHTML = fxViewHtml(plats); fxWire(panel, plats, gotoAnalysis); }
  });
  // Pick up edits saved by someone else since this page was built.
  hdFetchFresh().then(fresh => {
    if (!fresh || HD_EDIT) return;
    if (HD.updated_at && fresh.updated_at && new Date(fresh.updated_at) <= new Date(HD.updated_at)) return;
    Object.assign(HD, fresh);
    const host = panel.querySelector('[data-pta-pane="HD"]');
    if (host) { host.innerHTML = hdViewHtml(plats); hdWire(panel, plats, gotoAnalysis); }
  });
  order.forEach(pid => {
    const root = panel.querySelector(`[data-pta="${pid}"]`);
    if (!root) return;
    root.addEventListener('click', e => {
      if (e.target.closest('a')) return;
      const el = e.target.closest('[data-pta-f]');
      if (!el || !root.contains(el)) return;
      PTA_FILTER[pid] = el.dataset.ptaF || '';
      root.querySelector('[data-pta-list-body]').innerHTML = ptaListHtml(ptaAnalyze(plats[pid]), pid);
      if (!el.closest('[data-pta-list]')) root.querySelector('[data-pta-list]').scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
    if (PT_PLAN_NOTES[pid]) PT_PLAN_NOTES[pid].mount();
  });
}

function renderPretestPanel() {
  const panel = document.getElementById('panel-Pretest');
  const plats = (PRETEST_CASES && PRETEST_CASES.platforms) || {};
  const order = ['CP', 'AA'].filter(k => plats[k]);
  const misAll = [];
  order.forEach(k => plats[k].cases.forEach(c => {
    const kind = ptMismatchKind(c);
    if (kind) misAll.push(Object.assign({}, c, { plat: k, kind }));
  }));
  const tagColor = { CP: 'var(--series-cp)', AA: 'var(--series-aa)' };
  const ptaTabs = ptaTabsHtml(order);

  const platformBlock = p => {
    const c = p.counts, ex = p.executed;
    const cov = (c['N/A'] || c['Not executed'])
      ? t('pt_cov_part', ex, p.total, c['N/A'] || 0, c['Not executed'] || 0)
      : t('pt_cov_full', p.total);
    // Every tile is a way into the list below it: a number nobody can click is a number
    // you then have to go and find by hand.
    const tile = (label, key, color) => `
      <div class="stat-tile pt-tile stat-tile-clickable" data-pt-jump="${p.id}" data-pt-res="${key}"
           tabindex="0" role="button">
        <div class="label">${esc(t(label))}</div>
        <div class="value" style="color:${color}">${ptPctText(c[key], ex)}<i>${esc(t('pt_of', c[key], ex))}</i></div>
      </div>`;
    const bugs = ptPlatformBugs(p.id);
    const open = bugs.filter(b => b.known && !b.done).length;
    const unknown = bugs.filter(b => !b.known).length;
    const bugTile = `
      <div class="stat-tile pt-tile stat-tile-clickable" data-pt-jump="BUG" data-pt-src="${p.id}"
           tabindex="0" role="button">
        <div class="label">${esc(t('pt_open_bugs'))}</div>
        <div class="value">${open}<i>${esc(t('pt_outof', bugs.length))}</i></div>
        ${unknown ? `<div class="sub">${esc(t('pt_bug_unknown_n', unknown))}</div>` : ''}
      </div>`;
    return `
      <div class="pt-platform">
        <div class="pt-head">
          <span class="pt-tag" style="background:${tagColor[p.id]}">${esc(p.id)}</span>
          <h3>${esc(p.name)}${p.suite ? ' — ' + esc(p.suite) : ''}${p.round ? ' · Round ' + p.round : ''}</h3>
          <span class="pt-cov">${esc(cov)}</span>
        </div>
        <div class="stat-row">
          ${tile('pt_pass_rate', 'Pass', 'var(--good)')}
          ${tile('pt_fail_rate', 'Fail', 'var(--critical)')}
          ${tile('pt_block_rate', 'Block', '#b57c00')}
          ${bugTile}
        </div>
        <div class="pt-split">${ptSplitSegments(c, ex)}</div>
        <div class="pt-legend">
          ${PT_EXECUTED.map(k => `<span><i style="background:${PT_COLOR[k]}"></i>${k} ${c[k] || 0}</span>`).join('')}
        </div>
      </div>`;
  };

  PT_BUGS = null;            // rebuilt per render, so a language switch picks up new text
  const bugs = ptAllBugs();
  // The overall bug status card (summary / bug board) leads the tab: it is what the
  // daily pretest meeting opens on. Upload bar and rates follow it.
  panel.innerHTML = `
    ${PRETEST_TAB_NOTES.cardHtml()}
    <div class="pt-upload-bar">
      <span class="lbl">${esc(t('pt_up_label'))}</span>
      ${Object.keys(PT_UP_SPECS).map(k => `<button type="button" class="btn small" data-pt-up="${k}">${esc(t('pt_up_btn', PT_UP_SPECS[k].label))}</button>`).join('')}
      <button type="button" class="btn small" id="ptUpTokenBtn" title="${esc(t('notes_change_token'))}">🔑</button>
      <span>${esc(t('pt_up_hint'))}</span>
      <input type="file" id="ptUpFile" accept=".xlsx" hidden>
    </div>
    <div class="pt-up-box" id="ptUpBox" hidden></div>
    ${order.length ? ptaTabs.html : ''}
    <div data-pta-pane="overview"${ptaTabs.v !== 'overview' ? ' hidden' : ''}>
    ${order.length ? order.map(k => platformBlock(plats[k])).join('') : ''}
    ${order.length ? `<p class="caption" style="margin:-6px 0 20px">${esc(t('pt_denominator'))}</p>` : ''}
    ${ptcCardHtml(plats, order)}
    </div>
    ${order.map(k => `<div data-pta-pane="${k}"${ptaTabs.v !== k ? ' hidden' : ''}>${ptaViewHtml(plats[k])}</div>`).join('')}
    ${order.length ? `<div data-pta-pane="HD"${ptaTabs.v !== 'HD' ? ' hidden' : ''}>${hdViewHtml(plats)}</div>` : ''}
    ${order.length ? `<div data-pta-pane="FX"${ptaTabs.v !== 'FX' ? ' hidden' : ''}>${fxViewHtml(plats)}</div>` : ''}
    <section class="card pt-trend">
      <h2>${esc(t('pt_trend_heading'))}</h2>
      <div id="ptTrend"></div>
    </section>
    ${order.length ? `
    <section class="card">
      <h2>${esc(t('pt_sections_heading'))}</h2>
      <p class="caption">${esc(t('pt_sections_caption'))}</p>
      <div class="chips" id="ptSecChips">
        ${order.map((k, i) => `<button class="chip${i ? '' : ' active'}" data-pt-sec="${k}">${esc(k)}（${plats[k].sections.length}）</button>`).join('')}
      </div>
      <div class="table-wrap"><table>
        <thead><tr>
          <th>${esc(t('pt_th_section'))}</th><th class="num">${esc(t('pt_th_executed'))}</th>
          <th>${esc(t('pt_th_split'))}</th><th class="num">${esc(t('pt_th_pass'))}</th>
          <th class="num">P</th><th class="num">F</th><th class="num">B</th>
          <th class="num">${esc(t('pt_res_ne'))}</th><th class="num">N/A</th>
        </tr></thead>
        <tbody id="ptSecBody"></tbody>
      </table></div>
    </section>` : `<section class="card"><p class="caption">${esc(t('pt_no_cases'))}</p></section>`}

    <section class="card">
      <div class="pt-head-row">
        <div>
          <h2>${esc(t('pt_lists_heading'))}</h2>
          <p class="caption" id="ptListCaption"></p>
        </div>
        <div class="pt-export">
          <button type="button" class="btn small" id="ptCsvBtn">${esc(t('pt_dl_csv'))}</button>
          <button type="button" class="btn small" id="ptXlsxBtn">${esc(t('pt_dl_xlsx'))}</button>
        </div>
      </div>
      <div class="chips" id="ptListChips">
        ${plats.CP ? `<button class="chip active" data-pt-list="CP" data-pt-total="${plats.CP.total}" data-pt-label="${esc(t('pt_list_cp_name'))}">${esc(t('pt_list_cp', plats.CP.total))}</button>` : ''}
        ${plats.AA ? `<button class="chip${plats.CP ? '' : ' active'}" data-pt-list="AA" data-pt-total="${plats.AA.total}" data-pt-label="${esc(t('pt_list_aa_name'))}">${esc(t('pt_list_aa', plats.AA.total))}</button>` : ''}
        <button class="chip${order.length ? '' : ' active'}" data-pt-list="BUG" data-pt-total="${bugs.length}" data-pt-label="${esc(t('pt_list_bug_name'))}">${esc(t('pt_list_bug', bugs.length))}</button>
        ${order.length ? `<button class="chip" data-pt-list="MIS" data-pt-total="${misAll.length}" data-pt-label="${esc(t('pt_list_mis_name'))}">${esc(t('pt_list_mis', misAll.length))}</button>` : ''}
      </div>
      <div class="filters" id="ptFilters"></div>
      <div class="table-wrap"><table>
        <thead id="ptListHead"></thead>
        <tbody id="ptListBody"></tbody>
      </table></div>
    </section>
  `;

  renderPtTrend();
  ptUploadWire();
  ptaWire(panel, plats, order);

  // ---- section table ----
  if (order.length) {
    let secPlat = order[0];
    const secBody = document.getElementById('ptSecBody');
    const drawSections = () => {
      const p = plats[secPlat];
      secBody.innerHTML = p.sections.map(s => {
        const counts = { Pass: s.Pass || 0, Fail: s.Fail || 0, Block: s.Block || 0 };
        return `<tr class="pt-secrow${s.executed ? '' : ' pt-dim'}" data-pt-sec-row="${esc(s.sec)}">
          <td>${esc(s.sec)}</td>
          <td class="num">${s.executed || '—'}</td>
          <td>${s.executed ? `<span class="pt-bar">${ptSplitSegments(counts, s.executed)}</span>` : ''}</td>
          <td class="num pt-rate">${s.rate === null || s.rate === undefined ? '—' : Math.round(s.rate) + '%'}</td>
          <td class="num">${s.Pass || ''}</td>
          <td class="num" style="color:var(--critical)">${s.Fail || ''}</td>
          <td class="num" style="color:#8a6200">${s.Block || ''}</td>
          <td class="num muted">${s['Not executed'] || ''}</td>
          <td class="num muted">${s['N/A'] || ''}</td>
        </tr>`;
      }).join('');
    };
    secBody.addEventListener('click', e => {
      const row = e.target.closest('[data-pt-sec-row]');
      if (row && panel.ptShow) panel.ptShow(secPlat, { sec: row.dataset.ptSecRow });
    });
    document.getElementById('ptSecChips').addEventListener('click', e => {
      const b = e.target.closest('[data-pt-sec]');
      if (!b) return;
      secPlat = b.dataset.ptSec;
      [...b.parentElement.children].forEach(x => x.classList.toggle('active', x === b));
      drawSections();
    });
    drawSections();
  }

  // ---- the three lists ----
  let listKey = order.length ? order[0] : 'BUG';
  const filters = document.getElementById('ptFilters');
  const head = document.getElementById('ptListHead');
  const body = document.getElementById('ptListBody');
  const caption = document.getElementById('ptListCaption');
  const state = { res: '', sec: '', conn: '', src: '', bug: '', cbug: '', kind: '', q: '', cmt: false };

  const sel = (id, label, values, cur) => `
    <select id="${id}"><option value="">${esc(label)}</option>
    ${values.map(v => `<option value="${esc(v)}"${v === cur ? ' selected' : ''}>${esc(v)}</option>`).join('')}
    </select>`;

  function drawFilters() {
    if (listKey === 'MIS') {
      filters.innerHTML = sel('ptSrc', t('pt_all_src'), order, state.src)
        + `<select id="ptMisKind">
             <option value="">${esc(t('pt_mis_all'))}</option>
             ${['failDone', 'passOpen'].map(k => `<option value="${k}"${state.kind === k ? ' selected' : ''}>${esc(t('pt_mis_' + k))} (${misAll.filter(m => m.kind === k).length})</option>`).join('')}
           </select>`
        + `<input type="text" id="ptSearch" placeholder="${esc(t('pt_search_case'))}" value="${esc(state.q)}">`;
    } else if (listKey === 'BUG') {
      filters.innerHTML = sel('ptSrc', t('pt_all_src'), ['CP', 'AA'], state.src)
        + `<select id="ptBugState">
             <option value="">${esc(t('all_status'))}</option>
             <option value="open"${state.bug === 'open' ? ' selected' : ''}>${esc(t('pt_bug_open'))}</option>
             <option value="done"${state.bug === 'done' ? ' selected' : ''}>${esc(t('pt_bug_done'))}</option>
             <option value="unknown"${state.bug === 'unknown' ? ' selected' : ''}>${esc(t('pt_bug_unknown'))}</option>
           </select>`
        + `<input type="text" id="ptSearch" placeholder="${esc(t('search_placeholder'))}" value="${esc(state.q)}">`
        + `<label class="chk"><input type="checkbox" id="ptCommented"${state.cmt ? ' checked' : ''}>${esc(t('bug_comment_only'))}</label>`;
    } else {
      const p = plats[listKey];
      const res = PT_RES_ORDER.filter(r => p.cases.some(c => c.res === r));
      const secs = [...new Set(p.cases.map(c => c.sec))].filter(Boolean).sort();
      const conns = [...new Set(p.cases.map(c => c.conn).filter(Boolean))].sort();
      // One option per bug this platform's cases point at, the ones holding up the most
      // cases first — that order is the question people are actually asking ("what is
      // costing us the most cases?"), and an alphabetical list of 50 keys is not.
      const bugCount = new Map();
      p.cases.forEach(c => (c.bugs || []).forEach(k => bugCount.set(k, (bugCount.get(k) || 0) + 1)));
      const bugOpts = [...bugCount.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
      const bugSel = `<select id="ptBug">
          <option value="">${esc(t('pt_all_bugs'))}</option>
          <option value="*any*"${state.cbug === '*any*' ? ' selected' : ''}>${esc(t('pt_bug_any'))}</option>
          <option value="*none*"${state.cbug === '*none*' ? ' selected' : ''}>${esc(t('pt_bug_none'))}</option>
          ${bugOpts.map(([k, n]) => `<option value="${esc(k)}"${k === state.cbug ? ' selected' : ''}>${esc(k)} (${n})</option>`).join('')}
        </select>`;
      filters.innerHTML = sel('ptRes', t('pt_all_results'), res, state.res)
        + sel('ptSec', t('pt_all_sections'), secs, state.sec)
        + (conns.length > 1 ? sel('ptConn', t('pt_all_conn'), conns, state.conn) : '')
        + (bugOpts.length ? bugSel : '')
        + `<input type="text" id="ptSearch" placeholder="${esc(t('pt_search_case'))}" value="${esc(state.q)}">`;
    }
    filters.querySelectorAll('select').forEach(s => s.addEventListener('change', () => {
      state.res = (document.getElementById('ptRes') || {}).value || '';
      state.sec = (document.getElementById('ptSec') || {}).value || '';
      state.conn = (document.getElementById('ptConn') || {}).value || '';
      state.src = (document.getElementById('ptSrc') || {}).value || '';
      state.bug = (document.getElementById('ptBugState') || {}).value || '';
      state.cbug = (document.getElementById('ptBug') || {}).value || '';
      state.kind = (document.getElementById('ptMisKind') || {}).value || '';
      drawList();
    }));
    const box = document.getElementById('ptSearch');
    box.addEventListener('input', () => { state.q = box.value; drawList(); });
    const cmtOnly = document.getElementById('ptCommented');
    if (cmtOnly) cmtOnly.addEventListener('change', () => { state.cmt = cmtOnly.checked; drawList(); });
  }

  // The other direction: from a bug to the cases it is holding up. Lands on the list
  // of the first platform whose workbook raised it.
  // The clickable number is the one you can actually click through to: the rows tagged
  // with this key. Where the workbook's own count says something else, that is shown
  // beside it rather than silently preferred — they disagree on 18 of the 72 bugs, and
  // which one is right is a question for the test team, not for this page.
  const ptCaseJumpCell = (b, ps) => {
    const by = b.taggedBy || {};
    const hits = Object.keys(by).filter(x => ps[x] && by[x]);
    const link = (id, n, label) =>
      `<a href="#" class="pt-casejump" data-pt-bug="${esc(b.key)}" data-pt-to="${esc(id)}"
         title="${esc(t('pt_show_cases_in', b.key, id))}">${label ? esc(id) + ' ' : ''}${n}</a>`;
    // A ticket that hit both workbooks has two piles of cases and there is no list that
    // holds both, so one link labelled with the total would take you to half of it and
    // silently drop the rest. Link each platform's own count instead.
    const shown = hits.length > 1
      ? hits.map(id => link(id, by[id], true)).join(' · ')
      : (hits.length ? link(hits[0], b.tagged || 0, false) : String(b.tagged || b.cases || ''));
    return b.cases && b.cases !== (b.tagged || 0)
      ? `${shown} <span class="muted-cell" title="${esc(t('pt_stated_hint'))}">${esc(t('pt_stated', b.cases))}</span>`
      : shown;
  };

  // A chip that always says 133 while the table under it shows 18 reads like the page
  // disagrees with itself. The active chip says what is on screen; the others keep
  // their totals, because that is what clicking them would give you.
  function labelChips(shown) {
    document.querySelectorAll('#ptListChips .chip').forEach(c => {
      const total = +c.dataset.ptTotal;
      c.textContent = (c.classList.contains('active') && shown !== total)
        ? t('pt_list_filtered', c.dataset.ptLabel, shown, total)
        : t('pt_list_plain', c.dataset.ptLabel, total);
    });
  }

  const resPill = r => {
    const cls = { Pass: 'pass', Fail: 'fail', Block: 'block' }[r] || '';
    return `<span class="pt-pill ${cls}">${esc(r)}</span>`;
  };
  const bugLinks = keys => (keys || []).map(ptBugRef).join('');

  // The filters live here rather than inside drawList, so the download and the table on
  // screen can never disagree about what "this list" means.
  function filteredBugs() {
    const q = state.q.trim().toLowerCase();
    let rows = bugs;
    if (state.src) rows = rows.filter(b => b.src.includes(state.src));
    if (state.bug === 'open') rows = rows.filter(b => b.known && !b.done);
    else if (state.bug === 'done') rows = rows.filter(b => b.known && b.done);
    else if (state.bug === 'unknown') rows = rows.filter(b => !b.known);
    if (state.cmt) rows = rows.filter(b => bugComments(b.key).length);
    if (q) rows = rows.filter(b => b.key.toLowerCase().includes(q) ||
                                   (b.summary || '').toLowerCase().includes(q) ||
                                   bugComments(b.key).some(c => (c.text || '').toLowerCase().includes(q)));
    return rows;
  }
  function filteredMis() {
    const q = state.q.trim().toLowerCase();
    let rows = misAll;
    if (state.src) rows = rows.filter(c => c.plat === state.src);
    if (state.kind) rows = rows.filter(c => c.kind === state.kind);
    if (q) rows = rows.filter(c => c.id.toLowerCase().includes(q) ||
                                   (c.title || '').toLowerCase().includes(q) ||
                                   (c.sec || '').toLowerCase().includes(q) ||
                                   (c.remark || '').toLowerCase().includes(q) ||
                                   (c.tester || '').toLowerCase().includes(q) ||
                                   (c.bugs || []).some(k => k.toLowerCase().includes(q)));
    return rows;
  }
  function filteredCases(p) {
    const q = state.q.trim().toLowerCase();
    let rows = p.cases;
    if (state.res) rows = rows.filter(c => c.res === state.res);
    if (state.sec) rows = rows.filter(c => c.sec === state.sec);
    if (state.conn) rows = rows.filter(c => c.conn === state.conn);
    if (state.cbug === '*any*') rows = rows.filter(c => (c.bugs || []).length);
    else if (state.cbug === '*none*') rows = rows.filter(c => !(c.bugs || []).length);
    else if (state.cbug) rows = rows.filter(c => (c.bugs || []).includes(state.cbug));
    if (q) rows = rows.filter(c => c.id.toLowerCase().includes(q) ||
                                   (c.title || '').toLowerCase().includes(q) ||
                                   (c.sec || '').toLowerCase().includes(q) ||
                                   (c.remark || '').toLowerCase().includes(q) ||
                                   (c.tester || '').toLowerCase().includes(q) ||
                                   (c.bugs || []).some(k => k.toLowerCase().includes(q)));
    return rows;
  }

  function drawList() {
    if (listKey === 'MIS') {
      const rows = filteredMis();
      head.innerHTML = `<tr>
        <th>${esc(t('pt_th_platform'))}</th><th>${esc(t('pt_th_section'))}</th><th>${esc(t('pt_th_case'))}</th>
        <th>${esc(t('pt_th_title'))}</th><th>${esc(t('pt_th_result'))}</th><th>${esc(t('pt_th_bug'))}</th>
        <th>${esc(t('pt_th_mis'))}</th><th>${esc(t('pt_th_tester'))}</th><th>${esc(t('pt_th_remark'))}</th>
      </tr>`;
      body.innerHTML = rows.length ? rows.map(c => `<tr data-pt-case="${esc(c.id)}">
        <td><span class="pt-src">${esc(c.plat)}</span></td>
        <td>${esc(c.sec)}</td>
        <td class="key">${esc(c.id)}</td>
        <td>${esc(c.title || '')}</td>
        <td>${resPill(c.res)}</td>
        <td class="key">${bugLinks(c.bugs)}</td>
        <td><span class="pt-mis ${c.kind}">${esc(t('pt_mis_' + c.kind))}</span></td>
        <td>${esc(c.tester || '')}</td>
        <td class="pt-remark">${esc(c.remark || '')}</td>
      </tr>`).join('') : `<tr><td colspan="9" class="empty-state">${esc(t('empty_state'))}</td></tr>`;
      caption.textContent = t('pt_mis_caption', rows.length);
      labelChips(rows.length);
      return;
    }
    if (listKey === 'BUG') {
      const rows = filteredBugs();
      head.innerHTML = `<tr>
        <th class="cmt-col" title="${esc(t('bug_comment_col'))}">💬</th>
        <th>Key</th><th>${esc(t('pt_th_src'))}</th><th class="num">${esc(t('pt_th_cases'))}</th>
        <th>${esc(t('pt_th_jira'))}</th><th>${esc(t('th_assignee'))}</th><th>${esc(t('th_summary'))}</th>
      </tr>`;
      body.innerHTML = rows.length ? rows.map(b => `<tr data-bug-row="${esc(b.key)}">
        <td class="cmt-col">${bugCommentBtn(b.key)}</td>
        <td class="key"><a href="${ticketUrl(b.key)}" target="_blank">${esc(b.key)}</a>${bugFlagBadge(b.key)}${(b.replaces || []).length
          ? `<div class="pt-replaces" title="${esc(t('pt_replaces_title'))}">${esc(t('pt_replaces'))} ${b.replaces.map(k =>
              `<a href="${ticketUrl(k)}" target="_blank">${esc(k)}</a>`).join(', ')}</div>` : ''}</td>
        <td title="${esc(t('pt_src_from', (b.from || []).join(', ') || '—'))}">${
          b.src.map(s => `<span class="pt-src">${esc(s)}</span>`).join('')}</td>
        <td class="num">${b.cases ? ptCaseJumpCell(b, plats) : ''}</td>
        <td>${b.known ? bugStatusBadge(b) : `<span class="muted-cell">${esc(t('pt_bug_unknown'))}</span>`}</td>
        <td>${esc(b.assignee || '')}</td>
        <td>${esc(b.summary)}${ptLatestComment(b.key)}</td>
      </tr>`).join('') : `<tr><td colspan="${PT_BUG_COLS}" class="empty-state">${esc(t('empty_state'))}</td></tr>`;
      caption.textContent = t('pt_bug_caption', rows.length);
      labelChips(rows.length);
      return;
    }
    const p = plats[listKey];
    const rows = filteredCases(p);
    const hasTitle = p.cases.some(c => c.title);
    const hasConn = p.cases.some(c => c.conn);
    head.innerHTML = `<tr>
      <th>${esc(t('pt_th_section'))}</th><th>${esc(t('pt_th_case'))}</th>
      ${hasTitle ? `<th>${esc(t('pt_th_title'))}</th>` : ''}
      ${hasConn ? `<th>${esc(t('pt_th_conn'))}</th>` : ''}
      <th>${esc(t('pt_th_result'))}</th><th>${esc(t('pt_th_bug'))}</th>
      <th>${esc(t('pt_th_tester'))}</th><th>${esc(t('pt_th_remark'))}</th>
    </tr>`;
    const cols = 6 + (hasTitle ? 1 : 0) + (hasConn ? 1 : 0);
    body.innerHTML = rows.length ? rows.map(c => `<tr data-pt-case="${esc(c.id)}">
      <td>${esc(c.sec)}</td>
      <td class="key">${esc(c.id)}</td>
      ${hasTitle ? `<td>${esc(c.title || '')}</td>` : ''}
      ${hasConn ? `<td>${esc(c.conn || '')}</td>` : ''}
      <td>${resPill(c.res === 'Other' ? (c.raw || 'Other') : c.res)}</td>
      <td class="key">${bugLinks(c.bugs)}</td>
      <td>${esc(c.tester || '')}</td>
      <td class="pt-remark">${esc(c.remark || '')}</td>
    </tr>`).join('') : `<tr><td colspan="${cols}" class="empty-state">${esc(t('empty_state'))}</td></tr>`;
    caption.textContent = t('pt_cases_caption', rows.length, p.total);
    labelChips(rows.length);
  }

  // Switch to one of the lists with a filter already applied, and scroll it into view.
  // Every tile and every section row goes through here, so "52.1% pass" and "the 58
  // CP cases that failed" are one click apart instead of a filter to set by hand.
  function ptShow(which, filter) {
    const chip = document.querySelector(`#ptListChips [data-pt-list="${CSS.escape(which)}"]`);
    if (!chip) return;
    listKey = which;
    state.res = state.sec = state.conn = state.src = state.bug = state.cbug = state.kind = ''; state.q = '';
    Object.assign(state, filter || {});
    [...chip.parentElement.children].forEach(x => x.classList.toggle('active', x === chip));
    drawFilters();
    drawList();
    chip.closest('section.card').scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
  panel.ptShow = ptShow;

  // --- downloads ---------------------------------------------------------------
  // Two different jobs, so two buttons: CSV hands over exactly the list you are
  // looking at, filters and all; the workbook hands over everything, one sheet per
  // list, for someone who is going to pivot it rather than read it.
  const CASE_HEAD = [t('pt_th_section'), t('pt_th_case'), t('pt_th_title'), t('pt_th_conn'),
                     t('pt_th_result'), t('pt_x_raw'), t('pt_th_bug'), t('pt_x_bugstatus'), t('pt_th_tester'), t('pt_th_remark')];
  const caseRow = c => [c.sec || '', c.id, c.title || '', c.conn || '',
                        c.res === 'Other' ? (c.raw || 'Other') : c.res,
                        c.raw || '', (c.bugs || []).join(' '), (c.bugs || []).map(ptBugStatusText).join(' | '),
                        c.tester || '', c.remark || ''];
  const MIS_HEAD = [t('pt_th_platform'), t('pt_th_mis'), ...CASE_HEAD];
  const misRow = c => [c.plat, t('pt_mis_' + c.kind), ...caseRow(c)];
  const BUG_HEAD = ['Key', t('pt_th_src'), t('pt_x_from'), t('pt_x_tagged'), t('pt_x_stated'),
                    t('pt_th_jira'), t('th_assignee'), t('th_summary'), t('pt_x_comments')];
  const bugRow = b => [b.key, b.src.join(' '), (b.from || []).join(' '),
                       b.tagged || 0, b.cases || 0,
                       b.known ? b.status : t('pt_bug_unknown'), b.assignee || '', b.summary || '',
                       bugComments(b.key).map(c => `${c.text} — ${c.by || '?'} ${(c.at || '').slice(0, 10)}`).join(' | ')];

  function summaryRows() {
    const out = [[t('pt_x_title'), PRETEST_CASES && PRETEST_CASES.round ? 'Round ' + PRETEST_CASES.round : '',
                  t('pt_x_generated'), new Date().toISOString().slice(0, 16).replace('T', ' ')], []];
    out.push([t('pt_x_platform'), t('pt_th_executed'), 'Pass', 'Fail', 'Block',
              t('pt_res_ne'), 'N/A', t('pt_pass_rate'), t('pt_fail_rate'), t('pt_block_rate')]);
    order.forEach(k => {
      const p = plats[k], c = p.counts, ex = p.executed;
      out.push([p.name + (p.suite ? ' — ' + p.suite : ''), ex, c.Pass, c.Fail, c.Block,
                c['Not executed'] || 0, c['N/A'] || 0,
                +ptPct(c.Pass, ex).toFixed(1), +ptPct(c.Fail, ex).toFixed(1), +ptPct(c.Block, ex).toFixed(1)]);
    });
    out.push([], [t('pt_sections_heading')]);
    out.push([t('pt_x_platform'), t('pt_th_section'), t('pt_th_executed'), 'Pass', 'Fail', 'Block',
              t('pt_res_ne'), 'N/A', t('pt_pass_rate')]);
    order.forEach(k => plats[k].sections.forEach(sec => out.push([
      k, sec.sec, sec.executed, sec.Pass || 0, sec.Fail || 0, sec.Block || 0,
      sec['Not executed'] || 0, sec['N/A'] || 0,
      sec.rate === null || sec.rate === undefined ? '' : sec.rate])));
    out.push([], [t('pt_x_denominator_note')]);
    return out;
  }

  const stamp = () => new Date().toISOString().slice(0, 10);
  const roundTag = () => (PRETEST_CASES && PRETEST_CASES.round) ? 'round' + PRETEST_CASES.round : 'pretest';

  document.getElementById('ptCsvBtn').addEventListener('click', e => {
    const btn = e.currentTarget;
    const rows = listKey === 'BUG'
      ? [BUG_HEAD, ...filteredBugs().map(bugRow)]
      : listKey === 'MIS'
      ? [MIS_HEAD, ...filteredMis().map(misRow)]
      : [CASE_HEAD, ...filteredCases(plats[listKey]).map(caseRow)];
    if (rows.length < 2) { ptFlash(btn, t('pt_dl_empty')); return; }
    dlBlob(new Blob([csvText(rows)], { type: 'text/csv;charset=utf-8' }),
           `pretest_${roundTag()}_${listKey}_${stamp()}.csv`);
    ptFlash(btn, t('pt_dl_done', rows.length - 1));
  });

  document.getElementById('ptXlsxBtn').addEventListener('click', e => {
    const btn = e.currentTarget;
    const sheets = [{ name: t('pt_x_summary'), rows: summaryRows() }];
    order.forEach(k => sheets.push({
      name: k === 'CP' ? t('pt_list_cp_name') : k === 'AA' ? t('pt_list_aa_name') : k,
      rows: [CASE_HEAD, ...plats[k].cases.map(caseRow)],
    }));
    sheets.push({ name: t('pt_list_bug_name'), rows: [BUG_HEAD, ...bugs.map(bugRow)] });
    if (order.length) sheets.push({ name: t('pt_list_mis_name'), rows: [MIS_HEAD, ...misAll.map(misRow)] });
    try {
      dlBlob(xlsxBlob(sheets), `pretest_${roundTag()}_${stamp()}.xlsx`);
      ptFlash(btn, t('pt_dl_done', sheets.reduce((n, s) => n + s.rows.length - 1, 0)));
    } catch (err) {
      ptFlash(btn, t('pt_dl_failed'));
    }
  });

  function ptFlash(btn, msg) {
    const was = btn.dataset.ptLabel || btn.textContent;
    btn.dataset.ptLabel = was;
    btn.textContent = msg;
    clearTimeout(btn._ptT);
    btn._ptT = setTimeout(() => { btn.textContent = btn.dataset.ptLabel; }, 2200);
  }

  document.getElementById('ptListChips').addEventListener('click', e => {
    const b = e.target.closest('[data-pt-list]');
    if (!b) return;
    ptShow(b.dataset.ptList);
  });

  body.addEventListener('click', e => {
    const a = e.target.closest('.pt-casejump');
    if (!a) return;
    e.preventDefault();
    ptShow(a.dataset.ptTo, { cbug: a.dataset.ptBug });
  });

  // Comments on a bug live in bug_comments.json, keyed by the ticket — the same thread
  // the Bug tab shows. A pretest bug is a Jira bug like any other; two threads for one
  // ticket would only mean half the conversation is always on the other tab.
  function ptCmtStatus(key, msg) {
    const el = body.querySelector(`[data-bug-cmt-status="${CSS.escape(key)}"]`);
    if (!el) return;
    el.textContent = msg;
    if (msg) setTimeout(() => { if (el.textContent === msg) el.textContent = ''; }, 1800);
  }
  // Redraws one ticket's open thread, its 💬 count and its latest-comment line, and
  // leaves every other row — and anything half-typed in another thread — alone.
  function ptRefreshCommentUi(key) {
    body.querySelectorAll(`[data-bug-cmt-box="${CSS.escape(key)}"]`).forEach(box => {
      box.outerHTML = bugCommentPanelHtml(key);
    });
    const n = bugComments(key).length;
    body.querySelectorAll(`[data-bug-cmt="${CSS.escape(key)}"]`).forEach(b => {
      b.textContent = '💬' + (n || '');
      b.classList.toggle('has', !!n);
    });
    body.querySelectorAll(`tr[data-bug-row="${CSS.escape(key)}"]`).forEach(tr => {
      const cell = tr.lastElementChild;
      const old = cell.querySelector('.pt-lastcmt');
      if (old) old.remove();
      cell.insertAdjacentHTML('beforeend', ptLatestComment(key));
    });
  }
  body.addEventListener('click', async e => {
    if (listKey !== 'BUG') return;
    const toggle = e.target.closest('[data-bug-cmt]');
    if (toggle) {
      const tr = toggle.closest('tr');
      const next = tr.nextElementSibling;
      if (next && next.classList.contains('bug-cmt-row')) { next.remove(); return; }
      const row = document.createElement('tr');
      row.className = 'bug-cmt-row';
      row.innerHTML = `<td class="cmt-cell" colspan="${PT_BUG_COLS}">${bugCommentPanelHtml(tr.dataset.bugRow)}</td>`;
      tr.after(row);
      fitCommentBox(row.querySelector('.cmt-box'));
      const ta = row.querySelector('textarea');
      if (ta) ta.focus();
      return;
    }
    const post = e.target.closest('[data-bug-cmt-post]');
    if (post) {
      const key = post.dataset.bugCmtPost;
      const box = post.closest('.cmt-box');
      const input = box.querySelector('textarea');
      const text = (input.value || '').trim();
      if (!text) return;
      const who = traceUserName(false) || t('notes_meta_unknown');
      const comment = { id: bugCommentId(), text, by: who, at: new Date().toISOString() };
      post.disabled = true;
      const ok = await commitBugComments(map => {
        map[key] = (map[key] || []).concat([comment]);
      }, box.querySelector('.cmt-status'));
      post.disabled = false;
      if (!ok) return;
      input.value = '';
      ptRefreshCommentUi(key);
      ptCmtStatus(key, t('bug_comment_saved'));
      return;
    }
    const del = e.target.closest('[data-bug-cmt-del]');
    if (del) {
      const box = del.closest('.cmt-box');
      const key = box.dataset.bugCmtBox;
      const id = del.dataset.bugCmtDel;
      if (!confirm(t('bug_comment_delete_confirm'))) return;
      del.disabled = true;
      const ok = await commitBugComments(map => {
        const left = (map[key] || []).filter(c => c.id !== id);
        if (left.length) map[key] = left; else delete map[key];
      }, box.querySelector('.cmt-status'));
      if (!ok) { del.disabled = false; return; }
      ptRefreshCommentUi(key);
      ptCmtStatus(key, t('bug_comment_saved'));
    }
  });

  // The rate tiles, and the bug tile beside them.
  const tileJump = el => {
    const to = el.dataset.ptJump;
    if (to === 'BUG') ptShow('BUG', { src: el.dataset.ptSrc, bug: 'open' });
    else ptShow(to, { res: el.dataset.ptRes });
  };
  panel.querySelectorAll('[data-pt-jump]').forEach(el => {
    el.addEventListener('click', () => tileJump(el));
    el.addEventListener('keydown', e => {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); tileJump(el); }
    });
  });

  drawFilters();
  drawList();

  // The baked-in comments are as old as the last Pages build. Fetch the current file,
  // and redraw only if the Bug list is still the one showing and nobody has a thread
  // open (a redraw would throw away what they are typing).
  refreshBugComments().then(() => {
    if (document.getElementById('ptListBody') === body && listKey === 'BUG' &&
        !body.querySelector('.bug-cmt-row')) drawList();
  });

  // The Stats tab jumps here with a platform in mind; land on that list rather than
  // on whichever one happens to be first.
  panel.dataset.ptWired = '1';
  PRETEST_TAB_NOTES.mount();
}

// Open the Pretest tab on one of its lists — used by the Stats tab's jumps.
function jumpToPretestList(which) {
  showTab('Pretest');
  const chip = document.querySelector(`#ptListChips [data-pt-list="${CSS.escape(which)}"]`);
  if (chip) chip.click();
  const card = chip && chip.closest('section.card');
  if (card) card.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// --- Tabs, each with its own URL -------------------------------------------------
// The tab lives in the hash (…/#Bug), so a link opens on that tab and Back/Forward
// walk between tabs. A hash that doesn't name a tab is ignored rather than fought
// over — the Audio handbook has its own #ag-… section anchors.
function tabNames() {
  return [...document.querySelectorAll('nav.tabs button')].map(b => b.dataset.tab);
}

function tabFromHash() {
  let raw = (location.hash || '').replace(/^#/, '');
  try { raw = decodeURIComponent(raw); } catch (e) { /* malformed escape — use it as-is */ }
  return tabNames().includes(raw) ? raw : null;
}

// --- Sharing one tab --------------------------------------------------------------
// ?only=Bug opens on that tab and hides the rest of the nav. Worth being exact about
// what this is: the whole dashboard is one public file, so a reader who deletes the
// parameter sees everything. It saves the other person hunting for the right tab; it
// is not a permission. Anything that genuinely cannot be shared must not be published
// here in the first place.
function tabFromOnlyParam() {
  let raw;
  try { raw = new URLSearchParams(location.search).get('only'); } catch (e) { return null; }
  return raw && tabNames().includes(raw) ? raw : null;
}

function shareLinkFor(tab, everyTab) {
  const base = location.origin === 'null'
    ? location.href.split('#')[0].split('?')[0]          // file://, where origin is "null"
    : location.origin + location.pathname;
  return base + (everyTab ? '' : '?only=' + encodeURIComponent(tab)) + '#' + tab;
}

function initShareBox(lockedTab) {
  const btn = document.getElementById('shareTabBtn');
  const pop = document.getElementById('sharePop');
  const box = document.getElementById('shareUrl');
  const all = document.getElementById('shareAll');
  const copy = document.getElementById('shareCopyBtn');
  if (!btn || !pop) return;
  // Someone who arrived through a one-tab link is a reader, not the author: offering
  // them a "see every tab" switch would just be a signpost to the hidden tabs.
  if (lockedTab) {
    // Hide the wrapper too: an empty flex item still costs a gap, which is enough to
    // push the last toolbar button off a narrow screen.
    btn.hidden = true;
    if (btn.parentElement && btn.parentElement.classList.contains('share-wrap')) {
      btn.parentElement.hidden = true;
    }
    return;
  }

  const draw = () => {
    const cur = document.querySelector('nav.tabs button.active');
    const tab = cur ? cur.dataset.tab : 'Stats';
    document.getElementById('shareHeading').textContent =
      t('share_heading', cur ? cur.textContent.trim() : tab);
    box.value = shareLinkFor(tab, all.checked);
  };
  btn.addEventListener('click', () => {
    pop.hidden = !pop.hidden;
    if (!pop.hidden) { draw(); box.focus(); box.select(); }
  });
  all.addEventListener('change', () => { draw(); box.focus(); box.select(); });
  copy.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(box.value); } catch (e) { box.select(); }
    copy.textContent = t('share_copied');
    setTimeout(() => { copy.textContent = t('share_copy'); }, 1500);
  });
  // Click-away and Esc, so it never sits open over the page.
  document.addEventListener('click', e => {
    if (!pop.hidden && !pop.contains(e.target) && e.target !== btn) pop.hidden = true;
  });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') pop.hidden = true; });
}

// ===== Q&A tab =====================================================================
// ThunderSoft raises a ticket whenever one of our requirement documents is ambiguous.
// They are questions waiting on an answer, so the tab is organised around two things
// Jira cannot tell us: which document the question came from, and how long it has been
// sitting. The handling status is ours, kept in qna_notes.json beside the comments.

const GITHUB_QNA_NOTES_PATH = 'qna_notes.json';
const GITHUB_QNA_NOTES_RAW = `https://raw.githubusercontent.com/${GITHUB_REPO}/main/${GITHUB_QNA_NOTES_PATH}`;

const QNA_STATES = ['pending', 'answered', 'internal', 'closed'];
const QNA_STATE_LABEL = { pending: 'qna_st_pending', answered: 'qna_st_answered',
                          internal: 'qna_st_internal', closed: 'qna_st_closed' };

// A question counts as closed when somebody marked it closed here, or when Jira itself
// says the ticket is done. Everything else is still outstanding in some form.
function qnaState(r) {
  const set = QNA_NOTES.status[r.key];
  if (QNA_STATES.includes(set)) return set;
  return r.cat === 'done' ? 'closed' : 'pending';
}
function qnaIsOpen(r) { return qnaState(r) !== 'closed'; }

// Calendar days since the question was raised — the difference between the two dates,
// which is what someone counting on a calendar gets, rather than elapsed hours divided
// by 24 (that reports a question raised 22 days and 23 hours ago as 22 days old).
// Snapping both ends to midnight through Date.UTC also keeps a DST change from moving
// the answer. Computed in the browser rather than baked in at build time, so a page
// left open overnight does not quietly understate the wait.
function qnaDayIndex(d) { return Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 86400000; }
function qnaWaitDays(r) {
  if (!r.created) return null;
  const from = new Date(r.created);
  if (isNaN(from)) return null;
  const to = qnaIsOpen(r) ? new Date() : new Date(r.updated || r.created);
  if (isNaN(to)) return null;
  return Math.max(0, Math.round(qnaDayIndex(to) - qnaDayIndex(from)));
}
function qnaWaitClass(d) { return d >= 21 ? 'late' : (d >= 10 ? 'warn' : ''); }

function qnaComments(key) { return QNA_NOTES.comments[key] || []; }

async function refreshQnaNotes() {
  try {
    const resp = await fetch(GITHUB_QNA_NOTES_RAW + '?t=' + Date.now(), { cache: 'no-store' });
    if (!resp.ok) return false;
    const fresh = await resp.json();
    if (!fresh || typeof fresh !== 'object') return false;
    // raw.githubusercontent is CDN-cached and can still be serving the pre-commit copy
    // right after a save, so anything older than what we hold is ignored.
    if (QNA_NOTES.updated_at &&
        (!fresh.updated_at || new Date(fresh.updated_at) < new Date(QNA_NOTES.updated_at))) return false;
    const same = JSON.stringify([QNA_NOTES.status, QNA_NOTES.comments])
              === JSON.stringify([fresh.status || {}, fresh.comments || {}]);
    QNA_NOTES.status = fresh.status || {};
    QNA_NOTES.comments = fresh.comments || {};
    QNA_NOTES.updated_at = fresh.updated_at;
    QNA_NOTES.updated_by = fresh.updated_by;
    return !same;
  } catch (e) { /* offline, or the file does not exist yet */ }
  return false;
}

// `apply` is handed {status, comments} as they currently stand on GitHub and mutates
// them; whatever it leaves behind is committed. GET immediately before PUT, so two
// people working on different questions merge instead of overwriting each other.
async function commitQnaNotes(apply, statusEl) {
  const token = getGithubToken(false);
  if (!token) { alert(t('qna_need_token')); return false; }
  if (statusEl) statusEl.textContent = t('qna_status_saving');
  try {
    const apiBase = `https://api.github.com/repos/${GITHUB_REPO}/contents/${GITHUB_QNA_NOTES_PATH}`;
    const getResp = await fetch(apiBase + '?ref=main&t=' + Date.now(),
      { headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' }, cache: 'no-store' });
    let sha, remote = {};
    if (getResp.ok) {
      const meta = await getResp.json();
      sha = meta.sha;
      try { remote = JSON.parse(decodeURIComponent(escape(atob((meta.content || '').replace(/\n/g, ''))))); }
      catch (e) { remote = {}; }
    } else if (getResp.status !== 404) {
      throw new Error(ghErr('GET', getResp.status));
    }
    // Remote wins: it is the authority, so two people working on different questions
    // merge instead of overwriting each other, and a delete made elsewhere stays
    // deleted. The one exception is a 404 — no file on GitHub at all — where there is
    // nothing to merge with and nothing that could be resurrected, so whatever this
    // page is already holding is carried in rather than silently dropped.
    const base = (getResp.status === 404) ? QNA_NOTES : remote;
    const state = { status: Object.assign({}, base.status || {}),
                    comments: Object.assign({}, base.comments || {}) };
    apply(state);
    const payload = {
      updated_at: new Date().toISOString(),
      updated_by: traceUserName(false) || t('notes_meta_unknown'),
      status: state.status,
      comments: state.comments,
    };
    const b64 = btoa(unescape(encodeURIComponent(JSON.stringify(payload, null, 2))));
    const putResp = await fetch(apiBase, {
      method: 'PUT',
      headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json', 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: 'Update Q&A notes via dashboard', content: b64, sha, branch: 'main' }),
    });
    if (!putResp.ok) throw new Error(ghErr('PUT', putResp.status, (await putResp.text()).slice(0, 200)));
    QNA_NOTES.status = payload.status;
    QNA_NOTES.comments = payload.comments;
    QNA_NOTES.updated_at = payload.updated_at;
    QNA_NOTES.updated_by = payload.updated_by;
    return true;
  } catch (err) {
    if (statusEl) statusEl.textContent = '';
    alert(t('trace_save_error', String((err && err.message) || err)));
    return false;
  }
}

function qnaCommentPanelHtml(key) {
  const list = qnaComments(key);
  const body = list.length
    ? list.map(c => `<div class="cmt-item"><span class="body">${esc(c.text)}</span>` +
        `<span class="who">— ${esc(c.by || '?')} · ${esc((c.at || '').slice(0, 10))}</span>` +
        (c.id ? `<button type="button" class="del" data-qna-cmt-del="${esc(c.id)}" title="${esc(t('bug_comment_delete_title'))}">✕</button>` : '') +
        `</div>`).join('')
    : `<div class="cmt-item" style="color:var(--muted)">${esc(t('trace_comment_empty'))}</div>`;
  return `<div class="cmt-box" data-qna-cmt-box="${esc(key)}">
    <div class="cmt-list">${body}</div>
    <div class="cmt-form">
      <textarea data-qna-cmt-input="${esc(key)}" placeholder="${esc(t('trace_comment_placeholder'))}"></textarea>
      <button type="button" class="btn small" data-qna-cmt-post="${esc(key)}">${esc(t('trace_comment_add'))}</button>
      <span class="cmt-status" data-qna-cmt-status="${esc(key)}"></span>
    </div>
  </div>`;
}

// The ticket's own status, straight from Jira — separate from the handling state in the
// dropdown, which is ours. A question can read 待我回覆 while Jira still says Blocked.
function qnaJiraBadge(r) {
  if (!r.status) return '';
  const cls = r.cat === 'done' ? 'done' : r.cat === 'indeterminate' ? 'progress' : 'todo';
  const blocked = /^blocked$/i.test(String(r.status).trim()) ? ' is-blocked' : '';
  return `<span class="badge ${cls} qna-jira${blocked}" title="${esc(t('qna_jira_status'))}">${esc(r.status)}</span>`;
}

function qnaRowHtml(r) {
  const st = qnaState(r);
  const d = qnaWaitDays(r);
  const n = qnaComments(r.key).length;
  const asked = r.created ? t('qna_asked_by', r.reporter || '?', r.created.slice(0, 10)) : (r.reporter || '');
  return `<div class="qna-row${st === 'closed' ? ' closed' : ''}" data-qna-row="${esc(r.key)}">
    <div class="qna-head">
      <a class="k" href="https://mobiledrivetech.atlassian.net/browse/${esc(r.key)}" target="_blank" rel="noopener">${esc(r.key)}</a>
      <span class="q">${esc(r.question)}</span>
    </div>
    <div class="qna-meta">
      <select data-qna-state="${esc(r.key)}" title="${esc(t('qna_status_label'))}">
        ${QNA_STATES.map(v => `<option value="${v}"${v === st ? ' selected' : ''}>${esc(t(QNA_STATE_LABEL[v]))}</option>`).join('')}
      </select>
      ${d === null ? '' : `<span class="qna-wait ${qnaWaitClass(d)}">${esc(t('qna_days_long', d))}</span>`}
      ${qnaJiraBadge(r)}
      <button type="button" class="cmt-btn${n ? ' has' : ''}" data-qna-cmt="${esc(r.key)}" title="${esc(t('bug_comment_col'))}">💬${n || ''}</button>
      <span class="who">${esc(asked)}</span>
      <span class="cmt-status" data-qna-cmt-status="${esc(r.key)}"></span>
    </div>
  </div>`;
}

// --- Vehicle Test tab ---------------------------------------------------------------
// Content comes from vehicle_test.json (every text as {zh, en}); groups and items are
// <details> so the page opens on the summary and each check expands on demand.
function vtx(o) { return o == null ? '' : (typeof o === 'string' ? o : (o[LANG] ?? o.zh ?? '')); }
function vtList(o) { const v = o == null ? [] : (Array.isArray(o) ? o : (o[LANG] ?? o.zh ?? [])); return Array.isArray(v) ? v : [v]; }
function vtTicket(k) { return `<a href="${esc(ticketUrl(k))}" target="_blank" rel="noopener">${esc(k)}</a>`; }
// A ticket's live Jira status. Ours come from the export; Harman's NR1LB tickets from
// nr1lb.json, or failing that from the link on whichever of our bugs points at them.
function jiraStatusOf(k) {
  const tk = ptTicket(k);
  if (tk) return { status: tk.status, done: !!tk.done, statusCategory: tk.statusCategory, who: tk.assignee || '' };
  const su = dsSubtask(k);
  if (su) return { status: su.s, done: su.cat === 'done', statusCategory: su.cat, who: su.a || '' };
  const lb = (RAW.nr1lb || {})[k];
  if (lb && lb.s) return { status: lb.s, done: lb.cat === 'done', statusCategory: lb.cat, who: lb.a || '' };
  for (const b of BUGS || []) {
    const l = (b.lk || []).find(x => x && x.k === k && x.s);
    if (l) return { status: l.s, done: /^(done|closed|resolved)$/i.test(l.s), statusCategory: '', who: '' };
  }
  return null;
}
function jiraStatusBadge(k) {
  const st = jiraStatusOf(k);
  if (!st) return `<span class="badge unknown" title="${esc(t('ds_unknown'))}">?</span>`;
  return bugStatusBadge(st).replace('<span ', () => `<span title="${esc(t('vt_jira_status') + (st.who ? ' · ' + st.who : ''))}" `);
}
function vtTicketSt(k) { return `${vtTicket(k)} ${jiraStatusBadge(k)}`; }
function vtText(s) { return esc(s).replace(/\bNR1L[BTD]?-\d+\b/g, k => vtTicket(k)); }
function vtBadge(it) {
  const cls = { fail: 'todo', pass: 'done', pending: 'progress' }[it.status] || 'unknown';
  const label = it.badge ? vtx(it.badge) : ({ fail: 'FAIL', pass: t('vt_pass'), pending: t('vt_pending') }[it.status] || it.status || '');
  return `<span class="badge ${cls}">${esc(label)}</span>`;
}
// sec.tracking maps test cases to tickets: one row per issue, {ids, issue, ticket?, state}.
// The items take their tickets from it, so a case and the table never disagree.
function vtTracks(sec, id) { return (sec.tracking || []).filter(r => r.ids.includes(id)); }
function vtTrackHtml(sec) {
  if (!(sec.tracking || []).length) return '';
  const rows = sec.tracking.map(r => {
    const st = r.ticket && jiraStatusOf(r.ticket);
    const ids = r.ids.map(id => `<button type="button" class="vt-go" data-vt-go="${esc(sec.id + '|' + id)}">${esc((/^\d/.test(id) ? sec.id.toUpperCase() : '') + id)}</button>`).join(' ');
    return `<tr><td class="c">${ids}</td><td>${vtText(vtx(r.issue))}</td><td class="k">${r.ticket ? vtTicketSt(r.ticket) : `<span class="caption">${esc(t('vt_no_ticket'))}</span>`}</td>
      <td>${esc(st ? st.who : '')}</td><td>${vtText(vtx(r.state))}</td></tr>`;
  }).join('');
  return `<h3 class="vt-h3">${esc(t('vt_track'))}</h3><div class="vt-trk-wrap"><table class="vt-trk"><thead><tr><th>${esc(t('vt_th_case'))}</th><th>${esc(t('vt_th_issue'))}</th><th>${esc(t('vt_th_ticket'))}</th>
    <th>${esc(t('th_assignee'))}</th><th>${esc(t('vt_th_state'))}</th></tr></thead><tbody>${rows}</tbody></table></div>`;
}
function vtItemHtml(it, sec) {
  const tr = vtTracks(sec, it.id), keys = [...new Set(tr.map(r => r.ticket).concat(it.ticket).filter(Boolean))];
  const track = tr.map(r => `${vtText(vtx(r.issue))}${r.ticket ? ' · ' + vtTicket(r.ticket) : ''} · ${vtText(vtx(r.state))}`).join('<br>');
  const rows = [['vt_expect', it.expect], ['vt_result', it.result], ['vt_cause', it.cause]]
    .filter(([, v]) => vtx(v)).map(([k, v]) => `<dt>${esc(t(k))}</dt><dd>${vtText(vtx(v))}</dd>`).join('') + (track ? `<dt>${esc(t('vt_track_dt'))}</dt><dd>${track}</dd>` : '');
  return `<details class="vt-item" data-vt-item="${esc(sec.id + '|' + it.id)}"><summary><span class="id">${esc(it.id || '')}</span>${vtBadge(it)}
      <span>${vtText(vtx(it.title))}</span>${keys.map(k => `<span>${vtTicketSt(k)}</span>`).join('')}
      ${it.owner ? `<span class="own">· ${esc(t('vt_owner'))}:${esc(vtx(it.owner))}</span>` : ''}</summary>
    ${rows ? `<dl>${rows}</dl>` : ''}</details>`;
}
function vtGroupHtml(g, sec) {
  const n = s => (g.items || []).filter(it => it.status === s).length;
  return `<details class="vt-group"><summary><span>${esc(vtx(g.title))}</span>
      <span class="cnt">${esc(t('vt_count', n('fail'), n('pass'), n('pending')))}</span></summary>
    <div class="vt-group-body">${vtx(g.note) ? `<p class="note">${vtText(vtx(g.note))}</p>` : ''}
      ${(g.items || []).map(it => vtItemHtml(it, sec)).join('')}</div></details>`;
}
function vtSectionHtml(sec) {
  return `<section class="card vt-sec" data-vt-sec="${esc(sec.id || '')}">
    <div class="vt-sec-hd"><h2>${esc(sec.name || '')}</h2></div>
    ${(sec.tickets || []).length ? `<div class="vt-tickets"><span class="caption" style="margin:0">${esc(t('vt_tickets'))}:</span>${
      sec.tickets.map(k => `<span class="tk">🐞 ${vtTicketSt(k.key)}${k.title ? ' · ' + esc(vtx(k.title)) : ''}</span>`).join('')}</div>` : ''}
    ${vtx(sec.risk) ? `<div class="vt-risk"><b>⚠ ${esc(t('vt_risk'))}:</b> ${vtText(vtx(sec.risk))}</div>` : ''}
    ${vtx(sec.context) ? `<p class="vt-ctx">${vtText(vtx(sec.context))}</p>` : ''}
    ${(sec.stats || []).length ? `<div class="stat-row">${sec.stats.map(st => `<div class="stat-tile ${esc(st.kind || '')}">
        <div class="label">${esc(vtx(st.label))}</div><div class="value">${esc(String(st.value ?? ''))}</div>
        <div class="sub">${esc(vtx(st.sub))}</div></div>`).join('')}</div>` : ''}
    ${vtList(sec.summary).length ? `<ul class="vt-sum">${vtList(sec.summary).map(x => `<li>${vtText(x)}</li>`).join('')}</ul>` : ''}
    ${vtTrackHtml(sec)}
    ${(sec.groups || []).map(g => vtGroupHtml(g, sec)).join('')}
  </section>`;
}
function renderVehicleTestPanel() {
  const panel = document.getElementById('panel-VehicleTest');
  if (!panel) return;
  const vt = RAW.vehicle_test;
  if (!vt) { panel.innerHTML = `<section class="card"><p class="caption">${esc(t('vt_empty'))}</p></section>`; return; }
  const open = new Set([...panel.querySelectorAll('details[open]')].map(d => d.dataset.vtKey));
  panel.innerHTML = `
    <div class="panel-lead vt-lead">
      <div><h2>${esc(t('vt_heading'))}</h2><p class="caption" style="margin:0">${esc(t('vt_caption', vt.updated || '—'))}</p></div>
      <div style="display:flex; gap:6px">
        <button type="button" class="btn small" data-vt-all="1">${esc(t('vt_expand'))}</button>
        <button type="button" class="btn small" data-vt-all="0">${esc(t('vt_collapse'))}</button>
      </div>
    </div>
    <section class="card">
      <h2>${esc(t('vt_summary'))}</h2>
      ${vtx(vt.risk) ? `<div class="vt-risk"><b>⚠ ${esc(t('vt_risk'))}:</b> ${vtText(vtx(vt.risk))}</div>` : ''}
      <ul class="vt-sum">${vtList(vt.summary).map(x => `<li>${vtText(x)}</li>`).join('')}</ul>
    </section>
    ${(vt.sections || []).map(vtSectionHtml).join('')}`;
  // Keep what was open across a language switch.
  panel.querySelectorAll('details').forEach((d, i) => { d.dataset.vtKey = String(i); if (open.has(String(i))) d.open = true; });
  if (!panel.dataset.vtBound) {
    panel.dataset.vtBound = '1';
    panel.addEventListener('click', e => {
      const go = e.target.closest('[data-vt-go]');
      if (go) {
        const it = [...panel.querySelectorAll('[data-vt-item]')].find(d => d.dataset.vtItem === go.dataset.vtGo);
        if (it) { it.closest('.vt-group').open = true; it.open = true; it.scrollIntoView({ block: 'center' }); }
        return;
      }
      const b = e.target.closest('[data-vt-all]');
      if (!b) return;
      panel.querySelectorAll('details').forEach(d => { d.open = b.dataset.vtAll === '1'; });
    });
  }
}

// --- Architecture Design tab --------------------------------------------------------
// Two files. design_topics.json is the content (topics, diagrams as data, checklist
// questions, issue and test-case mapping) and is written by hand; design_notes.json is
// what people tick and write on this tab, committed from the browser like the Q&A notes.
// Both are baked in at build time and re-read from the repo at load, so editing either
// one does not need a rebuild. Issue status and case results are looked up live from the
// Jira export and the round workbooks — neither is stored in the content.
const GITHUB_DS_PATH = 'design_notes.json';
let DESIGN = RAW.design_topics || null;
const DS_NOTES = Object.assign({ updated_at: null, updated_by: null, checks: {}, custom: {} }, RAW.design_notes || {});
const DS_VIEWS = ['topics', 'hot', 'checks', 'issues', 'cases', 'reqs'];
const DS_RQ_OPEN = new Set();   // requirement lists left open under the diagrams
const DS_UI = { sub: {}, rs: 'none', ro: '', view: 'topics', topic: 'A', open: false, hot: false, fail: false, edit: null, msg: '' };
try {
  const p = JSON.parse(localStorage.getItem('cpaaDesignTab') || '{}');
  if (DS_VIEWS.includes(p.view)) DS_UI.view = p.view;
  if (p.topic) DS_UI.topic = p.topic;
  if (p.sub && typeof p.sub === 'object') DS_UI.sub = p.sub;
} catch (err) { /* private mode */ }

function dsSubs() { return (DESIGN ? DESIGN.topics : []).flatMap(tp => tp.subs.map(sub => ({ tp, sub }))); }
function dsChecks(sub) {
  return sub.checks.concat((DS_NOTES.custom[sub.id] || []).map(c => ({ id: c.id, t: c.text, issues: [], who: '', custom: true })));
}
function dsState(id) { return DS_NOTES.checks[id] || {}; }
function dsCount(items) { return items.filter(c => dsState(c.id).done).length; }
function dsPrimary(tp) { return tp.subs.flatMap(sub => sub.issues); }
function dsSolved(k) { return !!dsTk(k).done; }
// A bug's subtasks are not in the bug export; subtasks.json lists them under their parent.
function dsSubtask(k) {
  for (const [p, list] of Object.entries(SUBTASKS)) { const x = list.find(q => q.k === k); if (x) return Object.assign({ parent: p }, x); }
  return null;
}
// Summary, assignee, priority and due date of any ticket the tab lists: ours, a subtask
// (with its parent's priority) or one of Harman's.
function dsTk(k) {
  const tk = ptTicket(k); if (tk) return tk;
  const s = dsSubtask(k);
  if (s) return { key: k, summary: s.t, assignee: s.a, due: s.due, done: s.cat === 'done', priority: (ptTicket(s.parent) || {}).priority || '' };
  const lb = (RAW.nr1lb || {})[k];
  return lb ? { key: k, summary: lb.t, assignee: lb.a, due: lb.due, done: lb.cat === 'done', priority: lb.pri } : {};
}
// Checklist items that mention an issue decide it, whichever subtopic they sit in.
function dsIssueChecks(k) { return dsSubs().flatMap(x => x.sub.checks).filter(c => c.issues.includes(k)); }
function dsDecided(k) { const cs = dsIssueChecks(k); return cs.length > 0 && cs.every(c => dsState(c.id).done); }
// Jira's Pre-Cert-AA / -CP / -iPod labels.
function dsPreCert(k) { return ((ptTicket(k) || {}).labels || []).filter(l => /^pre-?cert/i.test(l)); }
// "Discuss first": a main ticket of some subtopic that is tied to Pretest (the Pretest tab's
// own bug list, or a Pre-Cert label in Jira) or carries the "AA design" flag, until it is resolved or its design settled.
function dsPretest(k) { return ptAllBugs().some(b => b.key === k) || dsPreCert(k).length > 0; }
function dsHotWhy(k) {
  const su = dsSubtask(k);   // a subtask counts when its parent does
  if (dsSolved(k) || dsDecided(k) || !DESIGN.topics.some(tp => dsPrimary(tp).includes(k))) return [];
  return [bugFlagLabel(k) === 'AA design' && 'AA design', (dsPretest(k) || (su && dsPretest(su.parent))) && 'Pretest'].filter(Boolean);
}
function dsHot(k) { return dsHotWhy(k).length > 0; }
function dsFigKeys(d) { return [...new Set((d.steps || d.nodes).flatMap(x => x.m || []))]; }
function dsPins(x) { return (x.m || []).filter(dsHot); }
function dsPinSvg(k, cx, cy) {
  const txt = '★ ' + k.replace(/^NR1L[A-Z]*-/, '');
  return `<g class="pin"><title>${esc(k)}</title><rect x="${cx - 29}" y="${cy - 9}" width="58" height="18" rx="9"/><text x="${cx}" y="${cy}" dy=".35em" text-anchor="middle">${esc(txt)}</text></g>`;
}
function dsHotKeys() {
  const pr = ['Highest', 'High', 'Medium', 'Low', 'Lowest'], tk = dsTk;
  const rank = k => [dsHotWhy(k).includes('AA design') ? 0 : 1, (pr.indexOf(tk(k).priority) + 6) % 6, tk(k).due || '9999'];
  return DESIGN.topics.flatMap(dsPrimary).filter(dsHot).map(k => [k, rank(k)])
    .sort((a, b) => a[1][0] - b[1][0] || a[1][1] - b[1][1] || String(a[1][2]).localeCompare(String(b[1][2]))).map(x => x[0]);
}
function dsDesignBadge(k) {
  const cs = dsIssueChecks(k);
  if (!cs.length) return '—';
  const n = dsCount(cs);
  if (n === cs.length) return `<span class="badge done">${esc(t('ds_st_decided'))}</span>`;
  return n ? `<span class="badge progress">${esc(t('ds_st_part', n, cs.length))}</span>` : `<span class="badge todo">${esc(t('ds_st_open'))}</span>`;
}
function dsJiraBadge(k) { return jiraStatusBadge(k); }

// One mapping entry -> the case rows it stands for (an AA case runs wired and wireless).
function dsCaseRows(ref) {
  const plat = PRETEST_CASES && PRETEST_CASES.platforms && PRETEST_CASES.platforms[ref.p];
  if (!plat) return [];
  return plat.cases.filter(c => c.res !== 'N/A' && (ref.sec ? c.sec === ref.sec : c.id === ref.id));
}
function dsBadRes(c) { return c.res === 'Fail' || c.res === 'Block'; }
function dsAllCases() {
  const out = new Map();
  dsSubs().forEach(({ tp, sub }) => sub.cases.forEach(ref => dsCaseRows(ref).forEach(c => {
    const key = [ref.p, c.id, c.conn || ''].join('|');
    const row = out.get(key) || { p: ref.p, c, k: 'r', refs: [] };
    if (ref.k === 'd') row.k = 'd';
    row.refs.push({ tp, sub, ref });
    out.set(key, row);
  })));
  return [...out.values()].sort((a, b) => (a.k === b.k ? 0 : a.k === 'd' ? -1 : 1) || (dsBadRes(b.c) - dsBadRes(a.c)) ||
    a.p.localeCompare(b.p) || a.c.id.localeCompare(b.c.id, undefined, { numeric: true }));
}
function dsResBadges(rows) {
  if (!rows.length) return `<span class="badge unknown">${esc(t('ds_not_run'))}</span>`;
  return rows.map(c => `${c.conn && rows.length > 1 ? `<span class="caption">${esc(c.conn)}</span> ` : ''}${ptcResBadge(c.res)}`).join(' ');
}

// ---- diagrams: drawn from data, so they follow the theme and the language ----------
function dsTextW(str, px) {
  let w = 0;
  for (const ch of str) w += /[\u2e80-\uffef\u2460-\u24ff]/.test(ch) ? px : px * 0.56;
  return w;
}
function dsWrapTo(part, max, px) {
  const lines = [], toks = part.match(/[\u2e80-\uffef]|[^\s\u2e80-\uffef]+\s*|\s+/g) || [''];
  let cur = '';
  toks.forEach(tok => {
    if (cur && dsTextW((cur + tok).trimEnd(), px) > max && !/^[\u3001\u3002\uff0c\uff1a\uff1b\uff09\uff1f\uff01,.:;)?!]/.test(tok)) { lines.push(cur.trimEnd()); cur = tok.trimStart(); }
    else cur += tok;
  });
  return lines.concat(cur.trimEnd());
}
// Wrap, then even the lines out so the last one is not left with a single character.
function dsWrap(str, max, px) {
  return String(str).split('\n').flatMap(part => {
    const first = dsWrapTo(part, max, px);
    if (first.length < 2) return first;
    for (let m = dsTextW(part, px) / first.length; m < max; m += 6) {
      const got = dsWrapTo(part, m, px);
      if (got.length === first.length && got.every(l => dsTextW(l, px) <= max + px)) return got;
    }
    return first;
  });
}
function dsTextSvg(lines, x, y, lh, cls, anchor = 'middle') {
  const y0 = y - (lines.length - 1) * lh / 2;
  return `<text class="${cls}" text-anchor="${anchor}">` +
    lines.map((l, i) => `<tspan x="${x}" y="${(y0 + i * lh).toFixed(1)}" dy=".35em">${esc(l)}</tspan>`).join('') + '</text>';
}
function dsHead(x, y, dir, cls) {
  const p = { r: [[-8, -4.5], [-8, 4.5]], l: [[8, -4.5], [8, 4.5]], d: [[-4.5, -8], [4.5, -8]], u: [[-4.5, 8], [4.5, 8]] }[dir];
  return `<path class="ah ${cls}" d="M${x} ${y} L${x + p[0][0]} ${y + p[0][1]} L${x + p[1][0]} ${y + p[1][1]} Z"/>`;
}
function dsLabel(lines, x, y, cls) {
  if (!lines.length || !lines[0]) return '';
  const w = Math.max(...lines.map(l => dsTextW(l, 12))) + 8, h = lines.length * 15 + 2;
  return `<rect class="lbg" x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}"/>` + dsTextSvg(lines, x, y, 15, 'lb ' + cls);
}
function dsSeqSvg(d) {
  const nL = d.lanes.length, gap = nL >= 5 ? 205 : 235, pad = 95, W = pad * 2 + gap * (nL - 1), X = i => pad + i * gap;
  let y = 62, body = '';
  d.steps.forEach(st => {
    const k = st.k || '', pins = dsPins(st);
    if (pins.length) {
      const px = st.n !== undefined ? X(st.n) : Math.abs(st.t - st.f) > 1 ? X(st.f) + (st.t > st.f ? gap / 2 : -gap / 2) : (X(st.f) + X(st.t)) / 2;
      pins.forEach((p, i) => { body += dsPinSvg(p, px + (i - (pins.length - 1) / 2) * 64, y + 9); });
      y += 22;
    }
    if (st.n !== undefined) {
      const lines = dsWrap(vtx(st.l), 158, 12.5), h = lines.length * 17 + 14;
      body += `<rect class="bx ${k}" x="${X(st.n) - 88}" y="${y}" width="176" height="${h}" rx="5"/>` + dsTextSvg(lines, X(st.n), y + h / 2, 17, '');
      y += h + 14;
      return;
    }
    const a = X(st.f), b = X(st.t), right = b > a, lines = dsWrap(vtx(st.l), Math.abs(b - a) - 26, 12);
    const ly = y + lines.length * 15 + 6;
    // Beside the first lane gap, not across the middle, so a label never sits on a lifeline.
    const mid = Math.abs(st.t - st.f) > 1 ? a + (right ? gap / 2 : -gap / 2) : (a + b) / 2;
    const use = Math.abs(st.t - st.f) > 1 ? dsWrap(vtx(st.l), gap - 26, 12) : lines;
    const yy = y + use.length * 15 + 6;
    body += dsTextSvg(use, mid, y + use.length * 7.5, 15, 'lb ' + (k === 'bad' ? 'bad' : ''));
    body += `<path class="ln ${k}" d="M${a} ${yy} L${b + (right ? -7 : 7)} ${yy}"/>` + dsHead(b, yy, right ? 'r' : 'l', k);
    y = Math.max(yy, use === lines ? ly : yy) + 16;
  });
  const H = y + 6;
  const heads = d.lanes.map((l, i) => {
    const name = dsWrap(vtx(l), 140, 13);
    return `<line class="life" x1="${X(i)}" y1="46" x2="${X(i)}" y2="${H}"/><rect class="bx key" x="${X(i) - 74}" y="6" width="148" height="40" rx="6"/>` +
      dsTextSvg(name, X(i), 26, 16, '');
  }).join('');
  return { W, H, svg: heads + body };
}
function dsFlowSvg(d) {
  const cw = d.cw || 210, bw = Math.min(cw - 58, 176), cols = Math.max(...d.nodes.map(x => x.c)) + 1, rows = Math.max(...d.nodes.map(x => x.r)) + 1;
  const N = {};
  d.nodes.forEach(x => { const lines = dsWrap(vtx(x.t), bw - 20, 13); N[x.id] = { x, lines, h: Math.max(x.h || 44, lines.length * 18 + 16), w: bw }; });
  // Row height follows its tallest box, plus room for the edge labels between rows.
  const rh = [], ry = [];
  for (let r = 0; r < rows; r++) rh.push(Math.max(44, ...d.nodes.filter(x => x.r === r).map(x => N[x.id].h)));
  let y = 16;
  for (let r = 0; r < rows; r++) { ry.push(y + rh[r] / 2); y += rh[r] + 52; }
  const W = cols * cw + 10, H = y - 52 + 14;
  Object.values(N).forEach(m => { m.cx = m.x.c * cw + cw / 2 + 5; m.cy = ry[m.x.r]; });
  let lines = '', labels = '';
  d.edges.forEach(ed => {
    if (ed.k === 'none') return;
    const a = N[ed.f], b = N[ed.t], k = ed.k || '', o = ed.o || 0, txt = vtx(ed.l);
    const lab = max => txt ? dsWrap(txt, max, 12) : [];
    let p, dir, lx, ly, back, max;
    if (a.x.r === b.x.r && a.x.c !== b.x.c) {
      const rt = b.cx > a.cx, x1 = a.cx + (rt ? a.w / 2 : -a.w / 2), x2 = b.cx + (rt ? -b.w / 2 : b.w / 2), yy = a.cy + o;
      p = [[x1, yy], [x2, yy]]; dir = rt ? 'r' : 'l'; back = rt ? 'l' : 'r';
      lx = (x1 + x2) / 2; max = Math.abs(x2 - x1) - 8; const l = lab(max);
      ly = l.length * 15 > 16 || dsTextW(txt, 12) > Math.abs(x2 - x1) - 26 ? yy - l.length * 7.5 - 6 : yy - 11;
      labels += l.length ? dsTextSvg(l, lx, ly, 15, 'lb ' + k) : '';
    } else if (a.x.c === b.x.c) {
      const dn = b.cy > a.cy, y1 = a.cy + (dn ? a.h / 2 : -a.h / 2), y2 = b.cy + (dn ? -b.h / 2 : b.h / 2), xx = a.cx + o;
      p = [[xx, y1], [xx, y2]]; dir = dn ? 'd' : 'u'; back = dn ? 'u' : 'd';
      labels += dsLabel(lab(cw - 16), xx, (y1 + y2) / 2 - 2, k);
    } else {
      const rt = b.cx > a.cx, dn = b.cy > a.cy;
      if (ed.m === 'h') {             // out of the side, into the top / bottom
        const x1 = a.cx + (rt ? a.w / 2 : -a.w / 2), y2 = b.cy + (dn ? -b.h / 2 : b.h / 2);
        p = [[x1, a.cy], [b.cx, a.cy], [b.cx, y2]]; dir = dn ? 'd' : 'u'; back = rt ? 'l' : 'r';
        labels += dsLabel(lab(cw - 30), b.cx, (a.cy + y2) / 2, k);
      } else if (ed.m === 's') {      // back along the other elbow: side of a, bottom / top of b
        const x1 = a.cx + (rt ? a.w / 2 : -a.w / 2), y2 = b.cy + (dn ? -b.h / 2 : b.h / 2);
        const xb = b.cx + (rt ? -1 : 1) * b.w / 4;
        p = [[x1, a.cy], [xb, a.cy], [xb, y2]]; dir = dn ? 'd' : 'u'; back = rt ? 'l' : 'r';
        labels += dsLabel(lab(cw), (x1 + xb) / 2, a.cy, k);
      } else if (ed.m === 'v' && !d.edges.some(q => q.m === 's')) {   // down first, along the gap, then in
        const y1 = a.cy + (dn ? a.h / 2 : -a.h / 2), y2 = b.cy + (dn ? -b.h / 2 : b.h / 2), my = (y1 + y2) / 2;
        p = [[a.cx + o, y1], [a.cx + o, my], [b.cx, my], [b.cx, y2]]; dir = dn ? 'd' : 'u'; back = dn ? 'u' : 'd';
        labels += dsLabel(lab(cw), (a.cx + b.cx) / 2, my, k);
      } else if (ed.m === 'v') {      // side of a to the side of b, through the column gap
        const x1 = a.cx + (rt ? a.w / 2 : -a.w / 2), x2 = b.cx + (rt ? -b.w / 2 : b.w / 2), mx = (x1 + x2) / 2;
        p = [[x1, a.cy + (dn ? 8 : -8)], [mx, a.cy + (dn ? 8 : -8)], [mx, b.cy + (dn ? -9 : 9)], [x2, b.cy + (dn ? -9 : 9)]]; dir = rt ? 'r' : 'l'; back = rt ? 'l' : 'r';
        labels += dsLabel(lab(cw), mx, (a.cy + b.cy) / 2, k);
      } else {                        // between the rows: bottom of a to the top of b
        const y1 = a.cy + (dn ? a.h / 2 : -a.h / 2), y2 = b.cy + (dn ? -b.h / 2 : b.h / 2), off = (rt ? 1 : -1) * 22;
        const my = dn ? y2 - 26 : y2 + 26;
        p = [[a.cx + off, y1], [a.cx + off, my], [b.cx - off, my], [b.cx - off, y2]]; dir = dn ? 'd' : 'u'; back = dn ? 'u' : 'd';
        labels += dsLabel(lab(cw), (a.cx + b.cx) / 2, my, k);
      }
    }
    const head = p[p.length - 1], tail = p[0];
    lines += `<path class="ln ${k}" d="${p.map((q, i) => (i ? 'L' : 'M') + q[0].toFixed(1) + ' ' + q[1].toFixed(1)).join(' ')}"/>` +
      dsHead(head[0], head[1], dir, k) + (ed.both ? dsHead(tail[0], tail[1], back, k) : '');
  });
  const boxes = Object.values(N).map(m => {
    const L = m.cx - m.w / 2, T = m.cy - m.h / 2, R = L + m.w, B = T + m.h;
    const shape = m.x.k === 'q'
      ? `<path class="bx q" d="M${L + 10} ${T} L${R - 10} ${T} L${R} ${m.cy} L${R - 10} ${B} L${L + 10} ${B} L${L} ${m.cy} Z"/>`
      : `<rect class="bx ${m.x.k}" x="${L}" y="${T}" width="${m.w}" height="${m.h}" rx="${m.x.k === 'start' ? 20 : 6}"/>`;
    return shape + dsTextSvg(m.lines, m.cx, m.cy, 18, '') + dsPins(m.x).map((p, i) => dsPinSvg(p, i ? R - 25 : L + 25, T - 2)).join('');
  }).join('');
  return { W, H, svg: lines + labels + boxes };
}
function dsPeople(ids) {
  return ids.map(id => (DESIGN.people || {})[id]).filter(Boolean).map(p => `<span class="ds-pp"><b>${esc(p.n)}</b> ${esc(vtx(p.r))}</span>`).join('');
}
// Everyone the topic's diagrams need, most often needed first ("if needed" people left out).
function dsTopicPeople(tp) {
  const n = new Map();
  tp.subs.forEach(s => s.diagrams.forEach(d => (d.who || []).forEach(id => n.set(id, (n.get(id) || 0) + 1))));
  return [...n].sort((a, b) => b[1] - a[1]).map(x => (DESIGN.people || {})[x[0]]).filter(Boolean);
}
function dsPplHtml(d) {
  if (!(d.who || []).length) return '';
  return `<div class="ds-ppl" title="${esc(t('ds_ppl_tip'))}"><span class="h">👥 ${esc(t('ds_ppl'))}</span>${dsPeople(d.who)}` +
    ((d.opt || []).length ? `<span class="h opt">${esc(t('ds_ppl_opt'))}</span><span class="opt">${dsPeople(d.opt)}</span>` : '') + '</div>';
}
// Requirements (DESIGN.reqs): each item lists where it is drawn, m: [{s: subtopic, f: diagram,
// at: step or node, miss: what the diagram leaves out}]. No m means no diagram covers it yet.
function dsReqItems() { return (DESIGN.reqs || {}).items || []; }
function dsReqState(r) { return !(r.m || []).length ? 'none' : r.m.some(e => !e.miss) ? 'full' : 'part'; }
function dsReqOwner(r) { return `<span class="badge ds-own ${esc(r.o)}">${esc(r.o === 'Shared' ? 'CMS + DMS' : r.o)}</span>`; }
function dsStepText(d, at) {
  if (at == null) return '';
  const x = d.type === 'seq' ? d.steps[at] : d.nodes.find(n => n.id === at);
  return x ? vtx(d.type === 'seq' ? x.l : x.t).replace(/\n/g, ' ') : '';
}
function dsFigReqs(sub, i) {
  const rows = dsReqItems().flatMap(r => (r.m || []).filter(e => e.s === sub.id && e.f === i).map(e => ({ r, e })));
  if (!rows.length) return '';
  const part = rows.filter(x => x.e.miss).length, key = sub.id + '|' + i;
  return `<details class="ds-rq" data-ds-rq="${esc(key)}"${DS_RQ_OPEN.has(key) ? ' open' : ''}><summary>${esc(t('ds_rq_fig', rows.length, part))}</summary>
    <div class="ds-wrap"><table class="ds-tbl"><thead><tr><th>ID</th><th>${esc(t('ds_rq_owner'))}</th><th class="w">${esc(t('ds_rq_step'))}</th><th>${esc(t('ds_rq_text'))}</th></tr></thead><tbody>${rows.map(({ r, e }) => `<tr>
      <td class="k"><b>${esc(r.id)}</b><br><span class="caption">${esc(DESIGN.reqs.groups[r.g].doc)}</span></td><td class="k">${dsReqOwner(r)}</td>
      <td class="w">${esc(dsStepText(sub.diagrams[i], e.at) || t('ds_rq_nostep'))}${e.miss ? `<div class="ds-miss">⚠ ${esc(vtx(e.miss))}</div>` : ''}</td><td>${esc(r.t)}</td></tr>`).join('')}</tbody></table></div></details>`;
}
function dsFigHtml(d, sub, i) {
  const g = d.type === 'seq' ? dsSeqSvg(d) : dsFlowSvg(d);
  const hot = dsFigKeys(d).filter(dsHot);
  return `<div class="ds-fig${hot.length ? ' hot' : ''}"><div class="cap"><span>${esc(vtx(d.title))}</span><span class="ds-basis ${esc(d.basis)}">${esc(t('ds_b_' + d.basis))}</span>
      ${hot.length ? `<span class="badge ds-hot">${esc(t('ds_hot'))}</span>` + hot.map(k => `<span class="caption">${vtTicket(k)} ${esc(dsHotWhy(k).join(' + '))}</span>`).join('') : ''}</div>${dsPplHtml(d)}
    <div class="cv"><svg role="img" aria-label="${esc(vtx(d.title))}" viewBox="0 0 ${g.W} ${Math.ceil(g.H)}" width="${g.W}">${g.svg}</svg></div>
    ${d.note ? `<p class="note">${vtText(vtx(d.note))}</p>` : ''}${sub ? dsFigReqs(sub, i) : ''}</div>`;
}

// ---- pieces shared by the views ----------------------------------------------------
function dsCheckHtml(c, sub) {
  const st = dsState(c.id), editing = DS_UI.edit === c.id;
  const day = st.at ? new Date(new Date(st.at).getTime() + 8 * 3600000).toISOString().slice(0, 10) : '';
  return `<li class="${st.done ? 'done' : ''}"><input type="checkbox" id="ds-ck-${esc(c.id)}" data-ds-check="${esc(c.id)}"${st.done ? ' checked' : ''}>
    <div><label class="txt" for="ds-ck-${esc(c.id)}">${esc(vtx(c.t))}</label>
      <div class="mt">${c.issues.some(dsHot) && !st.done ? `<span class="badge ds-hot">${esc(t('ds_hot'))}</span>` : ''}${c.issues.map(k => `<span>${vtTicket(k)} ${dsJiraBadge(k)}</span>`).join('')}
        ${c.who ? `<span>${esc(t('ds_owner', c.who))}</span>` : ''}
        ${st.done ? `<span>✓ ${esc(t('ds_by', st.by || '?', day))}</span>` : ''}
        ${editing ? '' : `<button type="button" class="ds-lk" data-ds-edit="${esc(c.id)}">${esc(t(st.note ? 'ds_edit_note' : 'ds_add_note'))}</button>`}
        ${c.custom ? `<button type="button" class="ds-lk" data-ds-del="${esc(c.id)}" data-ds-sub="${esc(sub.id)}">${esc(t('ds_del'))}</button>` : ''}</div>
      ${editing ? `<div class="ds-edit"><textarea rows="2" data-ds-note="${esc(c.id)}" aria-label="${esc(t('ds_note_ph'))}" placeholder="${esc(t('ds_note_ph'))}">${esc(st.note || '')}</textarea>
          <button type="button" class="btn small primary" data-ds-note-save="${esc(c.id)}">${esc(t('ds_save'))}</button>
          <button type="button" class="btn small" data-ds-note-cancel="1">${esc(t('ds_cancel'))}</button></div>`
        : (st.note ? `<div class="cc">${vtText(st.note)}</div>` : '')}
    </div></li>`;
}
function dsIssueRow(k, role, where) {
  const tk = dsTk(k);
  return `<tr><td class="k">${vtTicket(k)}${dsHot(k) ? ` <span class="badge ds-hot" title="${esc(t('ds_hot') + ': ' + dsHotWhy(k).join(' + '))}">★</span>` : ''}</td>${where === undefined ? `<td class="k">${esc(role)}</td>` : `<td class="w">${where}</td>`}
    <td class="k">${dsJiraBadge(k)}</td><td class="k">${dsDesignBadge(k)}</td>
    <td>${esc(tk.assignee || '')}</td><td>${esc(tk.summary || t('ds_unknown'))}</td></tr>`;
}
function dsIssueTable(rows, second) {
  return `<div class="ds-wrap"><table class="ds-tbl"><thead><tr><th>Key</th><th>${esc(second)}</th><th>${esc(t('ds_th_status'))}</th>
    <th>${esc(t('ds_th_design'))}</th><th>${esc(t('th_assignee'))}</th><th>${esc(t('th_summary'))}</th></tr></thead><tbody>${rows}</tbody></table></div>`;
}
function dsKindBadge(k) { return `<span class="badge ${k === 'd' ? 'todo' : 'ds-kind-r'}">${esc(t('ds_kind_' + k))}</span>`; }
function dsSubCases(sub) {
  if (!sub.cases.length) return `<p class="caption">${esc(t('ds_no_case'))}</p>`;
  return `<div class="ds-wrap"><table class="ds-tbl"><thead><tr><th>${esc(t('ds_th_case'))}</th><th>${esc(t('ds_th_kind'))}</th><th>${esc(t('ds_th_result'))}</th>
    <th>${esc(t('ds_th_why'))}</th></tr></thead><tbody>${sub.cases.map(ref => {
      const rows = dsCaseRows(ref);
      const res = ref.sec
        ? ['Pass', 'Fail', 'Block', 'Not executed'].map(r => [r, rows.filter(c => c.res === r).length]).filter(x => x[1]).map(([r, n]) => `${ptcResBadge(r)} ${n}`).join(' ')
        : dsResBadges(rows);
      const title = rows.length && rows[0].title ? ' · ' + rows[0].title : '';
      return `<tr><td><b>${ref.p} ${esc(ref.sec || ref.id)}</b>${esc(ref.sec ? ' · ' + t('ds_sec_all', rows.length) : title)}</td>
        <td class="k">${dsKindBadge(ref.k)}</td><td class="k">${res}</td><td>${esc(vtx(ref.why))}</td></tr>`;
    }).join('')}</tbody></table></div><p class="caption" style="margin:6px 0 0">${esc(t('ds_kind_hint'))}</p>`;
}
function dsSubHtml(sub) {
  const cs = dsChecks(sub);
  const issues = sub.issues.map(k => dsIssueRow(k, t('ds_primary'))).join('') + sub.related.map(k => dsIssueRow(k, t('ds_related'))).join('');
  return `<section class="card ds-sub" id="ds-${esc(sub.id)}"><h2>${esc(sub.id)} ${esc(vtx(sub.name))}
      <span class="badge ${cs.length && dsCount(cs) === cs.length ? 'done' : 'progress'}">${esc(t('ds_m_checks', dsCount(cs), cs.length))}</span></h2>
    ${sub.diagrams.map((d, i) => dsFigHtml(d, sub, i)).join('')}
    <h3>${esc(t('ds_h_checks'))}</h3><ul class="ds-ck">${cs.map(c => dsCheckHtml(c, sub)).join('')}</ul>
    <div class="ds-add"><input type="text" data-ds-add-input="${esc(sub.id)}" aria-label="${esc(t('ds_add_ph'))}" placeholder="${esc(t('ds_add_ph'))}">
      <button type="button" class="btn small" data-ds-add="${esc(sub.id)}">${esc(t('ds_add'))}</button></div>
    ${issues ? `<h3>${esc(t('ds_h_issues'))}</h3>${dsIssueTable(issues, t('ds_th_kind'))}` : ''}
    <h3>${esc(t('ds_h_cases'))}</h3>${dsSubCases(sub)}
    <h3>${esc(t('ds_h_reqs'))}</h3><ul class="ds-reqs">${sub.reqs.map(r => `<li><b>${vtText(r[0])}</b>${esc(vtx(r[1]))}</li>`).join('')}</ul>
  </section>`;
}
function dsGo(tp, sub) { return `<button type="button" class="ds-lk" data-ds-go="${esc(tp.id)}|${esc(sub.id)}">${esc(sub.id)} ${esc(vtx(sub.name))}</button>`; }

function dsViewTopics() {
  const cur = DESIGN.topics.find(x => x.id === DS_UI.topic) || DESIGN.topics[0];
  return `<div class="ds-topics">${DESIGN.topics.map(tp => {
      const cs = tp.subs.flatMap(dsChecks), ks = dsPrimary(tp), n = dsCount(cs), ppl = dsTopicPeople(tp);
      return `<button type="button" class="ds-topic${tp === cur ? ' on' : ''}" data-ds-topic="${esc(tp.id)}" aria-pressed="${tp === cur}"><b>${esc(tp.id)} ${esc(vtx(tp.name))}${ks.some(dsHot) ? `<span class="badge ds-hot">${esc(t('ds_hot_n', ks.filter(dsHot).length))}</span>` : ''}</b>
        <div class="trace-meter"><div style="width:${cs.length ? n / cs.length * 100 : 0}%"></div></div>
        <div class="m"><span>${esc(t('ds_m_checks', n, cs.length))}</span><span>${esc(t('ds_m_issues', ks.filter(dsSolved).length, ks.length))}</span></div>
        ${ppl.length ? `<div class="pp" title="${esc(t('ds_ppl') + ': ' + ppl.map(p => p.n + ' (' + vtx(p.r) + ')').join(', '))}">👥 ${ppl.map(p => `<span>${esc(p.n)}</span>`).join(' · ')}</div>` : ''}</button>`;
    }).join('')}</div>
    <p class="ds-goal">${esc(vtx(cur.goal))}</p>${dsSubTabs(cur)}${dsSubHtml(dsCurSub(cur))}`;
}
// One subtopic at a time; the row of tabs shows the others without scrolling.
function dsCurSub(tp) { return tp.subs.find(s => s.id === DS_UI.sub[tp.id]) || tp.subs[0]; }
function dsSubTabs(tp) {
  const cur = dsCurSub(tp);
  return `<div class="ds-subs">${tp.subs.map(s => {
    const cs = dsChecks(s), hot = s.issues.filter(dsHot).length;
    return `<button type="button" class="ds-subtab${s === cur ? ' on' : ''}" data-ds-sub-tab="${esc(tp.id)}|${esc(s.id)}" aria-pressed="${s === cur}"><b>${esc(s.id)}</b> ${esc(vtx(s.name))}
      <span class="caption">${dsCount(cs)}/${cs.length}</span>${hot ? `<span class="badge ds-hot">★ ${hot}</span>` : ''}</button>`;
  }).join('')}</div>`;
}
function dsViewHot() {
  const rows = dsHotKeys().map(k => {
    const tk = dsTk(k), f = BUG_FLAGS[k];
    const why = dsHotWhy(k).map(w => w === 'AA design' ? `<b>AA design</b>${f && f.note ? '<br><span class="caption">' + esc(f.note) + '</span>' : ''}`
      : `<b>Pretest</b>${dsHotCases(k)}`).join('<br>');
    const figs = dsSubs().flatMap(({ tp, sub }) => sub.diagrams.map((d, i) => ({ tp, sub, d, i }))).filter(x => dsFigKeys(x.d).includes(k))
      .map(x => `<button type="button" class="ds-lk" data-ds-go="${esc(x.tp.id)}|${esc(x.sub.id)}|${x.i}">${esc(x.sub.id)} ${esc(vtx(x.d.title))}</button>`).join('<br>');
    return `<tr><td class="k">${vtTicket(k)}</td><td class="w">${figs}</td><td class="w">${why}</td><td class="k">${esc(tk.priority || '')}</td><td class="k">${esc(tk.due || '—')}</td>
      <td class="k">${dsJiraBadge(k)}</td><td class="k">${dsDesignBadge(k)}</td><td>${esc(tk.assignee || '')}</td><td>${esc(tk.summary || '')}</td></tr>`;
  }).join('');
  return `<section class="card ds-sub"><h2>${esc(t('ds_hot'))}</h2><p class="caption" style="margin-bottom:8px">${esc(t('ds_hot_hint'))}</p>
    ${rows ? `<div class="ds-wrap"><table class="ds-tbl"><thead><tr><th>Key</th><th>${esc(t('ds_th_fig'))}</th><th>${esc(t('ds_th_hotwhy'))}</th><th>${esc(t('ds_th_prio'))}</th><th>${esc(t('ds_th_due'))}</th>
      <th>${esc(t('ds_th_status'))}</th><th>${esc(t('ds_th_design'))}</th><th>${esc(t('th_assignee'))}</th><th>${esc(t('th_summary'))}</th></tr></thead><tbody>${rows}</tbody></table></div>` : `<p>${esc(t('ds_hot_none'))}</p>`}</section>`;
}
// The case ids a ticket's title names, e.g. [Facets-4B10B] or [PCTS-B7/B8].
function dsHotCases(k) {
  const su = dsSubtask(k);
  if (su) return dsHotCases(su.parent) + ' ' + esc(t('ds_subtask_of', su.parent.replace(/^NR1LT-/, '')));
  const ids = [...((ptTicket(k) || {}).summary || '').matchAll(/(?:facets?|pcts)-\s*([A-Z0-9/]+)/gi)].map(m => m[1]);
  return ' ' + esc((ids.length ? ids : dsPreCert(k)).join('、'));
}
function dsViewChecks() {
  const body = dsSubs().map(({ tp, sub }) => {
    const all = dsChecks(sub), cs = all.filter(c => (!DS_UI.open || !dsState(c.id).done) && (!DS_UI.hot || c.issues.some(dsHot)));
    return cs.length ? `<h3>${dsGo(tp, sub)} <span class="caption">${esc(t('ds_m_checks', dsCount(all), all.length))}</span></h3><ul class="ds-ck">${cs.map(c => dsCheckHtml(c, sub)).join('')}</ul>` : '';
  }).join('');
  return `<section class="card ds-sub"><h2>${esc(t('ds_v_checks'))}</h2>
    <label class="caption"><input type="checkbox" data-ds-f="open"${DS_UI.open ? ' checked' : ''}> ${esc(t('ds_f_open'))}</label>
    <label class="caption" style="margin-left:14px"><input type="checkbox" data-ds-f="hot"${DS_UI.hot ? ' checked' : ''}> ${esc(t('ds_f_hot'))}</label>${body}</section>`;
}
function dsViewIssues() {
  const main = dsSubs().flatMap(({ tp, sub }) => sub.issues.map(k => dsIssueRow(k, '', dsGo(tp, sub)))).join('');
  const rel = new Map();
  dsSubs().forEach(({ tp, sub }) => sub.related.forEach(k => { if (!dsSubs().some(x => x.sub.issues.includes(k))) rel.set(k, (rel.get(k) || []).concat(dsGo(tp, sub))); }));
  const ex = (DESIGN.excluded || []).map(x => `<li>${vtTicket(x.key)} ${dsJiraBadge(x.key)} ${esc(vtx(x.why))}</li>`).join('');
  return `<section class="card ds-sub"><h2>${esc(t('ds_v_issues'))}</h2>${dsIssueTable(main, t('ds_th_topic'))}
    <h3>${esc(t('ds_related'))}</h3>${dsIssueTable([...rel].map(([k, w]) => dsIssueRow(k, '', w.join('<br>'))).join(''), t('ds_th_topic'))}
    ${ex ? `<h3>${esc(t('ds_excluded'))}</h3><ul class="ds-reqs">${ex}</ul>` : ''}</section>`;
}
function dsViewReqs() {
  const all = dsReqItems(), n = s => all.filter(r => dsReqState(r) === s).length;
  const shown = all.filter(r => (DS_UI.rs === 'all' || dsReqState(r) === DS_UI.rs) && (!DS_UI.ro || r.o === DS_UI.ro));
  const chip = (k, v, label, on) => `<button type="button" class="chip ds-chip${on ? ' active' : ''}" data-ds-r="${k}|${v}" aria-pressed="${on}">${esc(label)}</button>`;
  const where = r => (r.m || []).map(e => {
    const x = dsSubs().find(q => q.sub.id === e.s); if (!x) return '';
    const d = x.sub.diagrams[e.f], step = dsStepText(d, e.at);
    return `<div><button type="button" class="ds-lk" data-ds-go="${esc(x.tp.id)}|${esc(e.s)}|${e.f}">${esc(e.s)} ${esc(vtx(d.title))}</button>${step ? `<br><span class="caption">${esc(step)}</span>` : ''}${e.miss ? `<div class="ds-miss">⚠ ${esc(vtx(e.miss))}</div>` : ''}</div>`;
  }).join('');
  const body = (DESIGN.reqs || { groups: [] }).groups.map((gr, i) => {
    const rows = shown.filter(r => r.g === i); if (!rows.length) return '';
    const un = rows.some(r => dsReqState(r) === 'none');
    return `<h3>${esc(gr.doc)} · ${esc(vtx(gr.name))} <span class="caption">(${rows.length})</span></h3>${un && gr.hint ? `<p class="caption ds-hint">💡 ${esc(t('ds_rq_hint'))}${esc(vtx(gr.hint))}</p>` : ''}
      <div class="ds-wrap"><table class="ds-tbl ds-rqt"><thead><tr><th>ID</th><th>${esc(t('ds_rq_owner'))}</th><th>${esc(t('ds_rq_text'))}</th><th class="w">${esc(t('ds_th_fig'))}</th></tr></thead><tbody>${rows.map(r => `<tr>
        <td class="k"><b>${esc(r.id)}</b></td><td class="k">${dsReqOwner(r)}</td><td>${esc(r.t)}${r.v ? `<details class="ds-ver"><summary>${esc(t('ds_rq_code'))}</summary>${esc(r.v)}</details>` : ''}</td>
        <td class="w">${where(r) || `<span class="badge todo">${esc(t('ds_rq_none'))}</span>`}</td></tr>`).join('')}</tbody></table></div>`;
  }).join('');
  return `<section class="card ds-sub"><h2>${esc(t('ds_v_reqs', 0, n('none')))}</h2><p class="caption" style="margin-bottom:8px">${esc(t('ds_rq_caption', (DESIGN.reqs || {}).source || '', all.length))}</p>
    <div class="chip-row">${['none', 'part', 'full', 'all'].map(s => chip('rs', s, t('ds_rq_s_' + s, s === 'all' ? all.length : n(s)), DS_UI.rs === s)).join('')}</div>
    <div class="chip-row">${['', 'DMS', 'CMS', 'Shared'].map(o => chip('ro', o, o === '' ? t('ds_rq_allown') : o === 'Shared' ? 'CMS + DMS' : o, DS_UI.ro === o)).join('')}</div>
    ${body || `<p>${esc(t('ds_rq_empty'))}</p>`}</section>`;
}
function dsViewCases() {
  const rows = dsAllCases().filter(r => !DS_UI.fail || dsBadRes(r.c));
  return `<section class="card ds-sub"><h2>${esc(t('ds_v_cases'))}</h2><p class="caption" style="margin-bottom:8px">${esc(t('ds_kind_hint'))}</p>
    <label class="caption"><input type="checkbox" data-ds-f="fail"${DS_UI.fail ? ' checked' : ''}> ${esc(t('ds_f_fail'))}</label>
    <div class="ds-wrap"><table class="ds-tbl"><thead><tr><th>${esc(t('ds_th_case'))}</th><th>${esc(t('ds_th_kind'))}</th><th>${esc(t('ds_th_result'))}</th>
      <th class="w">Bug</th><th class="w">${esc(t('ds_th_topic'))}</th></tr></thead><tbody>${rows.map(r => `<tr>
        <td><b>${r.p} ${esc(r.c.id)}</b>${r.c.conn ? ` <span class="caption">${esc(r.c.conn)}</span>` : ''}${r.c.title ? ' · ' + esc(r.c.title) : ''}</td>
        <td class="k">${dsKindBadge(r.k)}</td><td class="k">${ptcResBadge(r.c.res)}</td>
        <td>${(r.c.bugs || []).filter(k => /^NR1L/.test(k)).map(ptBugRef).join(' ')}</td>
        <td class="w">${[...new Set(r.refs.map(x => dsGo(x.tp, x.sub)))].join('<br>')}</td></tr>`).join('')}</tbody></table></div></section>`;
}

function renderDesignPanel() {
  const panel = document.getElementById('panel-Design');
  if (!panel) return;
  if (!DESIGN) { panel.innerHTML = `<section class="card"><p class="caption">${esc(t('ds_empty'))}</p></section>`; return; }
  const checks = dsSubs().flatMap(x => dsChecks(x.sub)), keys = DESIGN.topics.flatMap(dsPrimary), cases = dsAllCases();
  const done = dsCount(checks), hotN = keys.filter(dsHot).length, reqN = dsReqItems().filter(r => dsReqState(r) === 'none').length;
  const tile = (l, v, sub) => `<div class="stat-tile"><div class="label">${esc(l)}</div><div class="value">${esc(v)}</div><div class="sub">${esc(sub)}</div></div>`;
  const draw = { topics: dsViewTopics, hot: dsViewHot, checks: dsViewChecks, issues: dsViewIssues, cases: dsViewCases, reqs: dsViewReqs }[DS_UI.view];
  panel.innerHTML = `<div class="panel-lead"><h2>${esc(t('ds_heading'))}</h2><p>${esc(t('ds_caption', vtx(DESIGN.scope), DESIGN.updated || '—'))}</p></div>
    <div class="stat-row">
      ${tile(t('ds_t_checks'), `${done}/${checks.length}`, t('ds_t_checks_sub', checks.length - done))}
      ${tile(t('ds_t_decided'), `${keys.filter(dsDecided).length}/${keys.length}`, t('ds_t_decided_sub'))}
      ${tile(t('ds_t_solved'), `${keys.filter(dsSolved).length}/${keys.length}`, t('ds_t_solved_sub'))}
      ${tile(t('ds_t_cases'), String(cases.length), t('ds_t_cases_sub', cases.filter(r => dsBadRes(r.c)).length))}
    </div>
    <div class="chip-row ds-views">${DS_VIEWS.map(v => `<button type="button" class="chip ds-chip${v === DS_UI.view ? ' active' : ''}" data-ds-view="${v}" aria-pressed="${v === DS_UI.view}">${esc(t('ds_v_' + v, hotN, reqN))}</button>`).join('')}
      <span class="ds-status" id="dsStatus" role="status">${esc(DS_UI.msg)}</span></div>${draw()}`;
  dsWire(panel);
}
function dsStatus(msg) { DS_UI.msg = msg; const el = document.getElementById('dsStatus'); if (el) el.textContent = msg; }

// Text typed into the add box or an open conclusion survives a redraw caused by a save.
function dsRedraw() {
  const panel = document.getElementById('panel-Design');
  const keep = [...panel.querySelectorAll('[data-ds-add-input], [data-ds-note]')].map(el => [el.dataset.dsAddInput ? 'dsAddInput' : 'dsNote', el.dataset.dsAddInput || el.dataset.dsNote, el.value]);
  const act = document.activeElement && panel.contains(document.activeElement) ? document.activeElement.dataset.dsCheck : null;
  renderDesignPanel();
  keep.forEach(([a, id, v]) => {
    const el = [...panel.querySelectorAll('[data-ds-add-input], [data-ds-note]')].find(x => x.dataset[a] === id);
    if (el) el.value = v;
  });
  if (act) { const el = document.getElementById('ds-ck-' + act); if (el) el.focus({ preventScroll: true }); }
}

// ---- saving ------------------------------------------------------------------------
// `apply` changes {checks, custom} as they stand on GitHub right now. Saves are queued so
// two quick ticks do not race each other, and a 409 (someone else saved in between) is
// retried on the fresh copy.
let DS_QUEUE = Promise.resolve();
function dsCommit(apply) {
  const run = DS_QUEUE.then(() => dsCommitNow(apply));
  DS_QUEUE = run.catch(() => false);
  return run;
}
async function dsCommitNow(apply) {
  const token = getGithubToken(false);
  if (!token) { alert(t('ds_need_token')); return false; }
  dsStatus(t('ds_saving'));
  const api = `https://api.github.com/repos/${GITHUB_REPO}/contents/${GITHUB_DS_PATH}`;
  try {
    for (let attempt = 0; ; attempt++) {
      const got = await fetch(api + '?ref=main&t=' + Date.now(), { headers: ghHeaders(token), cache: 'no-store' });
      let sha, base = DS_NOTES;
      if (got.ok) {
        const meta = await got.json();
        sha = meta.sha;
        // An unreadable file must stop the save: writing over it would erase everyone's ticks.
        base = JSON.parse(decodeURIComponent(escape(atob((meta.content || '').replace(/\n/g, '')))));
      } else if (got.status !== 404) throw new Error(ghErr('GET', got.status));
      const next = { checks: JSON.parse(JSON.stringify(base.checks || {})), custom: JSON.parse(JSON.stringify(base.custom || {})) };
      apply(next);
      const payload = Object.assign({ updated_at: new Date().toISOString(), updated_by: traceUserName(false) || t('notes_meta_unknown') }, next);
      const put = await fetch(api, { method: 'PUT', headers: Object.assign({ 'Content-Type': 'application/json' }, ghHeaders(token)),
        body: JSON.stringify({ message: 'Update architecture design notes via dashboard', sha, branch: 'main',
                               content: btoa(unescape(encodeURIComponent(JSON.stringify(payload, null, 2)))) }) });
      if ((put.status === 409 || put.status === 422) && attempt < 3) continue;
      if (!put.ok) throw new Error(ghErr('PUT', put.status, (await put.text()).slice(0, 200)));
      Object.assign(DS_NOTES, payload);
      dsStatus(t('ds_saved'));
      return true;
    }
  } catch (err) {
    dsStatus('');
    alert(t('trace_save_error', String((err && err.message) || err)));
    return false;
  }
}
async function refreshDesign() {
  const get = async path => {
    try {
      const r = await fetch(`https://raw.githubusercontent.com/${GITHUB_REPO}/main/${path}?t=${Date.now()}`, { cache: 'no-store' });
      return r.ok ? await r.json() : null;
    } catch (err) { return null; }
  };
  const [topics, notes] = await Promise.all([get('design_topics.json'), get(GITHUB_DS_PATH)]);
  let changed = false;
  if (topics && Array.isArray(topics.topics) && (!DESIGN || String(topics.updated) >= String(DESIGN.updated)) &&
      JSON.stringify(topics) !== JSON.stringify(DESIGN)) { DESIGN = topics; changed = true; }
  // The raw copy can lag a save by a few minutes; never go back to an older one.
  if (notes && notes.updated_at && (!DS_NOTES.updated_at || notes.updated_at > DS_NOTES.updated_at)) {
    Object.assign(DS_NOTES, { checks: {}, custom: {} }, notes); changed = true;
  }
  return changed;
}

function dsWire(panel) {
  if (panel.dataset.dsBound) return;
  panel.dataset.dsBound = '1';
  const prefs = () => { try { localStorage.setItem('cpaaDesignTab', JSON.stringify({ view: DS_UI.view, topic: DS_UI.topic, sub: DS_UI.sub })); } catch (err) { /* private mode */ } };
  panel.addEventListener('click', async ev => {
    const b = ev.target.closest('button');
    if (!b) return;
    const d = b.dataset;
    if (d.dsR !== undefined) { const [k, v] = d.dsR.split('|'); DS_UI[k] = v; renderDesignPanel(); }
    else if (d.dsView) { DS_UI.view = d.dsView; prefs(); renderDesignPanel(); }
    else if (d.dsSubTab) { const [tp, s] = d.dsSubTab.split('|'); DS_UI.sub[tp] = s; prefs(); renderDesignPanel(); }
    else if (d.dsTopic) { DS_UI.topic = d.dsTopic; prefs(); renderDesignPanel(); }
    else if (d.dsGo) {
      const [tp, sub, fig] = d.dsGo.split('|');
      DS_UI.view = 'topics'; DS_UI.topic = tp; DS_UI.sub[tp] = sub; prefs(); renderDesignPanel();
      const box = document.getElementById('ds-' + sub);
      ((fig && box.querySelectorAll('.ds-fig')[+fig]) || box).scrollIntoView({ block: 'start' });
    }
    else if (d.dsEdit) { DS_UI.edit = d.dsEdit; dsRedraw(); panel.querySelector('[data-ds-note]').focus(); }
    else if (d.dsNoteCancel) { DS_UI.edit = null; dsRedraw(); }
    else if (d.dsNoteSave) {
      const id = d.dsNoteSave, text = panel.querySelector('[data-ds-note]').value.trim();
      b.disabled = true;
      const ok = await dsCommit(st => { st.checks[id] = Object.assign({}, st.checks[id], { note: text }); });
      if (ok) { DS_UI.edit = null; dsRedraw(); } else b.disabled = false;
    }
    else if (d.dsAdd) {
      const box = [...panel.querySelectorAll('[data-ds-add-input]')].find(x => x.dataset.dsAddInput === d.dsAdd), text = box.value.trim();
      if (!text) { box.focus(); return; }
      b.disabled = true;
      const by = traceUserName(false), item = { id: d.dsAdd + '-u' + Date.now().toString(36), text, by, at: new Date().toISOString() };
      const ok = await dsCommit(st => { st.custom[d.dsAdd] = (st.custom[d.dsAdd] || []).concat(item); });
      if (ok) { box.value = ''; dsRedraw(); } else b.disabled = false;
    }
    else if (d.dsDel) {
      if (!confirm(t('ds_del_confirm'))) return;
      if (await dsCommit(st => { st.custom[d.dsSub] = (st.custom[d.dsSub] || []).filter(x => x.id !== d.dsDel); delete st.checks[d.dsDel]; })) dsRedraw();
    }
  });
  panel.addEventListener('toggle', ev => {
    const k = ev.target.dataset.dsRq; if (!k || !ev.target.isConnected) return;
    if (ev.target.open) DS_RQ_OPEN.add(k); else DS_RQ_OPEN.delete(k);
  }, true);
  panel.addEventListener('change', async ev => {
    const el = ev.target;
    if (el.dataset.dsF) { DS_UI[el.dataset.dsF] = el.checked; renderDesignPanel(); return; }
    if (!el.dataset.dsCheck) return;
    const id = el.dataset.dsCheck, on = el.checked, by = on ? traceUserName(false) : '';
    el.disabled = true;
    const ok = await dsCommit(st => {
      const cur = Object.assign({}, st.checks[id], { done: on, by, at: new Date().toISOString() });
      if (!on) { delete cur.by; delete cur.at; }
      st.checks[id] = cur;
    });
    if (!ok) { el.checked = !on; el.disabled = false; return; }
    dsRedraw();
  });
}

function renderQnaPanel() {
  const panel = document.getElementById('panel-QnA');
  if (!panel) return;

  if (!QNA.length) {
    panel.innerHTML = `<section class="card"><h2>${esc(t('qna_heading'))}</h2>
      <p class="caption">${esc(t('qna_empty'))}</p></section>`;
    return;
  }

  const open = QNA.filter(qnaIsOpen);
  const byState = {};
  QNA.forEach(r => { const k = qnaState(r); byState[k] = (byState[k] || 0) + 1; });

  // Oldest and mean wait are taken over the still-open questions only: a closed one's
  // elapsed time says how long it took, not how long anybody is still waiting.
  const waits = open.map(r => ({ r, d: qnaWaitDays(r) })).filter(x => x.d !== null);
  const oldest = waits.reduce((a, b) => (a && a.d >= b.d ? a : b), null);
  const avg = waits.length ? Math.round(waits.reduce((a, x) => a + x.d, 0) / waits.length) : 0;

  const sources = [...new Set(QNA.map(r => r.source))].map(src => {
    const rows = QNA.filter(r => r.source === src);
    return { src, rows, total: rows.length, open: rows.filter(qnaIsOpen).length };
  }).sort((a, b) => b.open - a.open || b.total - a.total || a.src.localeCompare(b.src));
  // One measure per bar — the questions still outstanding, which is the thing anybody
  // reads this chart to find. The total rides along as a label rather than a second
  // encoding, so there is no second scale to misread.
  const maxOpen = Math.max(...sources.map(g => g.open), 1);

  panel.innerHTML = `
    <div class="panel-lead">
      <h2>${esc(t('qna_heading'))}</h2>
      <p>${esc(t('qna_caption', QNA.length, sources.length))}</p>
    </div>
    <div class="stat-row">
      <div class="stat-tile">
        <div class="label">${esc(t('qna_tile_total'))}</div>
        <div class="value">${QNA.length}</div>
        <div class="sub">${esc(t('qna_source_sub', open.length, QNA.length))}</div>
      </div>
      <div class="stat-tile">
        <div class="label">${esc(t('qna_tile_open'))}</div>
        <div class="value">${byState.pending || 0}</div>
        <div class="sub">${esc(t('qna_tile_open_sub', byState.answered || 0, byState.internal || 0))}</div>
      </div>
      <div class="stat-tile">
        <div class="label">${esc(t('qna_tile_oldest'))}</div>
        <div class="value">${oldest ? esc(t('qna_days', oldest.d)) : '—'}</div>
        <div class="sub">${oldest ? esc(t('qna_tile_oldest_sub', oldest.r.key)) : ''}</div>
      </div>
      <div class="stat-tile">
        <div class="label">${esc(t('qna_tile_avg'))}</div>
        <div class="value">${esc(t('qna_days', avg))}</div>
        <div class="sub">${esc(t('qna_tile_avg_sub', waits.length))}</div>
      </div>
    </div>
    <section class="card">
      <h2>${esc(t('qna_source_heading'))}</h2>
      <p class="caption">${esc(t('qna_source_desc'))}</p>
      ${sources.map(g => `
        <div class="bar-row">
          <span class="name wide">${esc(g.src)}</span>
          <div class="bar-track"><div class="bar-fill" style="width:${Math.max(2, Math.round(g.open / maxOpen * 100))}%; background:var(--series-cp)"><span>${g.open}</span></div></div>
          <span class="bar-count wide">${esc(t('qna_source_sub', g.open, g.total))}</span>
        </div>`).join('')}
    </section>
    <section class="card">
      <h2>${esc(t('qna_list_heading'))}</h2>
      <p class="caption">${esc(t('qna_list_desc'))}</p>
      <div id="qnaList">
        ${sources.map(g => `
          <div class="qna-group">
            <h3>${esc(g.src)} <span class="n">${esc(t('qna_source_sub', g.open, g.total))}</span></h3>
            ${g.rows.slice().sort((a, b) => (qnaWaitDays(b) || 0) - (qnaWaitDays(a) || 0)).map(qnaRowHtml).join('')}
          </div>`).join('')}
      </div>
    </section>`;

  const list = document.getElementById('qnaList');

  function qnaCmtStatus(key, msg) {
    const el = list.querySelector(`[data-qna-cmt-status="${CSS.escape(key)}"]`);
    if (!el) return;
    el.textContent = msg;
    if (msg) setTimeout(() => { if (el.textContent === msg) el.textContent = ''; }, 1800);
  }

  // Redraws one question's open thread and its 💬 badge, leaving everybody else's
  // half-typed comment alone.
  function refreshQnaCommentUi(key) {
    list.querySelectorAll(`[data-qna-cmt-box="${CSS.escape(key)}"]`).forEach(box => {
      box.outerHTML = qnaCommentPanelHtml(key);
    });
    const n = qnaComments(key).length;
    list.querySelectorAll(`[data-qna-cmt="${CSS.escape(key)}"]`).forEach(b => {
      b.textContent = '💬' + (n || '');
      b.classList.toggle('has', !!n);
    });
  }

  list.addEventListener('change', async e => {
    const sel = e.target.closest('[data-qna-state]');
    if (!sel) return;
    const key = sel.dataset.qnaState;
    const want = sel.value;
    const before = qnaState(QNA.find(r => r.key === key));
    sel.disabled = true;
    const ok = await commitQnaNotes(state => { state.status[key] = want; },
                                    list.querySelector(`[data-qna-cmt-status="${CSS.escape(key)}"]`));
    sel.disabled = false;
    if (!ok) { sel.value = before; return; }
    qnaCmtStatus(key, t('qna_status_saved'));
    // The tiles, the per-document counts and the sort order all key off this status,
    // so the whole panel is redrawn rather than just the row that changed.
    renderQnaPanel();
  });

  list.addEventListener('click', async e => {
    const toggle = e.target.closest('[data-qna-cmt]');
    if (toggle) {
      const row = toggle.closest('.qna-row');
      const existing = row.querySelector('.cmt-box');
      if (existing) { existing.remove(); return; }
      row.insertAdjacentHTML('beforeend', qnaCommentPanelHtml(row.dataset.qnaRow));
      const ta = row.querySelector('textarea');
      if (ta) ta.focus();
      return;
    }

    const post = e.target.closest('[data-qna-cmt-post]');
    if (post) {
      const key = post.dataset.qnaCmtPost;
      const box = post.closest('.cmt-box');
      const input = box.querySelector('textarea');
      const text = (input.value || '').trim();
      if (!text) return;
      const who = traceUserName(false) || t('notes_meta_unknown');
      const comment = { id: bugCommentId(), text, by: who, at: new Date().toISOString() };
      post.disabled = true;
      const ok = await commitQnaNotes(state => {
        state.comments[key] = (state.comments[key] || []).concat([comment]);
      }, box.querySelector('.cmt-status'));
      post.disabled = false;
      if (!ok) return;
      input.value = '';
      refreshQnaCommentUi(key);
      qnaCmtStatus(key, t('bug_comment_saved'));
      return;
    }

    const del = e.target.closest('[data-qna-cmt-del]');
    if (del) {
      const box = del.closest('.cmt-box');
      const key = box.dataset.qnaCmtBox;
      const id = del.dataset.qnaCmtDel;
      if (!confirm(t('bug_comment_delete_confirm'))) return;
      del.disabled = true;
      const ok = await commitQnaNotes(state => {
        const left = (state.comments[key] || []).filter(c => c.id !== id);
        if (left.length) state.comments[key] = left; else delete state.comments[key];
      }, box.querySelector('.cmt-status'));
      if (!ok) { del.disabled = false; return; }
      refreshQnaCommentUi(key);
      qnaCmtStatus(key, t('bug_comment_saved'));
    }
  });
}

// ===== Schedule tab ================================================================
// The CPAA certification Gantt, built from the workbook by build_schedule.py. Two
// things the workbook cannot answer are the point of the tab: what is supposed to be
// running right now, and what has slipped. Whether a task is finished is marked here
// and kept in schedule_notes.json, so rebuilding from a newer workbook never erases it.

const GITHUB_SCHED_NOTES_PATH = 'schedule_notes.json';
const GITHUB_SCHED_NOTES_RAW = `https://raw.githubusercontent.com/${GITHUB_REPO}/main/${GITHUB_SCHED_NOTES_PATH}`;

const SCH_VIEW_KEY = 'cpaaScheduleView';
const SCH_WEEK_PX = 13;
const SCH_NAME_PX = 240;
const SCH_SOON_WEEKS = 4;

// Which week column today falls in. Derived from the anchor rather than the week
// labels, because the labels repeat across the two years the schedule spans.
function schCurWeek() {
  if (!SCHEDULE) return 0;
  const a = new Date(SCHEDULE.anchor + 'T00:00:00');
  const now = new Date();
  const today = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  return Math.floor((today - a) / 604800000);
}
// Where today sits INSIDE its week, as a fractional column offset. schCurWeek() answers
// which column, which is what the highlight and the overdue test need; but a line drawn
// at the column's edge is a line on Monday, and at 13px a week that is most of the column
// away from Friday — it reads as stopped, because it only moves in once-a-week jumps.
function schNowFrac() {
  if (!SCHEDULE) return -1;
  const a = new Date(SCHEDULE.anchor + 'T00:00:00');
  return (Date.now() - a.getTime()) / 604800000;
}

function schWeekOfDate(iso) {
  const a = new Date(SCHEDULE.anchor + 'T00:00:00');
  const d = new Date(iso);
  if (isNaN(d)) return null;
  const day = new Date(d.getFullYear(), d.getMonth(), d.getDate());
  return Math.floor((day - a) / 604800000);
}
function schWeekLabel(i) {
  const w = SCHEDULE.weeks[i];
  if (w) return w.label;
  // Past the end of the built axis — keep counting rather than showing a blank.
  const d = new Date(new Date(SCHEDULE.anchor + 'T00:00:00').getTime() + i * 604800000);
  return `${d.getFullYear()}-W??`;
}

// A week number alone does not answer "by when" — 2026-W50 is a seven-day window. The
// day is taken from the week's own Monday in SCHEDULE.weeks, not recomputed, so it
// carries the anchor's correction of the workbook's year typos.
function schWeekDate(i, end) {
  const w = SCHEDULE.weeks[i];
  const base = w ? new Date(w.date + 'T00:00:00')
                 : new Date(new Date(SCHEDULE.anchor + 'T00:00:00').getTime() + i * 604800000);
  const d = new Date(base.getTime() + (end ? 6 : 0) * 86400000);
  return `${String(d.getMonth() + 1).padStart(2, '0')}/${String(d.getDate()).padStart(2, '0')}`;
}

// A span's start takes the Monday it starts on and its end the Sunday it runs to, so
// the pair reads as the real dates. Putting the week's LAST day on the start would say
// the task begins six days after its bar does.
function schWeekLabelDated(i, end) { return `${schWeekLabel(i)} (${schWeekDate(i, end)})`; }

// Absent from the notes means "nobody has said", which is where assume_done_before
// applies; once the button is pressed either way the answer is explicit and the
// assumption no longer has a vote.
function schState(t) {
  const n = SCHED_NOTES.state[t.id];
  if (n && typeof n.done === 'boolean') return n;
  if (t.e < (SCHEDULE.assume_done_before || 0)) return { done: true, assumed: true };
  return { done: false, assumed: false };
}

// Blocked is stored next to done rather than replacing it, so a task keeps its place
// in 逾期 / 進行中 / 四週內 and gains a marker — it does not drop out of the list.
function schBlocked(t) {
  const n = SCHED_NOTES.state[t.id];
  return !!(n && n.blocked) && !schState(t).done;
}

function schStatus(t) {
  const cur = schCurWeek();
  const st = schState(t);
  if (st.done) {
    if (st.assumed) return { k: 'done', assumed: true };
    const w = st.at ? schWeekOfDate(st.at) : null;
    return { k: 'done', slip: (w === null) ? 0 : w - t.e };
  }
  const blocked = schBlocked(t);
  if (cur < t.s) return { k: 'todo', n: t.s - cur, blocked };
  if (cur <= t.e) return { k: 'active', n: t.e - cur, blocked };
  return { k: 'late', n: cur - t.e, blocked };
}

function schStatusText(st) {
  if (st.blocked) return t('sch_blocked') + ' · ' + schStatusTextBase(st);
  return schStatusTextBase(st);
}

function schStatusTextBase(st) {
  if (st.k === 'done') {
    if (st.assumed) return t('sch_st_done_assumed');
    if (st.slip > 0) return t('sch_st_done_late', st.slip);
    if (st.slip < 0) return t('sch_st_done_early', -st.slip);
    return t('sch_st_done_on');
  }
  if (st.k === 'late') return t('sch_st_late', st.n);
  if (st.k === 'active') return t('sch_st_active', st.n);
  return t('sch_st_todo', st.n);
}

function schComments(id) { return SCHED_NOTES.comments[id] || []; }

// Tasks that need the real vehicle. Matched by name (letters only, lower-case) so the
// tag survives a rebuild from a newer workbook and covers every certification round.
// 'vehicleavailable' added 2026-11-30 (Leyo): the Vehicle Available milestone of each round.
const SCH_VEH_NAMES = ['itutsiri', 'locationtest', 'vehicleassessment', 'invehicletest', 'vehicleavailable'];
function schIsVehicle(task) {
  const k = String(task.name || '').toLowerCase().replace(/[^a-z]/g, '');
  return SCH_VEH_NAMES.some(n => k.startsWith(n));
}
// The one note every vehicle task shows. Kept in schedule_notes.json under this key
// so it rides the same save / merge path as the per-task notes.
const SCH_VEH_NOTE_ID = 'shared|vehicle-plan';

// Grow a note box to its content so the whole note is readable without dragging the
// resize handle. Past this height it stops growing and scrolls, so one long note
// cannot push everything else off the screen.
const SCH_NOTE_MAX_PX = 360;
// Only a textarea needs its height computed. The note box is a contenteditable div now
// and grows on its own, so leave it alone rather than pinning a height on it.
function schFitNote(ta) {
  if (!ta || ta.tagName !== 'TEXTAREA') return;
  // offsetParent is null while the tab is hidden, and a hidden element measures as
  // zero — fitting then would collapse every box. schFitNotes() is called again when
  // the tab is shown.
  if (!ta || ta.offsetParent === null) return;
  ta.style.height = 'auto';
  const want = ta.scrollHeight + 2;
  ta.style.height = Math.min(want, SCH_NOTE_MAX_PX) + 'px';
  ta.style.overflowY = want > SCH_NOTE_MAX_PX ? 'auto' : 'hidden';
}
function schFitNotes() {
  const panel = document.getElementById('panel-Schedule');
  if (panel) panel.querySelectorAll('[data-sch-note]').forEach(schFitNote);
}

// Text typed into a note box but not committed yet, kept outside the DOM so a redraw
// (someone ticks another task off, a filter changes) cannot throw it away.
const schDrafts = Object.create(null);
function schSavedNote(id) { return (SCHED_NOTES.notes || {})[id] || null; }
function schSavedNoteText(id) { const nt = schSavedNote(id); return nt ? (nt.text || '') : ''; }
// Notes written before the box became rich text are plain, tab-indented strings. They
// are converted on the way in rather than asking anyone to retype them, and the
// comparison below is done on the converted form so simply opening the tab does not
// mark every old note dirty.
function schSavedNoteHtml(id) { return notesValueToHtml(schSavedNoteText(id)); }
function schNoteText(id) { return (id in schDrafts) ? schDrafts[id] : schSavedNoteHtml(id); }
function schNoteDirty(id) { return (id in schDrafts) && schDrafts[id] !== schSavedNoteHtml(id); }
// A note holding only tags and spaces is empty, whatever the markup says — except a
// pasted picture: an <img> has no text but is very much content. Treating it as empty
// made saving an image-only note (a pasted vehicle-plan table) delete the note instead.
function schNoteIsEmpty(html) {
  if (/<img\b/i.test(String(html || ''))) return false;
  return !String(html || '').replace(/<[^>]*>/g, '').replace(/&nbsp;|\u00a0/g, ' ').trim();
}
function schAnyNoteDirty() { return Object.keys(schDrafts).some(schNoteDirty); }

// Typing into a note and closing the tab should not lose it silently.
window.addEventListener('beforeunload', e => {
  if (!schAnyNoteDirty()) return;
  e.preventDefault(); e.returnValue = ''; return '';
});

// Resolves true only when the repo actually held something different. The caller
// redraws on true and leaves the DOM alone otherwise — a redraw a second after load
// can land between a mousedown and a mouseup and swallow the click.
async function refreshSchedNotes() {
  try {
    const resp = await fetch(GITHUB_SCHED_NOTES_RAW + '?t=' + Date.now(), { cache: 'no-store' });
    if (!resp.ok) return false;
    const fresh = await resp.json();
    if (!fresh || typeof fresh !== 'object') return false;
    if (SCHED_NOTES.updated_at &&
        (!fresh.updated_at || new Date(fresh.updated_at) < new Date(SCHED_NOTES.updated_at))) return false;
    const same = JSON.stringify([SCHED_NOTES.state, SCHED_NOTES.notes, SCHED_NOTES.comments])
              === JSON.stringify([fresh.state || {}, fresh.notes || {}, fresh.comments || {}]);
    SCHED_NOTES.state = fresh.state || {};
    SCHED_NOTES.notes = fresh.notes || {};
    SCHED_NOTES.comments = fresh.comments || {};
    SCHED_NOTES.updated_at = fresh.updated_at;
    SCHED_NOTES.updated_by = fresh.updated_by;
    return !same;
  } catch (e) { /* offline, or the file does not exist yet */ }
  return false;
}

async function commitSchedNotes(apply, statusEl) {
  const token = getGithubToken(false);
  if (!token) { alert(t('sch_need_token')); return false; }
  if (statusEl) statusEl.textContent = t('qna_status_saving');
  try {
    const apiBase = `https://api.github.com/repos/${GITHUB_REPO}/contents/${GITHUB_SCHED_NOTES_PATH}`;
    const getResp = await fetch(apiBase + '?ref=main&t=' + Date.now(),
      { headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json' }, cache: 'no-store' });
    let sha, remote = {};
    if (getResp.ok) {
      const meta = await getResp.json();
      sha = meta.sha;
      try { remote = JSON.parse(decodeURIComponent(escape(atob((meta.content || '').replace(/\n/g, ''))))); }
      catch (e) { remote = {}; }
    } else if (getResp.status !== 404) {
      throw new Error(ghErr('GET', getResp.status));
    }
    // Remote wins so two people editing different tasks merge; a 404 means there is
    // no file yet, so carry in whatever this page already holds rather than dropping it.
    const base = (getResp.status === 404) ? SCHED_NOTES : remote;
    const state = { state: Object.assign({}, base.state || {}),
                    notes: Object.assign({}, base.notes || {}),
                    comments: Object.assign({}, base.comments || {}) };
    apply(state);
    const payload = {
      updated_at: new Date().toISOString(),
      updated_by: traceUserName(false) || t('notes_meta_unknown'),
      state: state.state,
      notes: state.notes,
      comments: state.comments,
    };
    const b64 = btoa(unescape(encodeURIComponent(JSON.stringify(payload, null, 2))));
    const putResp = await fetch(apiBase, {
      method: 'PUT',
      headers: { Authorization: `token ${token}`, Accept: 'application/vnd.github+json', 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: 'Update schedule progress via dashboard', content: b64, sha, branch: 'main' }),
    });
    if (!putResp.ok) throw new Error(ghErr('PUT', putResp.status, (await putResp.text()).slice(0, 200)));
    SCHED_NOTES.state = payload.state;
    SCHED_NOTES.notes = payload.notes;
    SCHED_NOTES.comments = payload.comments;
    SCHED_NOTES.updated_at = payload.updated_at;
    SCHED_NOTES.updated_by = payload.updated_by;
    return true;
  } catch (err) {
    if (statusEl) statusEl.textContent = '';
    alert(t('trace_save_error', String((err && err.message) || err)));
    return false;
  }
}

// The comparison with the previous revision of the workbook, built by
// build_schedule.py from git history. Absent when there is no earlier revision.
const SCH_CHG = (SCHEDULE && SCHEDULE.changes && SCHEDULE.changes.items) ? SCHEDULE.changes : null;
const SCH_CHG_BY_ID = {};
if (SCH_CHG) SCH_CHG.items.forEach(c => { SCH_CHG_BY_ID[c.id] = c; });
const SCH_GHOST_KEY = 'cpaaScheduleGhost';
function schShowGhost() {
  try { return localStorage.getItem(SCH_GHOST_KEY) !== '0'; } catch (e) { return true; }
}
const SCH_ONLY_VEH_KEY = 'cpaaScheduleOnlyVehicle';
function schOnlyVehicle() {
  try { return localStorage.getItem(SCH_ONLY_VEH_KEY) === '1'; } catch (e) { return false; }
}
const SCH_ONLY_CHG_KEY = 'cpaaScheduleOnlyChanged';
function schOnlyChanged() {
  if (!SCH_CHG) return false;
  try { return localStorage.getItem(SCH_ONLY_CHG_KEY) === '1'; } catch (e) { return false; }
}
function schChgClass(c) {
  if (c.type !== 'changed') return c.type;
  return c.de > 0 ? 'later' : c.de < 0 ? 'earlier' : 'reshaped';
}
// One line per drawn segment, so a task the workbook splits in two reads as two spans.
function schSegsRangeHtml(shape) {
  if (!shape) return '—';
  return shape.segs.map(g =>
    `<div>${esc(t('sch_range', schWeekLabelDated(g.s, false), schWeekLabelDated(g.e, true)))}</div>`).join('');
}
function schChgTags(c) {
  if (c.type !== 'changed') return [`<span class="sch-chg-tag ${c.type}">${esc(t('sch_chg_' + c.type))}</span>`];
  const tags = [];
  if (c.de) tags.push(`<span class="sch-chg-tag ${c.de > 0 ? 'later' : 'earlier'}">${esc(t('sch_chg_end', c.de))}</span>`);
  if (c.ds) tags.push(`<span class="sch-chg-tag">${esc(t('sch_chg_start', c.ds))}</span>`);
  if (c.dd) tags.push(`<span class="sch-chg-tag">${esc(t('sch_chg_dur', c.dd))}</span>`);
  if (c.reshaped || (c.old.segs.length !== c.new.segs.length))
    tags.push(`<span class="sch-chg-tag reshaped">${esc(t('sch_chg_shape'))}</span>`);
  return tags;
}
function schChgMarksHtml(c) {
  const ms = (c.marks || []);
  if (!ms.length) return '';
  return `<div class="sch-chg-marks">${esc(t('sch_chg_marks'))}:` + ms.map(m => {
    if (m.from === null) return `<b>${esc(m.text)}</b> ${esc(t('sch_chg_mark_new'))} ${esc(schWeekLabel(m.to))}`;
    if (m.to === null) return `<b>${esc(m.text)}</b> ${esc(t('sch_chg_mark_gone'))}(${esc(t('sch_chg_col_old'))} ${esc(schWeekLabel(m.from))})`;
    return `<b>${esc(m.text)}</b> ${esc(schWeekLabel(m.from))} → ${esc(schWeekLabel(m.to))}`;
  }).join(' · ') + `</div>`;
}

function schDiffHtml() {
  const items = SCH_CHG.items;
  const prev = SCH_CHG.prev || {}, curV = SCH_CHG.cur || {};
  const head = `<div class="sch-chg-head">${t('sch_chg_head', esc(SCHEDULE.source),
      esc(curV.date ? `${curV.date} · ${curV.commit}` : t('sch_chg_cur_new')), esc(prev.date || '?'), esc(prev.commit || '?'))}</div>`;
  if (!items.length) return head + `<div class="sch-pick-hint">${esc(t('sch_chg_none'))}</div>`;

  const cnt = { later: 0, earlier: 0, reshaped: 0, added: 0, removed: 0 };
  items.forEach(c => { cnt[schChgClass(c)]++; });
  const same = SCHEDULE.tasks.length - items.filter(c => c.type !== 'removed').length;
  const pills = ['later', 'earlier', 'reshaped', 'added', 'removed'].filter(k => cnt[k])
    .map(k => `<span class="sch-chg-pill ${k}">${esc(t('sch_chg_' + k))}<b>${cnt[k]}</b></span>`).join('') +
    `<span class="sch-chg-pill">${esc(t('sch_chg_same'))}<b>${same}</b></span>`;

  // One shared axis for every mini bar, so a longer shift looks longer across rows.
  let lo = Infinity, hi = -Infinity;
  items.forEach(c => [c.old, c.new].forEach(sh => { if (sh) { lo = Math.min(lo, sh.s); hi = Math.max(hi, sh.e); } }));
  const cur = schCurWeek();
  lo = Math.min(lo, cur) - 1; hi = Math.max(hi, cur) + 1;
  const span = hi - lo + 1;
  const pct = i => ((i - lo) / span * 100).toFixed(2) + '%';
  const wpct = (s, e) => ((e - s + 1) / span * 100).toFixed(2) + '%';
  const nowL = ((schNowFrac() - lo) / span * 100).toFixed(2) + '%';
  const ticks = [];
  for (let i = lo + 1; i <= hi; i++) if (i % 8 === 0) ticks.push(`<span style="left:${pct(i)}">${esc(schWeekLabel(i).replace(/^20(\d\d)-/, '$1-'))}</span>`);

  let last = null;
  const rows = items.map(c => {
    const grp = `${c.feature} · ${c.phase}`;
    const gh = grp === last ? '' :
      `<tr class="grp"><td colspan="5"><span class="gf ${c.feature === 'CarPlay' ? 'cp' : 'aa'}">${esc(c.feature)}</span> · ${esc(c.phase)}</td></tr>`;
    last = grp;
    const mini = `<div class="sch-mini">` +
      (c.old ? c.old.segs.map(g => `<div class="mo" style="left:${pct(g.s)};width:${wpct(g.s, g.e)}"></div>`).join('') : '') +
      (c.new ? c.new.segs.map(g => `<div class="mn ${g.kind}" style="left:${pct(g.s)};width:${wpct(g.s, g.e)}"></div>`).join('') : '') +
      `<div class="mt" style="left:${nowL}"></div></div>`;
    return `${gh}<tr>
      <td><span class="nm" data-sch-goto="${esc(c.id)}" role="button" tabindex="0">${esc(c.name)}</span>${schChgMarksHtml(c)}</td>
      <td class="rng old">${schSegsRangeHtml(c.old)}</td>
      <td class="rng">${schSegsRangeHtml(c.new)}</td>
      <td class="bar">${mini}</td>
      <td><div class="sch-chg-tags">${schChgTags(c).join('')}</div></td>
    </tr>`;
  }).join('');

  return `${head}<div class="sch-chg-sum">${pills}</div>
    <div style="overflow-x:auto"><table class="sch-chg-tbl">
      <thead><tr><th>${esc(t('sch_chg_col_task'))}</th><th>${esc(t('sch_chg_col_old'))}</th>
        <th>${esc(t('sch_chg_col_new'))}</th>
        <th class="bar"><div>${esc(t('sch_chg_col_bar'))}</div><div class="sch-mini-axis">${ticks.join('')}</div></th>
        <th>${esc(t('sch_chg_col_what'))}</th></tr></thead>
      <tbody>${rows}</tbody>
    </table></div>`;
}

function schLoadView() {
  try {
    const v = localStorage.getItem(SCH_VIEW_KEY);
    if (['now', 'gantt', 'list'].includes(v) || (v === 'diff' && SCH_CHG)) return v;
  }
  catch (e) { /* private mode */ }
  return 'now';
}

function schCommentPanelHtml(id) {
  const list = schComments(id);
  const body = list.length
    ? list.map(c => `<div class="cmt-item"><span class="body">${esc(c.text)}</span>` +
        `<span class="who">— ${esc(c.by || '?')} · ${esc((c.at || '').slice(0, 10))}</span>` +
        (c.id ? `<button type="button" class="del" data-sch-cmt-del="${esc(c.id)}" title="${esc(t('bug_comment_delete_title'))}">✕</button>` : '') +
        `</div>`).join('')
    : `<div class="cmt-item" style="color:var(--muted)">${esc(t('trace_comment_empty'))}</div>`;
  return `<div class="cmt-box" data-sch-cmt-box="${esc(id)}">
    <div class="cmt-list">${body}</div>
    <div class="cmt-form">
      <textarea data-sch-cmt-input="${esc(id)}" placeholder="${esc(t('trace_comment_placeholder'))}"></textarea>
      <button type="button" class="btn small" data-sch-cmt-post="${esc(id)}">${esc(t('trace_comment_add'))}</button>
      <span class="cmt-status" data-sch-cmt-status="${esc(id)}"></span>
    </div>
  </div>`;
}

function schRowHtml(task) {
  const st = schStatus(task);
  const state = schState(task);
  const n = schComments(task.id).length;
  const marks = task.marks.map(m =>
    `<b>${esc(m.text)}</b> ${esc(schWeekLabelDated(m.i, true))}`).join(' · ');
  return `<div class="sch-row is-${st.k}" data-sch-row="${esc(task.id)}">
    <div class="sch-head">
      <span class="sch-feat${task.feature === 'CarPlay' ? '' : ' aa'}">${esc(task.feature === 'CarPlay' ? 'CP' : 'AA')}</span>
      ${schIsVehicle(task) ? `<span class="gn-veh" title="${esc(t('sch_veh_title'))}">🚗 ${esc(t('sch_veh_badge'))}</span>` : ''}
      <span class="nm">${esc(task.name)}</span>
      <span class="sch-phase">${esc(task.phase)}</span>
    </div>
    <div class="sch-meta">
      <button type="button" class="sch-btn${state.done ? ' on' : ''}" data-sch-toggle="${esc(task.id)}">
        ${state.done ? '✓ ' + esc(t('sch_mark_undone')) : esc(t('sch_mark_done'))}
      </button>
      ${state.done ? '' :
        `<button type="button" class="sch-btn${st.blocked ? ' blocked' : ''}" data-sch-block="${esc(task.id)}">` +
        `${st.blocked ? '⛔ ' + esc(t('sch_unmark_blocked')) : esc(t('sch_mark_blocked'))}</button>`}
      <span class="sch-stat ${st.k}${st.blocked ? ' is-blocked' : ''}">${esc(schStatusText(st))}</span>
      <span class="sch-when">${esc(t('sch_range', schWeekLabelDated(task.s, false), schWeekLabelDated(task.e, true)))}</span>
      <button type="button" class="cmt-btn${n ? ' has' : ''}" data-sch-cmt="${esc(task.id)}" title="${esc(t('bug_comment_col'))}">💬${n || ''}</button>
      ${state.done && state.at && !state.assumed
        ? `<span class="sch-phase">${esc(t('sch_done_by', state.by || '?', String(state.at).slice(0, 10)))}</span>` : ''}
      <span class="cmt-status" data-sch-cmt-status="${esc(task.id)}"></span>
    </div>
    ${marks ? `<div class="sch-meta"><span class="sch-marks">${marks}</span></div>` : ''}
    ${(() => {
      const c = SCH_CHG_BY_ID[task.id];
      if (!c || !c.old) return '';
      const was = c.old.segs.map(g => t('sch_range', schWeekLabel(g.s), schWeekLabel(g.e))).join('、');
      const d = [c.de ? t('sch_chg_end', c.de) : '', c.ds ? t('sch_chg_start', c.ds) : ''].filter(Boolean).join(' · ');
      return `<div class="sch-meta"><span class="sch-chg-line">Δ ${esc(t('sch_chg_row', was, d))}</span></div>`;
    })()}
    ${schIsVehicle(task) ? schNoteHtml(SCH_VEH_NOTE_ID, true) : ''}
    ${schNoteHtml(task.id)}
  </div>`;
}

function schNoteHtml(id, veh) {
  const saved = schSavedNote(id);
  const dirty = schNoteDirty(id);
  const html = schNoteText(id);
  const vehN = veh ? SCHEDULE.tasks.filter(schIsVehicle).length : 0;
  return `<div class="sch-note${dirty ? ' dirty' : ''}${veh ? ' veh-plan' : ''}" data-sch-note-box="${esc(id)}">
    ${veh ? `<div class="veh-title">${esc(t('sch_veh_plan'))}<small>${esc(t('sch_veh_shared', vehN))}</small></div>` : ''}
    ${notesToolbarHtml('')}
    <div class="notes-editor sch-note-editor" contenteditable="true" data-sch-note="${esc(id)}"
         data-ph="${esc(t(veh ? 'sch_veh_ph' : 'sch_note_ph'))}"${schNoteIsEmpty(html) ? ' data-empty="1"' : ''}>${html}</div>
    <div class="sch-note-bar">
      <button type="button" class="btn small" data-sch-note-save="${esc(id)}"${dirty ? '' : ' hidden'}>${esc(t('sch_note_save'))}</button>
      <span class="sch-note-flag"${dirty ? '' : ' hidden'}>${esc(t('sch_note_dirty'))}</span>
      <span class="sch-note-meta">${saved && saved.at ? esc(t('sch_note_meta', saved.by || '?', String(saved.at).slice(0, 10))) : ''}</span>
      <span class="cmt-status" data-sch-note-status="${esc(id)}"></span>
    </div>
  </div>`;
}

function schSectionHtml(title, rows, emptyKey) {
  return `<div class="sch-sec">
    <h3>${esc(title)} <span class="n">${rows.length}</span></h3>
    ${rows.length ? rows.map(schRowHtml).join('') : `<div class="sch-empty">${esc(t(emptyKey))}</div>`}
  </div>`;
}

function schGanttHtml(tasks) {
  const cur = schCurWeek();
  const nW = SCHEDULE.weeks.length;
  const trackW = nW * SCH_WEEK_PX;
  // Two lines per tick: the ISO week on top, the Monday it starts on underneath.
  // The year goes on the date line, and only where it turns over — on the week line
  // "2026-W01" is wider than the gap between ticks and runs into its neighbour.
  const LBL_EVERY = 4;
  function schHeadLabel(i, isNow) {
    const w = SCHEDULE.weeks[i];
    if (!w) return '';
    const prev = SCHEDULE.weeks[i - LBL_EVERY];
    const newYear = !prev || prev.date.slice(0, 4) !== w.date.slice(0, 4);
    const d = (newYear ? w.date.slice(2).replace(/-/g, '/') : w.date.slice(5).replace('-', '/'));
    return `<span class="lbl${isNow ? ' now' : ''}" style="left:${i * SCH_WEEK_PX}px" title="${esc(w.label + ' · ' + w.date)}">` +
           `<b>W${esc(w.label.split('-W')[1])}</b><i>${esc(d)}</i></span>`;
  }

  const head = [];
  for (let i = 0; i < nW; i += LBL_EVERY) {
    // Leave room for the current week's own label rather than letting the two collide.
    if (Math.abs(i - cur) < LBL_EVERY && i !== cur) continue;
    head.push(schHeadLabel(i, i === cur));
  }
  if (cur >= 0 && cur < nW && cur % LBL_EVERY !== 0) head.push(schHeadLabel(cur, true));
  const grid = [];
  for (let i = 0; i < nW; i += 4) grid.push(`<div class="gantt-grid" style="left:${i * SCH_WEEK_PX}px"></div>`);
  const nowFrac = schNowFrac();
  const now = new Date();
  const nowChip = `${now.getMonth() + 1}/${now.getDate()}`;
  const nowTitle = t('sch_today', now.toISOString().slice(0, 10));
  const todayLine = (nowFrac >= 0 && nowFrac < nW)
    ? `<div class="gantt-nowcol" style="left:${cur * SCH_WEEK_PX + SCH_NAME_PX}px; width:${SCH_WEEK_PX}px"></div>` +
      `<div class="gantt-today" style="left:${(nowFrac * SCH_WEEK_PX + SCH_NAME_PX).toFixed(1)}px"` +
      ` title="${esc(nowTitle)}"><span class="gt-chip">${esc(nowChip)}</span></div>` : '';

  // Several tasks appear once per certification round under the same name — CarPlay
  // runs "Pre-Test" in both Certification(1st) and (2nd) — so the name column alone is
  // ambiguous. Break the chart on each feature+phase the way the workbook does.
  let lastGroup = null;
  const rows = tasks.map(task => {
    const group = `${task.feature} · ${task.phase}`;
    const header = group === lastGroup ? '' :
      `<div class="gantt-row gantt-group"><div class="gantt-name">` +
      `<span class="gf ${task.feature === 'CarPlay' ? 'cp' : 'aa'}">${esc(task.feature)}</span> · ${esc(task.phase)}</div>` +
      `<div class="gantt-track" style="width:${trackW}px">${grid.join('')}</div></div>`;
    lastGroup = group;
    const st = schStatus(task);
    const bars = task.segs.map(sg =>
      `<div class="gantt-bar ${sg.kind}" style="left:${sg.s * SCH_WEEK_PX}px; width:${(sg.e - sg.s + 1) * SCH_WEEK_PX}px"></div>`).join('');
    // Overdue is drawn as a hatched extension from the planned end to today, so the
    // slip is a length on the same axis rather than another colour to decode.
    const over = st.k === 'late'
      ? `<div class="gantt-over" style="left:${(task.e + 1) * SCH_WEEK_PX}px; width:${(cur - task.e) * SCH_WEEK_PX}px"></div>` : '';
    const tick = st.k === 'done'
      ? `<div class="gantt-tick" style="left:${(task.e + 1) * SCH_WEEK_PX + 2}px"></div>` : '';
    const blocked = st.blocked
      ? `<div class="gantt-blocked" style="left:${task.s * SCH_WEEK_PX}px; ` +
        `width:${(task.e - task.s + 1) * SCH_WEEK_PX}px"></div>` : '';
    const chg = SCH_CHG_BY_ID[task.id];
    const ghost = (chg && chg.old && schShowGhost())
      ? chg.old.segs.map(g => `<div class="gantt-ghost" style="left:${g.s * SCH_WEEK_PX}px; width:${(g.e - g.s + 1) * SCH_WEEK_PX}px"></div>`).join('') : '';
    const title = `${task.feature} · ${task.phase} · ${task.name}\n` +
      `${t('sch_range', schWeekLabelDated(task.s, false), schWeekLabelDated(task.e, true))}\n${schStatusText(st)}` +
      (chg && chg.old ? `\nΔ ${t('sch_chg_row', chg.old.segs.map(g => t('sch_range', schWeekLabel(g.s), schWeekLabel(g.e))).join('、'), '')}` : '');
    const veh = schIsVehicle(task);
    return `${header}<div class="gantt-row${task.id === schGanttSel ? ' sel' : ''}${veh ? ' is-veh' : ''}" title="${esc(title)}">
      <div class="gantt-name${st.k === 'done' ? ' done' : ''}" data-sch-pick="${esc(task.id)}"
           role="button" tabindex="0">${st.blocked
             ? `<span class="gn-block" title="${esc(t('sch_blocked'))}" aria-label="${esc(t('sch_blocked'))}">⛔</span>` : ''}${chg
             ? `<span class="gn-chg" title="${esc(t('sch_chg_badge_title'))}">Δ</span>` : ''}${veh
             ? `<span class="gn-veh" title="${esc(t('sch_veh_title'))}">🚗</span>` : ''}${esc(task.name)}</div>
      <div class="gantt-track" style="width:${trackW}px">${grid.join('')}${ghost}${bars}${blocked}${over}${tick}</div>
    </div>`;
  }).join('');

  return `<div class="gantt-wrap">
    ${todayLine}
    <div class="gantt-row gantt-head">
      <div class="gantt-name"></div>
      <div class="gantt-track" style="width:${trackW}px">${head.join('')}</div>
    </div>
    ${rows}
  </div>`;
}

// Where the Gantt was last scrolled to. null means it has not been opened yet, which
// is the only time the chart jumps to the current week — after that a redraw (someone
// ticked a task off) leaves the view exactly where they had it.
let schGanttScroll = null;

// Which task the Gantt has selected, so its detail card below survives the redraw
// that marking it done triggers.
let schGanttSel = null;

const SCH_PHASE_KEY = 'cpaaSchedulePhase';
// '' means every phase. Stored by name, so the same round in CarPlay and Android Auto
// is selected together — "show me round 1" is the question people actually ask.
function schPhaseFilter() {
  try { return localStorage.getItem(SCH_PHASE_KEY) || ''; } catch (e) { return ''; }
}

const SCH_HIDE_DONE_KEY = 'cpaaScheduleHideDone';
function schHideDone() {
  try { return localStorage.getItem(SCH_HIDE_DONE_KEY) === '1'; } catch (e) { return false; }
}

// Drag anywhere on the chart to pan it. 89 weeks is a long way to travel on a
// scrollbar, and nothing inside the track is clickable, so a plain grab is safe.
// Touch and trackpads keep their native scrolling: this only takes over a mouse drag.
function schAttachGanttDrag(wrap, cur) {
  // Centre the current week on the middle of the chart as it is seen, not on the
  // middle of the track: the name column is pinned over the track's left 240px, so
  // centring within the track left the line about 120px right of where it looks
  // like the middle. Nudged right if the window is so narrow that the middle would
  // put the line underneath the pinned names.
  //
  // Returns false while the chart has no width yet. Anyone whose last view was the
  // Gantt gets it built during startup, while #panel-Schedule is still display:none:
  // there clientWidth is 0 and assigning scrollLeft is a silent no-op, so centring
  // then both aimed at the wrong place AND stuck at 0 — which is what shipped.
  const centre = () => {
    if (!wrap.clientWidth) return false;
    const target = Math.max(SCH_NAME_PX + 40, wrap.clientWidth / 2);
    wrap.scrollLeft = Math.max(0, cur * SCH_WEEK_PX + SCH_NAME_PX - target);
    schGanttScroll = wrap.scrollLeft;
    return true;
  };
  if (schGanttScroll === null) {
    // Still null on failure, so a later redraw centres too if the panel is shown
    // before the observer fires.
    if (!centre() && typeof ResizeObserver === 'function') {
      const ro = new ResizeObserver(() => {
        if (!wrap.isConnected || centre()) ro.disconnect();
      });
      ro.observe(wrap);
    }
  } else {
    wrap.scrollLeft = schGanttScroll;
    schGanttScroll = wrap.scrollLeft;
  }
  wrap.addEventListener('scroll', () => { schGanttScroll = wrap.scrollLeft; });

  // Capturing the pointer on pointerdown would retarget the click to the wrapper, and
  // the task names underneath would stop being clickable. So the drag only arms itself
  // once the pointer has actually travelled: a plain click never captures anything.
  const DRAG_SLOP = 4;
  let down = false, dragging = false, startX = 0, startLeft = 0, moved = 0;
  wrap.addEventListener('pointerdown', e => {
    if (e.pointerType !== 'mouse' || e.button !== 0) return;
    down = true; dragging = false; moved = 0;
    startX = e.clientX; startLeft = wrap.scrollLeft;
  });
  wrap.addEventListener('pointermove', e => {
    if (!down) return;
    const dx = e.clientX - startX;
    moved = Math.max(moved, Math.abs(dx));
    if (!dragging && moved <= DRAG_SLOP) return;
    if (!dragging) {
      dragging = true;
      wrap.classList.add('dragging');
      try { wrap.setPointerCapture(e.pointerId); } catch (err) { /* older engines */ }
    }
    wrap.scrollLeft = startLeft - dx;
    e.preventDefault();
  });
  const end = e => {
    if (!down) return;
    down = false;
    if (dragging) {
      dragging = false;
      wrap.classList.remove('dragging');
      try { wrap.releasePointerCapture(e.pointerId); } catch (err) { /* already released */ }
    }
  };
  wrap.addEventListener('pointerup', end);
  wrap.addEventListener('pointercancel', end);
  wrap.addEventListener('pointerleave', end);
  // A drag that happens to finish on something clickable should pan, not activate it.
  wrap.addEventListener('click', e => {
    if (moved > DRAG_SLOP) { e.preventDefault(); e.stopPropagation(); }
  }, true);
}

function renderSchedulePanel() {
  const panel = document.getElementById('panel-Schedule');
  if (!panel) return;
  if (!SCHEDULE || !SCHEDULE.tasks || !SCHEDULE.tasks.length) {
    panel.innerHTML = `<section class="card"><h2>${esc(t('sch_heading'))}</h2>
      <p class="caption">${esc(t('sch_empty'))}</p></section>`;
    return;
  }

  const view = schLoadView();
  const cur = schCurWeek();
  const tasks = SCHEDULE.tasks;
  const byK = k => tasks.filter(x => schStatus(x).k === k);
  const late = byK('late'), active = byK('active'), done = byK('done');
  const soon = tasks.filter(x => { const st = schStatus(x); return st.k === 'todo' && st.n <= SCH_SOON_WEEKS; });

  const legend = `<div class="sch-legend"><span>${esc(t('sch_legend'))}:</span>
    ${['ours', 'supplier', 'resubmit', 'final'].map(k =>
      `<span><i style="background:var(--gantt-${k})"></i>${esc(t('sch_kind_' + k))}</span>`).join('')}
    <span><i style="background:repeating-linear-gradient(45deg,var(--critical) 0 3px,transparent 3px 6px)"></i>${esc(t('sch_grp_late'))}</span>
    <span><i style="background:repeating-linear-gradient(135deg,var(--warning) 0 2px,transparent 2px 5px); box-shadow:inset 0 0 0 1px var(--warning)"></i>${esc(t('sch_blocked'))}</span>
    <span class="sch-legend-veh${schOnlyVehicle() ? ' on' : ''}" id="schOnlyVehLegend" role="button" tabindex="0"
          title="${esc(t('sch_only_veh_title'))}"><span class="gn-veh">🚗</span>${esc(t('sch_veh_badge'))}</span>
    <span style="color:var(--muted)">✋ ${esc(t('sch_drag_hint'))}</span>
  </div>`;

  // Phases in the order the workbook lists them, not alphabetically — that order is
  // the certification sequence and it is what people expect to read down.
  const phases = [];
  tasks.forEach(x => { if (!phases.includes(x.phase)) phases.push(x.phase); });
  const phaseSel = phases.includes(schPhaseFilter()) ? schPhaseFilter() : '';
  const onlyChg = schOnlyChanged();
  const onlyVeh = schOnlyVehicle();
  const inPhase = x => (!phaseSel || x.phase === phaseSel) && (!onlyChg || !!SCH_CHG_BY_ID[x.id]) &&
                       (!onlyVeh || schIsVehicle(x));

  function schFilterRowHtml(doneInScope, shown, total) {
    return `<div class="sch-filters">
      <button type="button" class="chip${phaseSel ? '' : ' active'}" data-sch-phase="">${esc(t('sch_phase_all', tasks.length))}</button>
      ${phases.map(ph => `<button type="button" class="chip${ph === phaseSel ? ' active' : ''}" data-sch-phase="${esc(ph)}">` +
        `${esc(t('sch_phase_n', ph, tasks.filter(x => x.phase === ph).length))}</button>`).join('')}
      <span style="width:10px"></span>
      <button type="button" class="chip${schHideDone() ? ' active' : ''}" id="schHideDone">${esc(t('sch_hide_done_n', doneInScope))}</button>
      <button type="button" class="chip${onlyVeh ? ' active' : ''}" id="schOnlyVeh" title="${esc(t('sch_only_veh_title'))}">` +
        `${esc(t('sch_only_veh', tasks.filter(x => (!phaseSel || x.phase === phaseSel) && schIsVehicle(x)).length))}</button>
      ${SCH_CHG && SCH_CHG.items.length ? `<button type="button" class="chip${onlyChg ? ' active' : ''}" id="schOnlyChg">` +
        `${esc(t('sch_only_chg', SCH_CHG.items.filter(c => c.type !== 'removed').length))}</button>` : ''}
      ${SCH_CHG && SCH_CHG.items.length && view === 'gantt' ? `<button type="button" class="chip${schShowGhost() ? ' active' : ''}" id="schGhost">` +
        `${esc(t('sch_ghost'))}</button>` : ''}
      <span class="sch-pick-hint">${esc(t('sch_filtered_note', shown, total))}</span>
    </div>`;
  }

  let body;
  if (view === 'diff') {
    body = `<section class="card">${schDiffHtml()}</section>`;
  } else if (view === 'gantt') {
    const hide = schHideDone();
    const scoped = tasks.filter(inPhase);
    const shown = hide ? scoped.filter(x => schStatus(x).k !== 'done') : scoped;
    const picked = schGanttSel ? tasks.find(x => x.id === schGanttSel) : null;
    // The detail card carries id="schList" so the mark-done and comment handlers
    // further down bind to it exactly as they do in the other two views.
    const detail = picked
      ? (shown.includes(picked) ? '' : `<div class="sch-pick-hint">${esc(t('sch_pick_gone'))}</div>`) + schRowHtml(picked)
      : `<div class="sch-pick-hint">${esc(t('sch_pick_hint'))}</div>`;
    body = `<section class="card">
        ${schFilterRowHtml(scoped.filter(x => schStatus(x).k === 'done').length, shown.length, tasks.length)}
        ${legend}${schGanttHtml(shown)}
      </section>
      <section class="card"><div id="schList">${detail}</div></section>`;
  } else if (view === 'list') {
    const order = { late: 0, active: 1, todo: 2, done: 3 };
    const scoped = tasks.filter(inPhase);
    const all = (schHideDone() ? scoped.filter(x => schStatus(x).k !== 'done') : scoped)
      .slice().sort((a, b) => {
        const sa = schStatus(a), sb = schStatus(b);
        return (order[sa.k] - order[sb.k]) || (a.s - b.s) || a.name.localeCompare(b.name);
      });
    body = `<section class="card">
      ${schFilterRowHtml(scoped.filter(x => schStatus(x).k === 'done').length, all.length, tasks.length)}
      <div id="schList">${all.length ? all.map(schRowHtml).join('') : `<div class="sch-pick-hint">${esc(t('empty_state'))}</div>`}</div>
    </section>`;
  } else {
    body = `<section class="card"><div id="schList">
      ${schSectionHtml(t('sch_grp_late'), late, 'sch_none_late')}
      ${schSectionHtml(t('sch_grp_active'), active, 'sch_none_active')}
      ${schSectionHtml(t('sch_grp_soon'), soon, 'sch_none_soon')}
    </div></section>`;
  }

  panel.innerHTML = `
    <div class="panel-lead">
      <h2>${esc(t('sch_heading'))}</h2>
      <p>${esc(t('sch_caption', SCHEDULE.source, tasks.length, SCHEDULE.weeks.length))}</p>
      <p>${esc(t('sch_assumed_note', schWeekLabel(SCHEDULE.assume_done_before || 0)))}</p>
      ${SCH_CHG && SCH_CHG.items.length && view !== 'diff'
        ? `<p><span class="sch-lead-chg" data-sch-view="diff">Δ ${esc(t('sch_chg_lead', SCH_CHG.items.length, (SCH_CHG.prev || {}).date || '?'))}</span></p>` : ''}
    </div>
    <div class="stat-row">
      <div class="stat-tile"><div class="label">${esc(t('sch_now_week', schWeekLabel(cur), (SCHEDULE.weeks[cur] || {}).date || '—'))}</div>
        <div class="value">${active.length}</div>
        <div class="sub">${esc(t('sch_tile_active'))}</div></div>
      <div class="stat-tile"><div class="label">${esc(t('sch_tile_late'))}</div>
        <div class="value">${late.length}</div>
        <div class="sub">${esc(t('sch_tile_soon'))}: ${soon.length}</div></div>
      <div class="stat-tile"><div class="label">${esc(t('sch_tile_done'))}</div>
        <div class="value">${done.length}</div>
        <div class="sub">${esc(t('sch_tile_done_sub', done.length, tasks.length))}</div>
        <div class="meter"><div style="width:${Math.round(done.length / tasks.length * 100)}%"></div></div></div>
    </div>
    <div class="sch-views">
      ${[['now', 'sch_view_now'], ['gantt', 'sch_view_gantt'], ['list', 'sch_view_list']].map(([v, k]) =>
        `<button type="button" class="chip${v === view ? ' active' : ''}" data-sch-view="${v}">${esc(t(k))}</button>`).join('')}
      ${SCH_CHG ? `<button type="button" class="chip${view === 'diff' ? ' active' : ''}" data-sch-view="diff">` +
        `Δ ${esc(t('sch_view_diff', SCH_CHG.items.length))}</button>` : ''}
    </div>
    ${body}`;

  schFitNotes();
  // The toolbar is shared by every note on the panel and acts on whichever editor was
  // last focused, the same way the overview notes work.
  wireNotesToolbarsIn(panel);
  panel.querySelectorAll('.sch-note-editor').forEach(attachNotesEditor);
  applyNotesTheme();

  const ganttWrap = panel.querySelector('.gantt-wrap');
  if (ganttWrap) schAttachGanttDrag(ganttWrap, cur);

  // The chips and task names are rebuilt on every render, so binding to them directly
  // leaves a window where a click can land on a node that is about to be replaced and
  // never reach a handler. The panel itself is never replaced — delegate from it, once.
  if (!panel.dataset.schWired) {
    panel.dataset.schWired = '1';

    panel.addEventListener('click', e => {
      const view = e.target.closest('[data-sch-view]');
      if (view) {
        try { localStorage.setItem(SCH_VIEW_KEY, view.dataset.schView); } catch (err) { /* private mode */ }
        renderSchedulePanel();
        return;
      }
      const ph = e.target.closest('[data-sch-phase]');
      if (ph) {
        try { localStorage.setItem(SCH_PHASE_KEY, ph.dataset.schPhase); } catch (err) { /* private mode */ }
        renderSchedulePanel();
        return;
      }
      if (e.target.closest('#schOnlyVeh, #schOnlyVehLegend')) {
        try { localStorage.setItem(SCH_ONLY_VEH_KEY, schOnlyVehicle() ? '0' : '1'); } catch (err) { /* private mode */ }
        renderSchedulePanel();
        return;
      }
      if (e.target.closest('#schOnlyChg')) {
        try { localStorage.setItem(SCH_ONLY_CHG_KEY, schOnlyChanged() ? '0' : '1'); } catch (err) { /* private mode */ }
        renderSchedulePanel();
        return;
      }
      if (e.target.closest('#schGhost')) {
        try { localStorage.setItem(SCH_GHOST_KEY, schShowGhost() ? '0' : '1'); } catch (err) { /* private mode */ }
        renderSchedulePanel();
        return;
      }
      // A task name on the comparison table opens it on the Gantt with its card below.
      const go = e.target.closest('[data-sch-goto]');
      if (go) {
        try { localStorage.setItem(SCH_VIEW_KEY, 'gantt'); } catch (err) { /* private mode */ }
        schGanttSel = go.dataset.schGoto;
        renderSchedulePanel();
        return;
      }
      if (e.target.closest('#schHideDone')) {
        try { localStorage.setItem(SCH_HIDE_DONE_KEY, schHideDone() ? '0' : '1'); } catch (err) { /* private mode */ }
        renderSchedulePanel();
        return;
      }
      const pick = e.target.closest('[data-sch-pick]');
      if (pick) {
        // Clicking the already-selected task clears it, so the detail card can be
        // dismissed without hunting for a close button.
        schGanttSel = (schGanttSel === pick.dataset.schPick) ? null : pick.dataset.schPick;
        renderSchedulePanel();
      }
    });

    panel.addEventListener('keydown', e => {
      if (e.key !== 'Enter' && e.key !== ' ') return;
      const pick = e.target.closest('[data-sch-pick]');
      if (!pick) return;
      e.preventDefault();
      schGanttSel = (schGanttSel === pick.dataset.schPick) ? null : pick.dataset.schPick;
      renderSchedulePanel();
    });
  }

  // Same reasoning as the chips above: #schList is rebuilt on every render, so these
  // are delegated from the panel and wired exactly once. Every selector below is a
  // data-attribute that only ever appears inside the list, so widening the root is
  // safe, and `tasks` is SCHEDULE.tasks, which does not change between renders.
  if (panel.dataset.schListWired) return;
  panel.dataset.schListWired = '1';
  const list = panel;

  function schCmtStatus(id, msg) {
    const el = list.querySelector(`[data-sch-cmt-status="${CSS.escape(id)}"]`);
    if (!el) return;
    el.textContent = msg;
    if (msg) setTimeout(() => { if (el.textContent === msg) el.textContent = ''; }, 1800);
  }
  function refreshSchCommentUi(id) {
    list.querySelectorAll(`[data-sch-cmt-box="${CSS.escape(id)}"]`).forEach(box => {
      box.outerHTML = schCommentPanelHtml(id);
    });
    const n = schComments(id).length;
    list.querySelectorAll(`[data-sch-cmt="${CSS.escape(id)}"]`).forEach(b => {
      b.textContent = '💬' + (n || '');
      b.classList.toggle('has', !!n);
    });
  }

  // --- the always-on note box --------------------------------------------------
  // Typing only updates the draft and the dirty markers in place; it never redraws
  // the panel, so the caret stays where it is and nothing commits per keystroke.
  function schPaintNote(id) {
    // The shared 用車計畫 box can be on screen several times at once (one per vehicle
    // task in a list), so paint every copy, not just the first.
    list.querySelectorAll(`[data-sch-note-box="${CSS.escape(id)}"]`).forEach(box => schPaintNoteBox(id, box));
  }
  function schPaintNoteBox(id, box) {
    const dirty = schNoteDirty(id);
    box.classList.toggle('dirty', dirty);
    const btn = box.querySelector('[data-sch-note-save]');
    const flag = box.querySelector('.sch-note-flag');
    if (btn) btn.hidden = !dirty;
    if (flag) flag.hidden = !dirty;
    const meta = box.querySelector('.sch-note-meta');
    const saved = schSavedNote(id);
    if (meta) meta.textContent = saved && saved.at ? t('sch_note_meta', saved.by || '?', String(saved.at).slice(0, 10)) : '';
  }

  list.addEventListener('input', e => {
    const ed = e.target.closest('[data-sch-note]');
    if (!ed) return;
    const html = notesEditorHtml(ed);
    schDrafts[ed.dataset.schNote] = html;
    if (schNoteIsEmpty(html)) ed.setAttribute('data-empty', '1'); else ed.removeAttribute('data-empty');
    // Mirror into the other copies of the same (shared) note so they never disagree.
    list.querySelectorAll(`[data-sch-note="${CSS.escape(ed.dataset.schNote)}"]`).forEach(o => {
      if (o === ed) return;
      o.innerHTML = html;
      if (schNoteIsEmpty(html)) o.setAttribute('data-empty', '1'); else o.removeAttribute('data-empty');
    });
    schPaintNote(ed.dataset.schNote);
  });

  async function schSaveNote(id, fromBox) {
    const raw = (schNoteText(id) || '').trim();
    const text = schNoteIsEmpty(raw) ? '' : raw;
    const box = fromBox || list.querySelector(`[data-sch-note-box="${CSS.escape(id)}"]`);
    if (notesTooBig(text.length)) return;
    const btn = box && box.querySelector('[data-sch-note-save]');
    if (btn) btn.disabled = true;
    const ok = await commitSchedNotes(st => {
      // An emptied note is a removal, not a blank entry, so the file does not fill
      // up with keys nobody is using.
      if (text) st.notes[id] = { text, at: new Date().toISOString(), by: traceUserName(false) || t('notes_meta_unknown') };
      else delete st.notes[id];
    }, box && box.querySelector('.cmt-status'));
    if (btn) btn.disabled = false;
    if (!ok) return;
    delete schDrafts[id];
    // Put back what was actually committed — trimmed — so the box matches the file.
    list.querySelectorAll(`[data-sch-note="${CSS.escape(id)}"]`).forEach(ed => {
      if (notesEditorHtml(ed) !== text) {
        ed.innerHTML = text;
        applyNotesTheme();
      }
      if (schNoteIsEmpty(text)) ed.setAttribute('data-empty', '1'); else ed.removeAttribute('data-empty');
    });
    schPaintNote(id);
    const st = (box && box.querySelector(`[data-sch-note-status="${CSS.escape(id)}"]`)) ||
               list.querySelector(`[data-sch-note-status="${CSS.escape(id)}"]`);
    if (st) { st.textContent = t('sch_note_saved'); setTimeout(() => { if (st.textContent === t('sch_note_saved')) st.textContent = ''; }, 1800); }
  }

  list.addEventListener('keydown', e => {
    const ed = e.target.closest('[data-sch-note]');
    if (!ed) return;
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') { e.preventDefault(); schSaveNote(ed.dataset.schNote, ed.closest('[data-sch-note-box]')); }
  });

  list.addEventListener('click', async e => {
    const noteSave = e.target.closest('[data-sch-note-save]');
    if (noteSave) { await schSaveNote(noteSave.dataset.schNoteSave, noteSave.closest('[data-sch-note-box]')); return; }

    const toggle = e.target.closest('[data-sch-toggle]');
    if (toggle) {
      const id = toggle.dataset.schToggle;
      const task = tasks.find(x => x.id === id);
      const want = !schState(task).done;
      toggle.disabled = true;
      const ok = await commitSchedNotes(st => {
        // Merged, not replaced: the blocked flag lives in the same entry and marking a
        // task done must not quietly drop it.
        st.state[id] = { ...(st.state[id] || {}), done: want, at: new Date().toISOString(),
                         by: traceUserName(false) || t('notes_meta_unknown') };
      }, list.querySelector(`[data-sch-cmt-status="${CSS.escape(id)}"]`));
      toggle.disabled = false;
      if (!ok) return;
      // Every tile, every grouping and the sort order key off this, so redraw the panel.
      renderSchedulePanel();
      return;
    }

    const block = e.target.closest('[data-sch-block]');
    if (block) {
      const id = block.dataset.schBlock;
      const want = !schBlocked(tasks.find(x => x.id === id));
      block.disabled = true;
      const ok = await commitSchedNotes(st => {
        const prev = st.state[id] || {};
        if (want) st.state[id] = { ...prev, blocked: true,
                                   blockedAt: new Date().toISOString(),
                                   blockedBy: traceUserName(false) || t('notes_meta_unknown') };
        else {
          const { blocked, blockedAt, blockedBy, ...rest } = prev;
          // Nothing left to say about this task — drop the entry rather than leaving
          // an empty object behind in the file.
          if (Object.keys(rest).length) st.state[id] = rest; else delete st.state[id];
        }
      }, list.querySelector(`[data-sch-cmt-status="${CSS.escape(id)}"]`));
      block.disabled = false;
      if (!ok) return;
      renderSchedulePanel();
      return;
    }

    const open = e.target.closest('[data-sch-cmt]');
    if (open) {
      const row = open.closest('.sch-row');
      const existing = row.querySelector('.cmt-box');
      if (existing) { existing.remove(); return; }
      row.insertAdjacentHTML('beforeend', schCommentPanelHtml(row.dataset.schRow));
      const ta = row.querySelector('textarea');
      if (ta) ta.focus();
      return;
    }

    const post = e.target.closest('[data-sch-cmt-post]');
    if (post) {
      const id = post.dataset.schCmtPost;
      const box = post.closest('.cmt-box');
      const input = box.querySelector('textarea');
      const text = (input.value || '').trim();
      if (!text) return;
      const comment = { id: bugCommentId(), text, by: traceUserName(false) || t('notes_meta_unknown'),
                        at: new Date().toISOString() };
      post.disabled = true;
      const ok = await commitSchedNotes(st => {
        st.comments[id] = (st.comments[id] || []).concat([comment]);
      }, box.querySelector('.cmt-status'));
      post.disabled = false;
      if (!ok) return;
      input.value = '';
      refreshSchCommentUi(id);
      schCmtStatus(id, t('bug_comment_saved'));
      return;
    }

    const del = e.target.closest('[data-sch-cmt-del]');
    if (del) {
      const box = del.closest('.cmt-box');
      const id = box.dataset.schCmtBox;
      const cid = del.dataset.schCmtDel;
      if (!confirm(t('bug_comment_delete_confirm'))) return;
      del.disabled = true;
      const ok = await commitSchedNotes(st => {
        const left = (st.comments[id] || []).filter(c => c.id !== cid);
        if (left.length) st.comments[id] = left; else delete st.comments[id];
      }, box.querySelector('.cmt-status'));
      if (!ok) { del.disabled = false; return; }
      refreshSchCommentUi(id);
      schCmtStatus(id, t('bug_comment_saved'));
    }
  });
}

// Computed once, because the in-page jumps below (a Stats bar that opens the Bug list,
// the Audio card that opens its tab) call showTab directly — under a one-tab link they
// must not walk out of it.
let SHARE_LOCKED_TAB;

function showTab(tab) {
  if (SHARE_LOCKED_TAB === undefined) SHARE_LOCKED_TAB = tabFromOnlyParam();
  if (SHARE_LOCKED_TAB && tab !== SHARE_LOCKED_TAB) return false;
  const btn = document.querySelector(`nav.tabs button[data-tab="${CSS.escape(tab)}"]`);
  const panel = document.getElementById('panel-' + tab);
  if (!btn || !panel) return false;
  document.querySelectorAll('nav.tabs button').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
  panel.classList.add('active');
  // The note boxes could not be measured while this panel was display:none, so size
  // them now that it has a layout.
  if (tab === 'Schedule') schFitNotes();
  return true;
}

// pushState throws on file:// and wherever the History API is blocked, so fall back to
// setting the hash directly — that still gives the tab a URL, just always a new entry.
function writeTabToUrl(tab, replace) {
  try {
    history[replace ? 'replaceState' : 'pushState']({ tab }, '', '#' + tab);
  } catch (e) {
    if (location.hash.replace(/^#/, '') !== tab) location.hash = tab;
  }
}

function initTabs() {
  // A ?only= link hides the other tabs and pins the view to that one, so a stray hash
  // (a stale bookmark, a pasted #Bug) cannot walk out of it.
  const locked = tabFromOnlyParam();
  if (locked) {
    document.querySelectorAll('nav.tabs button').forEach(b => {
      if (b.dataset.tab !== locked) b.hidden = true;
    });
  }
  initShareBox(locked);

  document.querySelectorAll('nav.tabs button').forEach(btn => {
    btn.addEventListener('click', () => {
      const tab = btn.dataset.tab;
      if (!showTab(tab)) return;
      if (tabFromHash() !== tab) writeTabToUrl(tab, false);
    });
  });

  const follow = () => {
    if (locked) { showTab(locked); return; }
    const tab = tabFromHash();
    if (tab) showTab(tab);
  };
  window.addEventListener('popstate', follow);   // Back / Forward
  window.addEventListener('hashchange', follow); // someone edited or pasted the URL

  // The handbook's section links stay in-page; letting them into the hash would drop
  // the tab from the URL and strand a reload on the default tab.
  document.addEventListener('click', e => {
    const a = e.target.closest('.aguide a[href^="#"]');
    if (!a) return;
    const target = document.getElementById(a.getAttribute('href').slice(1));
    if (!target) return;
    e.preventDefault();
    target.scrollIntoView({ behavior: 'smooth', block: 'start' });
  });

  const initial = locked || tabFromHash();
  if (initial) showTab(initial);
  // Always leave the current tab in the URL, so it can just be copied out of the bar.
  // '#tab' is fragment-only, so ?only= survives.
  writeTabToUrl(initial || document.querySelector('nav.tabs button.active').dataset.tab, true);
}

document.getElementById('refreshDataBtn').addEventListener('click', refreshLatestData);

// Header 🔑: set (or re-paste) the token from anywhere, and say straight away whether
// GitHub accepts it — a 401 otherwise only surfaces at the next save or upload.
async function setAndCheckGithubToken() {
  const entered = prompt(t('notes_token_prompt'), '');
  if (entered === null || !entered.trim()) return;
  const token = entered.trim();
  try { localStorage.setItem('cpaaDashboardGhToken', token); } catch (e) { /* localStorage unavailable */ }
  try {
    const resp = await fetch(`https://api.github.com/repos/${GITHUB_REPO}`, { headers: ghHeaders(token), cache: 'no-store' });
    if (resp.status === 401) { alert(t('token_check_401')); return; }
    if (!resp.ok) { alert(t('token_check_other', ghErr('GET', resp.status))); return; }
    const repo = await resp.json();
    const canWrite = !repo.permissions || repo.permissions.push;
    alert(canWrite ? t('token_check_ok', GITHUB_REPO) : t('token_check_readonly', GITHUB_REPO));
  } catch (err) {
    alert(t('token_check_other', String((err && err.message) || err)));
  }
}
document.getElementById('headerTokenBtn').addEventListener('click', setAndCheckGithubToken);

document.getElementById('themeToggle').addEventListener('click', () => {
  const root = document.documentElement;
  const cur = root.getAttribute('data-theme');
  root.setAttribute('data-theme', cur === 'dark' ? 'light' : 'dark');
  // Inline colours inside the notes are picked for the theme they are read in.
  applyNotesTheme();
});

// Same when nobody touched the toggle and the OS flips the theme under the page.
try {
  const scheme = window.matchMedia('(prefers-color-scheme: dark)');
  const onScheme = () => applyNotesTheme();
  if (scheme.addEventListener) scheme.addEventListener('change', onScheme);
  else if (scheme.addListener) scheme.addListener(onScheme);
} catch (e) { /* matchMedia unavailable */ }

document.getElementById('langToggle').addEventListener('click', () => {
  LANG = LANG === 'zh' ? 'en' : 'zh';
  try { localStorage.setItem('cpaaDashboardLang', LANG); } catch (e) { /* localStorage unavailable */ }
  applyStaticI18n();
  renderCompletion();
  renderSubFeatureBars();
  renderAssigneeBars();
  populateMissingSubFeatureFilter();
  populateMissingAssigneeFilter();
  renderMissingTable();
  renderStatsPanel();
  renderBugPanel();
  renderAudioPanel();
  renderComparePanel();
  renderQnaPanel();
  renderSchedulePanel();
  renderKnowledgePanel();
  renderVehicleTestPanel();
  renderDesignPanel();
  renderPretestPanel();
  renderTraceabilityPanel();
});

applyStaticI18n();
renderCompletion();
renderSubFeatureBars();
renderAssigneeBars();
populateMissingSubFeatureFilter();
populateMissingAssigneeFilter();
renderMissingTable();
document.getElementById('missingSweFilter').addEventListener('change', renderMissingTable);
document.getElementById('missingFeatureFilter').addEventListener('change', renderMissingTable);
document.getElementById('missingStatusFilter').addEventListener('change', renderMissingTable);
document.getElementById('missingLabelFilter').addEventListener('change', renderMissingTable);
document.getElementById('missingSubFeatureFilter').addEventListener('change', renderMissingTable);
document.getElementById('missingAssigneeFilter').addEventListener('change', renderMissingTable);
document.getElementById('missingSearch').addEventListener('input', renderMissingTable);
attachSortHandlers(document.getElementById('missingTbody').closest('table').querySelector('thead'), missingSortState, renderMissingTable);
renderStatsPanel();
renderBugPanel();
renderAudioPanel();
renderComparePanel();
renderQnaPanel();
renderSchedulePanel();

// Someone else may have marked a schedule task done since this page was built.
refreshSchedNotes().then(changed => { if (changed) renderSchedulePanel(); });

refreshAudioCats().then(changed => { if (changed) { renderAudioPanel(); renderStatsPanel(); } });

// Someone else may have answered a question or left a comment since this page was
// built, so pull qna_notes.json straight from the repo and redraw if it moved.
refreshQnaNotes().then(changed => { if (changed) renderQnaPanel(); });
renderKnowledgePanel();
renderDesignPanel();
renderVehicleTestPanel();
renderPretestPanel();
renderTraceabilityPanel();
initTabs();

// Ticks, conclusions or content saved since this page was built.
refreshDesign().then(changed => { if (changed) dsRedraw(); });

// A team correction saved from any browser should show up here on the next reload,
// without waiting for the nightly rebuild to bake it in.
refreshTeamOverrides().then(changed => {
  if (!changed) return;
  renderAssigneeBars();
  renderBugPanel();
});

// Risk marks saved from any browser since this page was built.
refreshBugRisks().then(changed => {
  if (!changed) return;
  rerenderRiskLists();
  if (!document.querySelector('.ptb-modal')) renderPretestPanel();
});
</script>
</body>
</html>
"""

html = HTML_TEMPLATE.replace("__DATA_JSON__", DATA_JSON).replace("__UPDATED_AT__", UPDATED_AT)

with open("dashboard.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Wrote dashboard.html,", len(html), "bytes")
