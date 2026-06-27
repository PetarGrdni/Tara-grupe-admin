# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

`Tara-grupe-admin` is a single-purpose automation: a Telegram bot that posts a
daily "Daily CHECKINS" message with a grid of inline-button links (crypto/airdrop
mini-app referral links and social profiles) to a set of Telegram channels. It
runs entirely on GitHub Actions on a schedule — there is no server, web app, or
database.

## Layout

The whole project is two meaningful files:

- `backend/bot/simple_poster.py` — the entire program. Defines the channel list
  (`CHANNELS`), the message text, and `ALL_BUTTONS` (the `InlineKeyboardMarkup`
  layout), then `asyncio.run(post())` sends the message with the keyboard to each
  channel in turn (1s delay between sends, per-channel error handling).
- `.github/workflows/daily-post.yml` — the scheduler and runtime. Installs deps
  inline and runs the poster.

## How it runs

There is no local build or test setup. Execution happens in CI:

- **Schedule:** three cron triggers daily (13:00, 16:00, 19:00 UTC), plus manual
  `workflow_dispatch`.
- **Runtime:** Python 3.11. Dependencies are installed inline in the workflow
  (`python-telegram-bot`, `python-dotenv`, `apscheduler`, `pytz`) — there is no
  `requirements.txt`. If you add an import, add the package to the workflow's
  `Install dependencies` step.
- **Entrypoint:** `python backend/bot/simple_poster.py`.

To run locally for testing, set the token and invoke the script directly:

```bash
export TELEGRAM_BOT_TOKEN=<token>
pip install python-telegram-bot python-dotenv apscheduler pytz
python backend/bot/simple_poster.py
```

## Configuration & secrets

The bot token comes from the `TELEGRAM_BOT_TOKEN` environment variable, sourced
from the GitHub Actions secret of the same name. There are no other config files.

## Making changes

- To change what gets posted: edit `MESSAGE_TEXT`, `ALL_BUTTONS`, or `CHANNELS`
  in `simple_poster.py`. Buttons are a list of rows, each row a list of
  `InlineKeyboardButton(label, url=...)`.
- To change when it posts: edit the `schedule.cron` entries in the workflow
  (UTC times).

## Git workflow

Active development branch: `claude/claude-md-docs-jiamep`. Commit with clear
messages and push with `git push -u origin claude/claude-md-docs-jiamep`. Do not
push to `main` without explicit permission, and do not open a PR unless asked.
