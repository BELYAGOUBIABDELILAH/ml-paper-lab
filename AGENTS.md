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
5. Use gemini-4-hydrogen. No other model.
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
