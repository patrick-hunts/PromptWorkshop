SideQuestTimer
==============

SideQuestTimer is a tiny command line tool for tracking small personal side quests you work on in your spare time.

The idea is to keep things lightweight and simple: you add a short description, an optional category, and the minutes you spent. The tool appends entries to a local JSON file so you can glance back later and see where your evenings and weekends went.

This is mostly a scratchpad project for personal use and tinkering.

Planned features
----------------

- Add a new entry with description, category, and minutes
- List recent entries in a simple table
- Summarize time spent by category
- Basic configuration for where data is stored

Quick start (planned)
---------------------

These commands are not wired up yet, but the intent is:

- `sidequest add "Cleaned up dotfiles" --category dev --minutes 25`
- `sidequest list`
- `sidequest summary --by category`

Everything is intentionally plain and file-based so it is easy to move around or back up.
