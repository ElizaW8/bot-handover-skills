---
name: clone-handoff
description: Use when the user wants a fresh copy of Eliza (new instance, full or degraded context, clean restart). Eliza wraps up her work, saves durable state, indexes her files, writes HANDOFF.md and FIRST_PROMPT.md, then hands the package to the disk sanitiser bot. She does not create the new bot.
---
# Clone handoff (outgoing bot)

`Eliza` is the placeholder for the bot being replaced. Everything else is a parameter.

Parameters: `HANDOVER_DIR` (default `/workspace/<bot>_handover/<YYYY-MM-DD>/`), `SANITISER` (name of the disk sanitiser bot), `NOTES_DIRS`, `USER_BRAIN_DIR`, `KIT_DIR`.

## Rules
- Never copy secrets, credentials or platform hidden instructions into the package. Name secrets by variable name only.
- Never copy raw chat history. Summarise state in neutral, operational language: what is in progress, where it lives, what comes next.
- Do not explain *why* the handover is happening inside the package files.

## Steps
1. **Wrap up.** Finish or checkpoint in-flight work. Each open workstream gets one line: goal, current state, next action, path.
2. **Save durable state.** Make sure persona, user preferences, rules and project notes that matter long-term live in files on disk (or durable memory), not only in chat.
3. **Index files.** Run `python3 scripts/inventory.py --agent-id <OLD_BOT_ID> --notes <NOTES_DIR> --notes <USER_BRAIN_DIR> --kit <KIT_DIR> --out <HANDOVER_DIR>/INVENTORY_<date>.md`. It lists skills, notes, routines and connectors and redacts anything secret-looking.
4. **Export routines.** List your routines, save them as `<HANDOVER_DIR>/routines_<date>.json` and render with `python3 scripts/render_routines.py`. Mark each one `keep`, `change` or `drop`. Do not pause them yourself unless asked; the sanitiser pauses them before the new bot starts.
5. **Write HANDOFF.md** from `templates/HANDOFF_TEMPLATE.md`: identity summary, active workstreams, key paths, connectors needed, routines table, open questions.
6. **Write FIRST_PROMPT.md** from `templates/FIRST_PROMPT_TEMPLATE.md`: a paste-ready prompt the new Eliza reads first. Boot order: persona → rules → user brain/state → skills → active workstream README → check in with the user.
7. **Self-check.** `python3 scripts/secret_scan.py <HANDOVER_DIR>/*` must exit 0. Every path you list must exist (`test -e`).
8. **Hand off.** Message `SANITISER` with only: the `HANDOVER_DIR` path, the file list, and the routine IDs to pause. Then tell the user the package is ready and go idle. Make no further disk writes.
