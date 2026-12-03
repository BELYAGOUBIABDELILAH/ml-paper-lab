---
name: caveman
description: Keeps all code and architecture simple and minimal
---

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
