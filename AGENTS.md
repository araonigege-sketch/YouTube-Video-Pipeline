# Agent instructions

This repository makes videos for several YouTube channels. Before doing anything:

- **By Design With Joe** (shipping & logistics): read `docs/HANDOFF.md` and follow its reading order.
- Any channel: `CLAUDE.md` is the operating guide (it's written for Claude but applies to every agent), and
  `docs/owner-brief.md` holds the owner's standing decisions, which override everything else.

Never write or change the owner's scripts. Never use AI-generated images or footage. API keys come only from
environment variables (`ELEVENLABS_API_KEY`, `PIXABAY_API_KEY`); never ask for them in chat or write them to files.
