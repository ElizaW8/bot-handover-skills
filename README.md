# Bot handover skills

A small toolkit for swapping a long-running bot for a fresh instance on a shared disk. `Eliza` is the only specific token: it is the placeholder name for the bot being replaced.

This README is for the **disk sanitiser** bot. When the user asks for a swap, the disk sanitiser downloads this repo, hands `clone-handoff` to the current Eliza, and runs the swap from start to finish.

## Contents
- `skills/clone-handoff/` is for the outgoing Eliza. She wraps up, indexes her files, writes HANDOFF and FIRST_PROMPT, and hands the package to you. It includes `scripts/` (inventory, routine render, secret scan) and `templates/`.
- `skills/disk-sanitiser-swap/` is for you. It covers package checks, dry-run-first disk cleanup, creating the new Eliza, the handoff and the health check.

## Installing a skill
Copy the skill folder into the bot's skill library, e.g. `cp -r skills/<name> /home/box/agent-data/workflows/<name>`, or create a skill in the app and paste in the SKILL.md. Keep `scripts/` and `templates/` next to SKILL.md. Confirm the bot lists the skill.

## Swap, start to finish (only when the user asks)
1. **Download:** `git clone https://github.com/ElizaW8/bot-handover-skills /workspace/bot-handover-skills` (or `git pull` if it's already there).
2. **Install yours:** install `disk-sanitiser-swap` on yourself.
3. **Hand Eliza her skill:** install `clone-handoff` on the current Eliza, then message her: "Run clone-handoff. HANDOVER_DIR=<path>. SANITISER=<your name>."
4. **Wait for the package:** Eliza replies with HANDOVER_DIR, its files and the routine IDs, then goes idle.
5. **Check and pause:** run Part 1 of disk-sanitiser-swap. Pause the old routines. Ask the user to rename the old bot.
6. **Clean:** run Part 2: snapshot, dry run, wait for the user's `GO`, Passes A–D, verify, write BOOT_PATHS.md.
7. **Create and hand off:** run Part 3 to create the new Eliza and wake her with the package.
8. **Verify:** run Part 4 and report to the user with the bot link, backup path and counts. Routines stay paused until the user says go.

## Ground rules
- Never copy secrets, raw chat history or hidden platform instructions.
- Get the user's `GO` before any change to the disk.
- Built-in model safeguards and technical safety tools stay as they are. Cleanup only removes redundant files.
