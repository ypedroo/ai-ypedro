# skills

Single master repository for my agent skills, shared across every AI agent CLI
on this machine. Each harness's `skills/` directory stays a **real directory**
whose entries are symlinks into this repo — so one edit here reaches all of them.
Inspire by Fabio Akita's [my-skills](https://github.com/akitaonrails/my-skills).  

## Layout

Flat: one directory per skill, each with a `SKILL.md`.

## Consumers

| Harness | Skills directory | How it links |
| --- | --- | --- |
| Claude Code | `~/.claude/skills` | per-skill symlinks |
| Codex | `~/.codex/skills` | per-skill symlinks |
| Cursor | `~/.cursor/skills` | per-skill symlinks |
| opencode | `~/.config/opencode/skills` | real dir: per-skill symlinks + opencode-only entries |
| opencode (checkout) | `~/opencode/.opencode/skills` | per-skill symlinks |
| Kimi | `~/.kimi-code/skills` | whole-dir symlink → this repo |
| shared | `~/.agents/skills` | per-skill symlinks |
| alias | `~/skills` | symlink → `~/.claude/skills` |

Per-skill symlinks rather than replacing each `skills/` with one directory
symlink: the harness directories also hold entries that must **not** live here
(see below), and per-skill links let those sit alongside untouched.

## External components (inventory + update procedure)

Third-party skills and plugins installed around this repo. None of them
auto-update; re-check occasionally.

| Component | Source | Where it lives | Update procedure |
| --- | --- | --- | --- |
| humanizer | [blader/humanizer](https://github.com/blader/humanizer) | vendored in this repo (`humanizer/`) | re-pull upstream, strip `.git`, run `python3 humanizer/scripts/validate-package.py` |
| simplify | adapted from Addy Osmani's [agent-skills](https://github.com/addyosmani/agent-skills) | this repo (`simplify/`) | one-time adaptation; diff upstream manually when it drifts |
| run-tests, test-anti-patterns, assertion-quality, dotnet-webapi, optimizing-ef-core-queries, analyzing-dotnet-performance, dotnet-breaking-changes, convert-to-cpm, directory-build-organization, migrate-dotnet9-to-dotnet10, migrate-nullable-references | [dotnet/skills](https://github.com/dotnet/skills) `plugins/<plugin>/skills/<name>` @ `9eaf7c5` (MIT) | vendored in this repo, one folder per skill | re-pull each folder from upstream, keep the added `LICENSE`, skip `.agent.md` files |
| ui-ux-pro-max, design-system | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) `.claude/skills/<name>` @ `11ca2b3` (MIT) | vendored in this repo | re-pull, strip `.git` and `__pycache__`, keep the added `LICENSE`, run upstream `scripts/validate-csv.py` |
| video-lesson | [YudiG12/ganeko-skills](https://github.com/YudiG12/ganeko-skills) `skills/beta/video-lesson` @ `187e040` (MIT) | vendored in this repo, with local changes (Claude Code only) | diff against upstream, re-apply the changes listed in `video-lesson/README.md`, keep the added `LICENSE`; `engine/node_modules` comes from `video-lesson/scripts/setup.sh` |
| dotnet plugin (C# language server) | [dotnet/skills](https://github.com/dotnet/skills) marketplace | installed around this repo (Claude Code and Copilot only) | `/plugin marketplace add dotnet/skills`, then `/plugin update dotnet@dotnet-agent-skills` |


## Rules

`.gitignore` blocks `.venv/`, `__pycache__/`, binaries (`*.pdf`, images,
archives), and credential-shaped files (`.env`, `*.key`, `*token*`,
`*secret*`). Assessment PDFs and anything resembling a key or token must never
be committed here — the repo is public.

`humanizer` is vendored from <https://github.com/blader/humanizer> with its
`.git` stripped. Re-pull upstream manually if it needs updating.

## Adding a skill

```sh
mkdir ~/Projects/my-skills/<name>          # add SKILL.md
for h in ~/.claude/skills ~/.agents/skills ~/.codex/skills ~/opencode/.opencode/skills; do
  ln -s ~/Projects/my-skills/<name> "$h/<name>"
done
```

Harnesses read `SKILL.md` at startup, so restart a running agent to pick up a
newly added skill.
