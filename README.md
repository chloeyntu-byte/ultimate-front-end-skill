# ultimate-front-end-skill

An agent skill (Claude Code / Codex) for designing, building and reviewing web and app UI — and for fixing interfaces that "look AI-generated". The instructions are in Chinese.

`web-ui-frontend/SKILL.md` is the entry point. It routes the agent to:

- **Direction** — Anthropic Frontend Design; UI/UX Pro Max local search for styles, palettes and font pairings (`scripts/search.py`, stdlib only).
- **Review & polish** — Impeccable manuals (critique, audit, bolder/quieter, distill, polish, animate, typeset), Hallmark floor rules, themes and `sloplint`.
- **Motion & feel** — Emil Kowalski's 15 web animation / interaction guides and cheatsheets.
- **Borrowed styles** — Awesome DESIGN.md: design tokens of 84 well-known product sites.
- **Components** — a selection guide for BoardUI, Bencho, HeroUI, beUI / beUI Pro, Libraries.dev and Watermelon UI.
- **Release** — a pre-publication checklist for static sites and open-source front ends.

## Install

```sh
git clone https://github.com/chloeyntu-byte/ultimate-front-end-skill.git
ln -s "$PWD/ultimate-front-end-skill/web-ui-frontend" ~/.claude/skills/web-ui-frontend   # or ~/.codex/skills/
```

BoardUI's agent notes are not redistributed; fetch them with `python3 web-ui-frontend/references/upstream/boardui/fetch.py`.

## Third-party content

`web-ui-frontend/references/upstream/` holds pinned snapshots of third-party skills, each with its original license file. See [NOTICE.md](NOTICE.md) for sources, commits and licenses. Original material in this repository (the `SKILL.md` and the files directly under `references/`) is MIT licensed.
