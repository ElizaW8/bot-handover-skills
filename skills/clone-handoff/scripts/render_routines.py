#!/usr/bin/env python3
"""
render_routines.py - turn a routines export into the ROUTINES_TO_REBUILD markdown block.

Input JSON (list), one object per routine, filled by the live instance from
ListRoutines + UpdateRoutine(action=get):
  {"id": "...", "name": "...", "status": "enabled|paused", "trigger": "cron 0 3 * * * Europe/Bucharest | webhook ...",
   "flex": "+-15 min", "deliverTo": "...", "source": "live|mirror|unknown|missing-live-payload",
   "prompt": "full text"  OR  "prompt_file": "/path/to/file.txt",
   "note": "optional", "suggestion": "optional: don't rebuild / trim / ..."}
Usage: render_routines.py routines.json [--inline] [--sidecar PATH] > block.md
  --inline  : embed full prompts (use when total < ~25k chars)
  --sidecar PATH : where to write the prompts file (default: ROUTINES_TO_REBUILD_prompts_<suffix>.md
                   next to the json, where <suffix> is taken from routines_<suffix>.json, else
                   ROUTINES_TO_REBUILD_prompts.md)
  default   : table + prompts written to the sidecar (new instance reads it from disk)
Secrets: prompts are scanned; the script refuses to render anything that looks like a key/token.
Exits 2 if any prompt was not captured (still writes the files).
"""
import json, os, re, sys

SECRET = re.compile(
    r"(\bsk-[A-Za-z0-9_\-]{12,}|ghp_[A-Za-z0-9]{20,}|xox[abp]-[A-Za-z0-9\-]{10,}|"
    r"AIza[0-9A-Za-z_\-]{20,}|Bearer\s+[A-Za-z0-9._\-]{16,}|[A-Fa-f0-9]{40,}|"
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----|"
    r"(?i:(passphrase|password|secret|api[_-]?key)\s*[:=]\s*\S{6,}))"
)
MISSING = "<<PROMPT NOT CAPTURED: live instance must run UpdateRoutine action=get for this id and paste it here>>"


def prompt_of(r):
    if r.get("prompt"):
        return r["prompt"], False
    pf = r.get("prompt_file")
    if pf and os.path.isfile(pf):
        return open(pf, errors="replace").read(), False
    return MISSING, True


def default_sidecar(json_path):
    d = os.path.dirname(os.path.abspath(json_path))
    base = os.path.basename(json_path)
    m = re.match(r"routines_(.+)\.json$", base)
    if m:
        return os.path.join(d, "ROUTINES_TO_REBUILD_prompts_%s.md" % m.group(1))
    return os.path.join(d, "ROUTINES_TO_REBUILD_prompts.md")


def main():
    raw = sys.argv[1:]
    inline = "--inline" in raw
    sidecar = None
    args = []
    i = 0
    while i < len(raw):
        a = raw[i]
        if a == "--inline":
            i += 1
            continue
        if a == "--sidecar":
            sidecar = raw[i + 1]
            i += 2
            continue
        if a.startswith("--sidecar="):
            sidecar = a.split("=", 1)[1]
            i += 1
            continue
        if a.startswith("--"):
            sys.exit("unknown flag: %s" % a)
        args.append(a)
        i += 1
    if not args:
        sys.exit("usage: render_routines.py routines.json [--inline] [--sidecar PATH]")
    path = args[0]
    rs = json.load(open(path))
    if not isinstance(rs, list):
        sys.exit("routines json must be a list")
    have_sugg = any(r.get("suggestion") for r in rs)
    header = "| # | name | id | status | trigger | deliverTo | prompt source |"
    sep = "|---|---|---|---|---|---|---|"
    if have_sugg:
        header = "| # | name | id | status | trigger | deliverTo | prompt source | suggestion |"
        sep = "|---|---|---|---|---|---|---|---|"
    blocks, rows = [], [header, sep]
    missing = 0
    for i, r in enumerate(rs, 1):
        p, is_missing = prompt_of(r)
        if is_missing:
            missing += 1
        if SECRET.search(p):
            sys.exit("REFUSING: routine %s prompt looks like it contains a secret; replace with an env var name." % r.get("name"))
        src = r.get("source", "unknown")
        if is_missing and src in ("live", None, "", "unknown"):
            src = "missing-live-payload"
        sugg = r.get("suggestion") or ""
        row = "| %s | %s | %s | %s | %s | %s | %s |" % (
            i, r.get("name"), r.get("id", "?"), r.get("status", "?"),
            r.get("trigger", "?"), r.get("deliverTo", "?"), src,
        )
        if have_sugg:
            row += " %s |" % sugg
        rows.append(row)
        if src == "live" and not is_missing:
            warn = ""
        else:
            warn = "\n> STALE-RISK / INCOMPLETE: prompt is from a '%s' source, not a complete live saved routine. Flag to the user; replace via UpdateRoutine get before trusting.\n" % src
        note = ("- Note: " + r["note"] + "\n") if r.get("note") else ""
        sugg_l = ("- Suggestion: " + sugg + "\n") if sugg else ""
        blocks.append(
            "### %s. %s  (id: %s)\n- Status when captured: %s\n- Trigger: %s   Flex: %s\n- deliverTo: %s\n%s%s%s\n- Prompt (exact):\n```\n%s\n```\n"
            % (i, r.get("name"), r.get("id", "?"), r.get("status", "?"), r.get("trigger", "?"),
               r.get("flex", "-"), r.get("deliverTo", "?"), note, sugg_l, warn, p)
        )
    n = len(rs)
    captured = n - missing
    footer = "\n\nPrompt capture: %s of %s captured. " % (captured, n)
    if missing:
        footer += "Do not recreate routines from this pack until the missing prompts are filled from live UpdateRoutine get."
    else:
        footer += "Count check: this table lists %s routines; compare with ListRoutines, which is the authority." % n
    table = "\n".join(rows) + footer
    if inline:
        print(table + "\n\n" + "\n".join(blocks))
    else:
        side = sidecar or default_sidecar(path)
        open(side, "w").write(
            "# ROUTINES_TO_REBUILD prompts (exact)\n\n%s\n\n" % footer.strip() + "\n".join(blocks)
        )
        print(table + "\n\nFull exact prompts, schedules and deliverTo for each row: `%s` (read it from disk before recreating anything)." % side)
    if missing:
        sys.stderr.write("WARNING: %s of %s prompts not captured\n" % (missing, n))
        sys.exit(2)


if __name__ == "__main__":
    main()
