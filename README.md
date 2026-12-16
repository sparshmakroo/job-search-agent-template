# job-search-agent-template

A privacy-first template for running an honest, organised job search with an AI assistant (Claude or similar).
It holds **no personal data**. You keep your own details in files that Git ignores.

## What is in here
- `docs/scoring.md`: a 100-point fit score and apply / ask / skip thresholds.
- `docs/cv-accuracy-rules.md`: rules that stop an assistant from inventing claims on your CV.
- `docs/application-rules.md`: safety rules for forms, portals and messages.
- `docs/assistant-instructions.md`: a ready prompt to paste into your assistant.
- `templates/profile.example.md`: the facts file you copy and fill in (kept private).
- `templates/application_tracker.csv`: tracker header.
- `tools/build_cv.py`: builds a one-page DOCX and PDF CV from your private `profile.json`.
- `data/`: your private working files (ignored by Git).

## Quick start
1. `cp templates/profile.example.md data/profile.md` and fill it in. Only put facts you can prove.
2. `cp tools/profile.example.json data/profile.json` and fill it in.
3. `pip install -r requirements.txt` then `python tools/build_cv.py data/profile.json "Role Name"`.
4. Give `docs/assistant-instructions.md` to your assistant, and point it at `data/`.

Everything under `data/` is in `.gitignore`. Before pushing, run `python tools/check_privacy.py`.

## Licence
MIT. Use it freely. No warranty.
