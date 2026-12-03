# AGENTS.md — ml-paper-lab

## What this repo is

A research portfolio. Each folder in replications/ is one academic ML paper.
The agent analyzes the PDF, generates the full project structure, writes
working implementation code, runs experiments, and commits results.
The owner reviews and extends the work.

## Skills — load before every session

- gemini-api-dev
- caveman
- academic-humanizer
- anti-ai-slop

## Two-phase workflow

### Phase A — Analysis (paper_analyzer.py)
Run this first for every new paper:
python tools/paper_analyzer.py papers/{filename}.pdf

This generates inside replications/{slug}/:
- analysis.md        (VERIFIED / INFERRED / UNCERTAIN tags)
- implementation_plan.md
- skeleton.py        (TODOs only, no implementation)
- README.md          (template, fill results after training)

### Phase B — Full implementation
After Phase A, build the complete project structure:
replications/{slug}/
├── README.md
├── paper.md
├── reproduction_report.md
├── configs/
│   └── baseline.yaml
├── notebooks/
│   ├── 01-exploration.ipynb
│   ├── 02-implementation-walkthrough.ipynb
│   └── 03-results-analysis.ipynb
├── src/
│   ├── __init__.py
│   ├── model.py         ← working implementation, not skeleton
│   ├── train.py
│   ├── evaluate.py
│   └── visualize.py
├── tests/
│   ├── test_model.py
│   └── test_metrics.py
├── results/
│   ├── figures/
│   └── metrics.json
└── data/
    └── README.md

## Strict rules

1. Every claim in analysis.md must be tagged VERIFIED, INFERRED, or UNCERTAIN.
2. Every generated file must have the author footer.
3. Use gemini-2.0-flash. No other model.
4. Never invent results, metrics, or paper claims.
5. Never modify existing replications/ folders unless explicitly asked.
6. Seed = 42 everywhere — Python, NumPy, PyTorch.
7. All figures saved as PNG in results/figures/ and embedded in README.md.
8. metrics.json must exist and be populated after training runs.

## Dependencies allowed

Per project requirements.txt (inside each replications/{slug}/):
- numpy
- matplotlib
- scikit-learn
- torch (when needed)
- pyyaml
- pytest
- jupyter

Root requirements.txt stays minimal: google-genai>=3.5.0 only.

## Folder naming

PDF filename → lowercase → spaces to underscores → remove special chars
Prefix with two-digit number matching roadmap order.
Example: perceptron.pdf → 01_perceptron

## Owner contact

GitHub: https://github.com/BELYAGOUBIABDELILAH/
LinkedIn: https://www.linkedin.com/in/belyagoubi/
Email: belyagoubiabdillah@gmail.com
