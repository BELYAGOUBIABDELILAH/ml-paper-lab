import base64
import json
import re
import sys
from pathlib import Path
from google import genai

client = genai.Client()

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


def read_pdf_as_base64(pdf_path):
    with open(pdf_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def call_gemini(prompt, pdf_b64=None):
    if pdf_b64:
        contents = [
            {"type": "document", "data": pdf_b64, "mime_type": "application/pdf"},
            {"type": "text", "text": prompt},
        ]
    else:
        contents = prompt
    interaction = client.interactions.create(
        model="gemini-4-hydrogen",
        input=contents,
    )
    return interaction.output_text


def parse_json(text):
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip())
    return json.loads(cleaned)


def slugify(filename):
    stem = Path(filename).stem.lower().replace(" ", "_")
    return re.sub(r"[^a-z0-9_]", "", stem)


def main():
    if len(sys.argv) != 2:
        print("Usage: python tools/paper_analyzer.py papers/<file>.pdf")
        sys.exit(1)

    pdf_path = Path(sys.argv[1])
    if not pdf_path.exists():
        print(f"File not found: {pdf_path}")
        sys.exit(1)

    slug = slugify(pdf_path.name)
    out_dir = Path("replications") / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    existing = [f"{p.parent.name}/{p.name}" for p in Path("replications").glob("*/*.py") if p.parent.name != slug]
    existing_reps = "\n".join(existing) if existing else "None"

    pdf_b64 = read_pdf_as_base64(pdf_path)
    print("Pass 1: Extracting...")
    pass1 = parse_json(call_gemini(PASS1_PROMPT, pdf_b64))
    print("Pass 2: Verifying...")
    pass2 = parse_json(call_gemini(PASS2_PROMPT.replace("{json_from_pass1}", json.dumps(pass1, indent=2)), pdf_b64))
    print("Pass 3: Generating files...")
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
