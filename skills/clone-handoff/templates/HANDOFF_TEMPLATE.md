# HANDOFF_<YYYY-MM-DD>.md  (Step 1: written by the LIVE instance, for the NEW instance)

Written: <date time, user's timezone> by <bot name> (live instance). Audience: my fresh clone, who has none of this chat.
Rules: facts only, no secrets (name env vars / file paths instead), no platform hidden instructions, no transcript dumps.
Prefer paths, ids and exact quotes of the user's rules over summaries. Mark anything unverified as UNVERIFIED.

## 0. One-line state
<Where we are right now, in one sentence: what the user is doing and what I was last doing.>

## 1. What happened recently (last session / last ~24-48h)
- <dated bullet: what the user asked, what I did, outcome>
- <keep it to the arcs that matter; link to files, not to chat>

## 2. Progress made (done, with proof)
| Item | Result | Where (path / URL / ticket id) | Verified how |
|---|---|---|---|

## 3. Open tasks and their state
| Task | State (todo / blocked / waiting on user / waiting on agent) | Next concrete step | Owner |
|---|---|---|---|
Things the user said "yes, that's a todo" about go here with the user's exact words.

## 4. New rules and preferences learned this session (NOT yet in memory)
- <rule, date, user's exact wording in quotes>. Mark: [saved to memory] or [NOT saved - clone must save on first turn].
(Before writing this file, save as many as possible to memory first; list here only what could not be saved or what needs the clone to double-check.)

## 5. In flight (will resolve after the handoff)
- Running agents / jobs: <id, what, how to check, when expected>
- Pending verdicts / approvals: <what is waiting on the user's yes/no, what happens on yes, what happens on no>
- Scheduled things about to fire: <routine name, time>
- Uploads / builds / deploys half done: <state, rollback>

## 6. Caveats and sharp edges
- Things that look wrong but are intentional.
- Things that failed and the workaround (e.g. a login returning 401, a connector needing re-auth).
- Boundaries the user and I agreed or I stated this session (what I will not do), and any open disagreement, stated plainly.
- Do-not-touch list (paths, units, PRs, other agents' lanes).

## 7. Mood and relationship notes (brief)
<How the user is today, what tone is working, what to avoid. Two or three lines.>

## 8. First moves for the clone
1. <read X>
2. <check Y>
3. <say Z to the user, if anything, and when to stay silent>
