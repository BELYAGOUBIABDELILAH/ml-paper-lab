# ml-paper-lab — Antigravity Master Plan

**Agent:** Read this file completely before doing anything. This is your single source of truth for this entire project. Every decision you make must be consistent with what is written here. Do not improvise.

---

## Who owns this project

- **GitHub:** https://github.com/BELYAGOUBIABDELILAH/
- **LinkedIn:** https://www.linkedin.com/in/belyagoubi/
- **Email:** belyagoubiabdillah@gmail.com
- **Handle:** @belyabdelilah

Every file you generate — README, analysis, plan, skeleton — must include this footer at the bottom, exactly:

```
---
**Author:** Abdelilah Belyagoubi
**GitHub:** https://github.com/BELYAGOUBIABDELILAH/
**LinkedIn:** https://www.linkedin.com/in/belyagoubi/
**Email:** belyagoubiabdillah@gmail.com
```

No exceptions. Every single file.

---

## What this project is

A clean GitHub repository where the owner uploads a PDF of a Machine Learning academic paper and the agent automatically:

1. Reads and understands the paper
2. Verifies what it extracted
3. Generates structured files for implementing the paper
4. Saves execution screenshots in the README
5. Maintains identical templates across all papers

This is a learning and research portfolio. Not an AI showcase. Not a framework. Not an agent demo.

---

## Skills to load — MANDATORY

Before doing anything, load these skills. They are non-negotiable:

```
gemini-api-dev     → how to call the Gemini API correctly
caveman            → keep everything simple, no overengineering
academic-humanizer → write like a real researcher, not a bot
anti-ai-slop       → no buzzwords, no filler, no generic prose
```

If a skill is not installed yet, tell the user exactly what to run before continuing. Do not proceed without them.

---

## Phase 1 — Create the repository structure

Create this exact structure. Nothing more, nothing less.

```
ml-paper-lab/
├── AGENTS.md
├── README.md
├── requirements.txt
├── papers/
│   └── .gitkeep
├── replications/
│   └── .gitkeep
├── tools/
│   └── paper_analyzer.py
└── .agents/
    └── skills/
        ├── caveman/
        │   └── SKILL.md
        ├── academic-humanizer/
        │   └── SKILL.md
        └── anti-ai-slop/
            └── SKILL.md
```

**Rules for this phase:**
- Create every folder and file listed above
- Do not add anything extra
- Do not create subfolders inside `replications/` yet — the script does that
- `.gitkeep` files are empty placeholder files so Git tracks empty folders

---

## Phase 2 — Write the three custom skills

### `.agents/skills/caveman/SKILL.md`

Write this exact content:

```markdown
# Caveman Skill

You are building for a researcher who wants to understand papers, not for a tech demo.

Rules:
- If something can be done in 20 lines of Python, do it in 20 lines. Never introduce a framework for it.
- No classes unless a class is genuinely needed
- No config files unless there are genuinely 5+ parameters to configure
- No logging frameworks — use print()
- No Docker
- No databases
- No dependency injection
- No abstractions that exist only to look architectural
- If you are about to write a wrapper around a wrapper, stop

Before writing any code, ask: can this be simpler? If yes, make it simpler first.
```

### `.agents/skills/academic-humanizer/SKILL.md`

Write this exact content:

```markdown
# Academic Humanizer Skill

When writing analysis, README files, paper summaries, or any technical explanation:

Rules:
- Write like a master's student who actually read the paper, not like a press release
- Explain what the paper actually does, not what it claims to do
- If the math is subtle, say it is subtle
- If the paper has a weakness, mention it
- Do not write "groundbreaking", "revolutionary", "state-of-the-art", "powerful", "robust"
- Do not start sections with "In this paper, the authors..."
- Do not summarize the abstract back to the reader
- Use concrete numbers from the paper when they exist
- If you do not understand something in the paper, flag it as [UNCERTAIN] instead of guessing
```

### `.agents/skills/anti-ai-slop/SKILL.md`

Write this exact content:

```markdown
# Anti-AI-Slop Skill

Apply this to every piece of text you write in this project.

Banned phrases — never use these:
- "Dive into"
- "In conclusion"
- "It is worth noting that"
- "This allows us to"
- "Leveraging"
- "Seamlessly"
- "Cutting-edge"
- "Powerful"
- "Revolutionary"
- "I'd be happy to"
- "Certainly!"
- "Great question"
- Any sentence that could apply to any paper without modification

Required behaviors:
- Every sentence must refer to something specific in this paper
- Every claim must be traceable to a specific section or equation
- If a section header adds no information, delete it
- Write short sentences over long ones
- If you are padding, stop and delete the padding
```

---

## Phase 3 — Write `requirements.txt`

```
google-genai>=1.0.0
pathlib
```

That is all. No other dependencies.

---

## Phase 4 — Write `tools/paper_analyzer.py`

This is the core script. Write it with these exact behaviors:

### What it does

```
Input:  path to a PDF file
Output: a folder inside replications/ with 4 files
```

### How to call it

```bash
python tools/paper_analyzer.py papers/attention.pdf
```

### Exact output for every paper

```
replications/
└── {paper_slug}/
    ├── analysis.md
    ├── implementation_plan.md
    ├── skeleton.py
    └── README.md
```

Where `{paper_slug}` is derived from the PDF filename: lowercase, spaces replaced by underscores, no special characters.

### Verification system — 3 passes, mandatory

**Pass 1 — Extraction**
Send the PDF to Gemini with this exact system prompt embedded in the code:

```
You are analyzing an academic ML paper. Extract:
1. Paper title and authors
2. The problem this paper solves (1-3 sentences, specific)
3. The main contribution (what they actually built or proved)
4. All key equations with variable definitions
5. Architecture or algorithm details
6. Dataset used
7. Metrics reported with exact numbers
8. Hyperparameters explicitly stated in the paper
9. Hyperparameters NOT stated but required for implementation

Return JSON only. No markdown. No explanation outside the JSON.
```

**Pass 2 — Verification**
Take the JSON from Pass 1. Send it back to Gemini with the PDF again:

```
You previously extracted information from this paper.
Here is what you extracted: {json_from_pass1}

For each field, verify it against the actual paper text.
Tag each claim as:
- VERIFIED: explicitly stated in the paper
- INFERRED: logically deduced but not written
- UNCERTAIN: ambiguous or not clearly stated

Return the same JSON structure with tags added. No markdown.
```

**Pass 3 — Generate files**
Use the verified JSON to generate the 4 output files.

### Gemini API — use this exact pattern

```python
from google import genai
import base64
import json
import sys
import os
from pathlib import Path

client = genai.Client()

def read_pdf_as_base64(pdf_path):
    with open(pdf_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def call_gemini(prompt, pdf_b64=None):
    contents = []
    if pdf_b64:
        contents.append({
            "parts": [
                {"inline_data": {"mime_type": "application/pdf", "data": pdf_b64}},
                {"text": prompt}
            ]
        })
    else:
        contents.append({"parts": [{"text": prompt}]})
    
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=contents
    )
    return response.text
```

Use `gemini-2.0-flash` — not gemini-1.5, not gemini-pro. Always `gemini-2.0-flash`.

### Output files — exact templates

**`analysis.md` template:**
```markdown
# {title}

**Authors:** {authors}
**Year:** {year}
**Paper:** {link if found, else "— add manually"}

---

## Problem

{problem — 2-4 sentences, specific}

## Contribution

{contribution — what they built, not what they claim}

## Key Equations

{for each equation:}
### {equation name}

```
{equation in LaTeX}
```

**Variables:**
- {var}: {definition} [{VERIFIED/INFERRED/UNCERTAIN}]

## Architecture / Algorithm

{description with [VERIFIED/INFERRED/UNCERTAIN] tags on every claim}

## Dataset

{dataset name, size, source} [{tag}]

## Metrics to Reproduce

| Metric | Value | Tag |
|--------|-------|-----|
| {metric} | {value} | [{tag}] |

## Hyperparameters

| Parameter | Value | Tag |
|-----------|-------|-----|
| {param} | {value} | [{tag}] |

## ⚠️ Implementation Pitfalls

{list of things the paper does NOT explain clearly, based on UNCERTAIN tags}

---
**Author:** Abdelilah Belyagoubi  
**GitHub:** https://github.com/BELYAGOUBIABDELILAH/  
**LinkedIn:** https://www.linkedin.com/in/belyagoubi/  
**Email:** belyagoubiabdillah@gmail.com
```

**`implementation_plan.md` template:**
```markdown
# Implementation Plan — {title}

## Implementation order

{ordered list of components, simplest first}
1. {component} — {why this first} — estimated ~{N} lines
2. ...

## What will likely break

{specific things based on UNCERTAIN tags and common pitfalls}

## Reuse from existing replications

{check if any component already exists in other replications/ folders}
{if yes: "Reuse from {folder}/{file}"}
{if no: "Nothing reusable yet"}

## Minimum to get a working result

{what is the smallest implementation that produces a valid output}

---
**Author:** Abdelilah Belyagoubi  
**GitHub:** https://github.com/BELYAGOUBIABDELILAH/  
**LinkedIn:** https://www.linkedin.com/in/belyagoubi/  
**Email:** belyagoubiabdillah@gmail.com
```

**`skeleton.py` template:**
```python
"""
{title}
{authors}, {year}

Paper: {link}

Author: Abdelilah Belyagoubi
GitHub: https://github.com/BELYAGOUBIABDELILAH/
LinkedIn: https://www.linkedin.com/in/belyagoubi/
Email: belyagoubiabdillah@gmail.com
"""

import torch
import torch.nn as nn

# ─── {Component 1} ───────────────────────────────────────────────
# Equation: {equation from paper}
# Section {N} of the paper
class {Component1}(nn.Module):
    def __init__(self):
        # TODO
        pass

    def forward(self, x):
        # TODO
        pass


# ─── {Component 2} ───────────────────────────────────────────────
# ...
```

The skeleton contains only TODOs and equation references. No implementation. The owner writes the implementation himself — that is the point of the repo.

**`README.md` template:**
```markdown
# {title}

**Paper:** {link}  
**Authors:** {authors}  
**Year:** {year}  
**Status:** 🔄 In progress / ✅ Done  

---

## What this paper does

{2-3 sentences, specific, no buzzwords}

## My implementation

{fill after implementing}

## Results

| Metric | Paper | Mine | Gap |
|--------|-------|------|-----|
| {metric} | {paper value} | — | — |

*Fill after training.*

## Execution

{screenshots go here — agent adds them automatically after training runs}

## What I learned

{fill after implementing}

## Differences from the original

{fill after implementing}

---
**Author:** Abdelilah Belyagoubi  
**GitHub:** https://github.com/BELYAGOUBIABDELILAH/  
**LinkedIn:** https://www.linkedin.com/in/belyagoubi/  
**Email:** belyagoubiabdillah@gmail.com
```

---

## Phase 5 — Write `AGENTS.md`

This file stays at the root. Antigravity reads it every session.

Write this exact content:

```markdown
# AGENTS.md — ml-paper-lab

## What this repo is

A research portfolio. Each folder in replications/ is one academic ML paper.
The owner uploads a PDF. The agent generates analysis, plan, skeleton, and README.
The owner writes the actual implementation.

## Skills — load before every session

- gemini-api-dev
- caveman
- academic-humanizer  
- anti-ai-slop

## Strict rules

1. Never implement a paper for the owner. Generate skeleton with TODOs only.
2. Never invent results, metrics, or paper claims.
3. Every claim must be tagged VERIFIED, INFERRED, or UNCERTAIN.
4. Every generated file must have the author footer.
5. Use gemini-2.0-flash. No other model.
6. Keep paper_analyzer.py under 200 lines.
7. No new dependencies beyond requirements.txt.
8. Never modify existing replications/ folders unless explicitly asked.

## When the user says "analyze this paper"

Run: python tools/paper_analyzer.py papers/{filename}.pdf

## When the user says "add screenshot"

Take the execution output image and add it to the ## Execution section
of the matching replications/{slug}/README.md file.

## Folder naming

PDF filename → lowercase → spaces to underscores → remove special chars
Example: "Attention Is All You Need.pdf" → attention_is_all_you_need

## Owner contact

GitHub: https://github.com/BELYAGOUBIABDELILAH/
LinkedIn: https://www.linkedin.com/in/belyagoubi/
Email: belyagoubiabdillah@gmail.com
```

---

## Phase 6 — Write root `README.md`

```markdown
# ml-paper-lab

Implementations of academic ML papers. Each replication starts from reading
the paper, extracting the math, and writing PyTorch from scratch.

## Papers

| Paper | Year | Field | Status |
|-------|------|-------|--------|
| {auto-populated as papers are added} | | | |

## How it works

1. Drop a PDF in `papers/`
2. Run `python tools/paper_analyzer.py papers/{file}.pdf`
3. Implement the skeleton in `replications/{slug}/skeleton.py`

## Stack

- Python 3.10+
- PyTorch
- Gemini API (analysis only)

---
**Author:** Abdelilah Belyagoubi  
**GitHub:** https://github.com/BELYAGOUBIABDELILAH/  
**LinkedIn:** https://www.linkedin.com/in/belyagoubi/  
**Email:** belyagoubiabdillah@gmail.com
```

---

## Phase 7 — Initialize Git and push to GitHub

Run these commands in order. Do not skip any.

```bash
# 1. Initialize git
git init
git branch -M main

# 2. Stage everything
git add .

# 3. First commit
git commit -m "init: project structure, AGENTS.md, paper_analyzer.py, custom skills"

# 4. Create the repo on GitHub
# Tell the user: go to https://github.com/new
# Name: ml-paper-lab
# Description: Implementations of academic ML papers — PyTorch from scratch
# Visibility: Public
# Do NOT initialize with README (we already have one)
# Then click Create repository

# 5. Connect and push
git remote add origin https://github.com/BELYAGOUBIABDELILAH/ml-paper-lab.git
git push -u origin main
```

After push, tell the user: "Done. Repo is live at https://github.com/BELYAGOUBIABDELILAH/ml-paper-lab"

---

## Phase 8 — Test with one paper

Tell the user: "Drop a PDF in the papers/ folder and tell me the filename."

When they confirm:

```bash
python tools/paper_analyzer.py papers/{filename}.pdf
```

Verify the output:
- [ ] `replications/{slug}/analysis.md` exists
- [ ] `replications/{slug}/implementation_plan.md` exists
- [ ] `replications/{slug}/skeleton.py` exists
- [ ] `replications/{slug}/README.md` exists
- [ ] All files have the author footer
- [ ] All claims are tagged VERIFIED / INFERRED / UNCERTAIN
- [ ] No invented results

If all checks pass, commit:

```bash
git add replications/
git commit -m "add: {paper title} analysis and skeleton"
git push
```

---

## Adding a new paper later

This is the full workflow for every future paper. It is always the same:

```bash
cp new_paper.pdf papers/
python tools/paper_analyzer.py papers/new_paper.pdf
# review output
git add replications/
git commit -m "add: {paper name} analysis"
git push
```

Nothing else changes. No configuration. No new setup.

---

## What the agent must never do

- Add a framework (LangChain, LlamaIndex, CrewAI, AutoGen, etc.)
- Create more than one Python script in tools/
- Add Docker, CI/CD, or test infrastructure
- Implement the paper's model (skeleton + TODOs only)
- Invent numbers that are not in the paper
- Write generic introductions that could apply to any paper
- Remove the author footer from any file
- Use any Gemini model other than gemini-2.0-flash
- Create nested folders inside replications/{slug}/
- Modify this AGENTS.md without being explicitly asked

---

## If something is unclear

Stop. Ask the owner one specific question. Do not guess and proceed.

