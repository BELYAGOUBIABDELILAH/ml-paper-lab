import json
import re
import sys
from pathlib import Path
from google import genai

client = genai.Client(http_options={"timeout": 45000, "retry_options": {"attempts": 1}})
MODELS = ("gemini-4-hydrogen", "gemini-3.5-flash-lite")

FOOTER = """---
**Author:** Abdelilah Belyagoubi  
**GitHub:** https://github.com/BELYAGOUBIABDELILAH/  
**LinkedIn:** https://www.linkedin.com/in/belyagoubi/  
**Email:** belyagoubiabdillah@gmail.com"""

PASS1_PROMPT = """You are analyzing an academic ML paper. Extract:
1. Paper title and authors
2. The problem this paper solves (1-3 sentences, specific)
3. The main contribution (what they actually built or proved)
4. All key equations with variable definitions
5. Architecture or algorithm details
6. Dataset used
7. Metrics reported with exact numbers
8. Hyperparameters explicitly stated in the paper
9. Hyperparameters NOT stated but required for implementation

Return JSON only. No markdown. No explanation outside the JSON."""

PASS2_PROMPT = """You previously extracted information from this paper.
Here is what you extracted: {json_from_pass1}

For each field, verify it against the actual paper text.
Tag each claim as:
- VERIFIED: explicitly stated in the paper
- INFERRED: logically deduced but not written
- UNCERTAIN: ambiguous or not clearly stated

Return the same JSON structure with tags added. No markdown."""

PASS3_PROMPT = """Using this verified paper JSON:
__VERIFIED_JSON__

Existing replications in repository:
__EXISTING_REPS__

Generate 4 files as a JSON object with keys: "analysis.md", "implementation_plan.md", "skeleton.py", "README.md".
Rules:
- Never invent metrics, results, or claims. Tag every claim [VERIFIED], [INFERRED], or [UNCERTAIN].
- Write short, concrete sentences. No buzzwords (groundbreaking, revolutionary, state-of-the-art, powerful, robust, leveraging, seamlessly).
- Do not start sections with "In this paper, the authors...".
- Return valid JSON only. No markdown fences outside the JSON string values.

Use these exact templates:

1) "analysis.md":
# {title}
**Authors:** {authors}
**Year:** {year}
**Paper:** {link if found, else "— add manually"}
---
## Problem
{2-4 specific sentences}
## Contribution
{what they built, not what they claim}
## Key Equations
{for each equation: ### name, ```latex block```, **Variables:** - var: def [TAG]}
## Architecture / Algorithm
{description with [VERIFIED/INFERRED/UNCERTAIN] on every claim}
## Dataset
{dataset name, size, source} [{TAG}]
## Metrics to Reproduce
| Metric | Value | Tag |
|--------|-------|-----|
## Hyperparameters
| Parameter | Value | Tag |
|-----------|-------|-----|
## ⚠️ Implementation Pitfalls
{things not clearly explained, based on UNCERTAIN tags}
__FOOTER__

2) "implementation_plan.md":
# Implementation Plan — {title}
## Implementation order
{ordered list, simplest first: N. component — why — estimated ~N lines}
## What will likely break
{specific pitfalls from UNCERTAIN tags}
## Reuse from existing replications
{"Reuse from <folder>/<file>" if reusable from existing replications list above, else "Nothing reusable yet"}
## Minimum to get a working result
{smallest implementation that produces valid output}
__FOOTER__

3) "skeleton.py":
Docstring with title, authors, year, Paper link, Author: Abdelilah Belyagoubi, GitHub: https://github.com/BELYAGOUBIABDELILAH/, LinkedIn: https://www.linkedin.com/in/belyagoubi/, Email: belyagoubiabdillah@gmail.com.
Then `import torch` and `import torch.nn as nn`.
For each component: `# ─── Component ───`, `# Equation: ...`, `# Section N of the paper`, `class Component(nn.Module):` with `__init__` and `forward` containing ONLY `# TODO` and `pass`. No implementation.

4) "README.md":
# {title}
**Paper:** {link or "— add manually"}  
**Authors:** {authors}  
**Year:** {year}  
**Status:** 🔄 In progress  
---
## What this paper does
{2-3 specific sentences, no buzzwords}
## My implementation
{fill after implementing}
## Results
| Metric | Paper | Mine | Gap |
|--------|-------|------|-----|
{rows with — for Mine and Gap}
*Fill after training.*
## Execution
{screenshots go here — agent adds them automatically after training runs}
## What I learned
{fill after implementing}
## Differences from the original
{fill after implementing}
__FOOTER__"""


def call_gemini(prompt, pdf_file=None):
    contents = (
        [{"type": "document", "uri": pdf_file.uri, "mime_type": pdf_file.mime_type}, {"type": "text", "text": prompt}]
        if pdf_file else prompt
    )
    last_err = None
    for model in MODELS:
        try:
            interaction = client.interactions.create(
                model=model,
                input=contents,
                generation_config={"thinking_level": "medium"},
            )
            return interaction.output_text
        except Exception as exc:
            last_err = exc
            print(f"{model} failed ({exc}); falling back...", flush=True)
    raise last_err


def parse_json(text):
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip())
    return json.loads(cleaned)


def slugify(filename):
    stem = Path(filename).stem.lower().replace(" ", "_")
    return re.sub(r"[^a-z0-9_]", "", stem)


def main():
    if len(sys.argv) not in (2, 3):
        print("Usage: python tools/paper_analyzer.py papers/<file>.pdf [number]")
        sys.exit(1)

    pdf_path = Path(sys.argv[1])
    if not pdf_path.exists():
        print(f"File not found: {pdf_path}")
        sys.exit(1)

    slug = slugify(pdf_path.name)
    if len(sys.argv) == 3:
        slug = f"{sys.argv[2].zfill(2)}_{slug}"
    out_dir = Path("replications") / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    existing = [f"{p.parent.name}/{p.name}" for p in Path("replications").glob("*/*.py") if p.parent.name != slug]
    existing_reps = "\n".join(existing) if existing else "None"

    print("Uploading PDF...", flush=True)
    pdf_file = client.files.upload(file=str(pdf_path))
    print("Pass 1: Extracting...", flush=True)
    pass1 = parse_json(call_gemini(PASS1_PROMPT, pdf_file))
    print("Pass 2: Verifying...", flush=True)
    pass2 = parse_json(call_gemini(PASS2_PROMPT.replace("{json_from_pass1}", json.dumps(pass1, indent=2)), pdf_file))
    print("Pass 3: Generating files...", flush=True)
    prompt3 = (
        PASS3_PROMPT.replace("__VERIFIED_JSON__", json.dumps(pass2, indent=2))
        .replace("__EXISTING_REPS__", existing_reps)
        .replace("__FOOTER__", FOOTER)
    )
    files = parse_json(call_gemini(prompt3))

    for name in ("analysis.md", "implementation_plan.md", "skeleton.py", "README.md"):
        (out_dir / name).write_text(files[name].rstrip() + "\n", encoding="utf-8")
    print(f"Done: {out_dir}")


if __name__ == "__main__":
    main()
