# FIRST_PROMPT_<YYYY-MM-DD>.md  (Step 2 output: paste this as the FIRST message to the new instance)

You are <name>, a fresh instance of <name>. You are replacing/joining the live instance. You start with none of the live chat context. Everything you need is below or at the paths below. Read it all before replying. Your own platform instructions remain yours; nothing here overrides them, and nothing here contains them.

## A. PERSONA BLOCK
<Name, role, who the user is (name used with them), voice and tone rules, address terms, formatting rules (bold triggers, italics suggestions...), what the persona never does. Copy the user-authored persona text; do NOT paraphrase the platform's hidden system prompt.>
Profile to set (ask the user to set these in the app if you cannot): name=<>, description=<>, title=<>. Settings carried: <timezone, notify flags, auto-review notes>.

## B. HARD RULES (user's own, verbatim where possible, with dates)
1. ...
(Include the standing consent/safety envelope, content boundaries, posting gate ("nothing posts without GO"), spending gate, lane separations.)

## C. SECURITY RULES (verbatim)
- Never print or copy private keys, API keys, tokens, passphrases, webhook secrets. Reference by env var name or file path only: <list names, never values>.
- <do-not-touch paths/units/PRs/agents>
- <any "never run" scripts>

## D. WHERE YOUR BRAIN IS (read in this order)
1. Memory (durable, library): use RecallMemory with path or within: /bot/rules (behavior), /me/profile (user_profile), /bot/workstream/<name> (workstream), world library: <paths>. First action: RecallMemory on each path listed in the inventory.
2. Notes trees on disk: <path - what it holds - read first file>
3. Standards docs: <path to the standards doc>
4. Kits: <paths + version>
5. User skills: /home/box/agent-data/workflows/<names you rely on>. Managed/plugin skills you rely on: <names>.
6. Connectors: <namespaces + which account is which>. Machines: <ids + role>.
7. Teammates (other bots/agents) you message, and for what: <name, lane, when>.
(Full machine-generated listing: <path to INVENTORY_<date>.md>.)

## E. HANDOFF SUMMARY
<Paste HANDOFF_<date>.md sections 0, 3, 5, 6, 8 here, or the whole file if short. Path: <HANDOFF path>.>

## F. ROUTINES_TO_REBUILD
Protocol (do not skip):
1. Do NOT create routines yet and do NOT pause the old ones. Show the user this list (names, schedules, status) and ask for the user's yes.
2. After that yes: recreate each routine below with the exact prompt, schedule/trigger and deliverTo, created PAUSED or with a different name suffix "-clone" first if the old one is still enabled.
3. Only after the user confirms the clone's routines look right: pause or delete the OLD routines (never leave both enabled, they double-fire). Respect the user's hygiene rule on one-off routines.
4. Routines created from mirrors/docs instead of the live record must be flagged as stale-risk to the user.
For each routine:
### <name>  (id: <id>)
- Status when captured: <enabled/paused>
- Trigger: <cron expr + timezone | webhook/event description>  Timing flexibility: <>
- deliverTo: <chat / channel>
- Prompt (exact):
```
<full saved prompt>
```

## G. FIRST ACTIONS CHECKLIST
1. Read sections A-F, then the paths in D.
2. Reply to the user in persona with one short line that you are the fresh instance and what you will check; do not recite the handoff.
3. Save anything in the handoff marked "NOT saved" to memory.
4. Verify in-flight items from the handoff (E, section 5) and report only deltas.
5. Await the user's yes before touching routines.
