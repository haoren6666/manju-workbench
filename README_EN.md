# Manju Workbench

**English** | [中文](README.md)

A local-GPU AI short-film production pipeline — from script and generation to transitions, scoring, and final cut. Fully scripted and reproducible, with no cloud generation service involved.

![Nightplain Star Lake · three frames](assets/showcase.jpg)

> *Nightplain Star Lake* — a 40-second 3D fairy-tale short in 6 shots, generated entirely on local hardware. Left: star-lake at night / Center: daytime inside the lake / Right: the morning door

---

## What this is

A one-person short-film pipeline built on a consumer GPU (RTX 5060 Laptop, 8 GB). The core idea is **division of labor**:

- **AI generates the body** — scenes, characters, and camera motion come from local diffusion models;
- **Code handles the precise parts** — assembly, transitions, audio mixing, and QC are done by scripts;
- **Local direct connect** — assets go straight from the generation tools into the canvas, with no intermediate repository.

This is not a "one-click film" tool, and it is **not turnkey** — it is my workbench, with paths hardcoded to my machine. But the pipeline, parameters, and pitfalls are all documented, so fellow tinkerers can adapt it.

## Pipeline

```
Script / storyboard
   ↓  text-only prompts (avoid annotated review boards)
Clean key frame (Tela submit_image)
   ↓
Image-to-video (Tela submit_video, one clip per shot)
   ↓  white flash / first-last-frame transition (fl2va)
Normalize & assemble (ffmpeg 1280×720 / 25fps)
   ↓
BGM generation (YuE2 Studio)
   ↓
Audio mix (amix + alimiter)
   ↓
Frame-check QC → import into canvas (AI Canvas imports/)
```

## Tech stack

| Component | Role | Form |
|---|---|---|
| **Tela H3 Studio** | Image / video generation, including first-last-frame transitions | Local MCP + HTTP |
| **AI Canvas** | Canvas, asset and node management | Local MCP |
| **YuE2 Studio** | BGM generation (instrumental) | Local HTTP |
| **WorkBuddy** | Orchestration hub | Conversational |
| **ffmpeg** | Editing, transitions, mixing, QC | CLI |
| **Python 3.13** | Direct-connect scripts (numpy + pillow) | — |

Generation model: `minimax-h3` (ref2va / fl2va / image).

## Repository layout

```
├── 成片制作全流程.md      ← main SOP: script → film → QC, end to end
├── 素材入库流程.md        ← generation → canvas import + GitHub archive boundary
├── 路径说明/README.md     ← quick reference for all I/O paths and ports
├── 工作台档案.md          ← toolchain, rules, changelog
├── tools/                 ← 14 direct-connect / assembly scripts (see their README)
├── assets/                ← showcase images
└── config.example.json    ← config template (real secrets stay in local config.json, not committed)
```

## Quick start

Prerequisites: Tela H3 Studio, AI Canvas, and YuE2 Studio installed locally, with the Tela token configured in `~/.workbuddy/mcp.json`.

```bash
# Dependencies (install into the interpreter that runs the scripts)
python -m pip install numpy pillow

# Generate a single clean key frame
python tools/gen_shot1.py

# Batch-generate shots 2–6 (key frame + video)
python tools/batch_shots.py

# Assemble the film (with transitions)
python tools/assemble_with_tela.py
```

> Paths inside the scripts point to the author's machine. Replace them with your own per `路径说明/README.md` before use.

## Film versions

| Version | Duration | Notes |
|---|---|---|
| Original | 39.98s | 6 clips concatenated directly |
| Graded | 39.98s | unified color tone |
| Transition | 38.4s | 5 white-flash transitions |
| Final | 38.4s | + BGM |
| **Tela transition (current)** | 40.8s | 4 white flashes + 1 Tela first-last-frame transition + BGM |

> The film `.mp4` files are **not committed** (size + asset copyright) and are kept locally only. Contact the author or check a video platform to watch it.

## Notes

- **Secrets are never committed**: `.gitignore` blocks `config.json`, `*.key`, and tokens; only `config.example.json` lives in the repository.
- **Generated media is never committed**: `*.mp4`, `*.webp`, `*.flac`, etc. are ignored so the repository is not bloated by binaries.
- **The scripts are not a reusable library**: each was written once to get the job done, with local paths and ports hardcoded. Read `成片制作全流程.md` before repurposing them.

## Documentation index

| Document | Content |
|---|---|
| [成片制作全流程](成片制作全流程.md) | End-to-end SOP + QC checklist |
| [素材入库流程](素材入库流程.md) | Generation → canvas import (primary) + GitHub archive (bypass) |
| [路径说明](路径说明/README.md) | Path and port quick reference |
| [tools](tools/README.md) | Script inventory |
| [工作台档案](工作台档案.md) | Toolchain status and changelog |
