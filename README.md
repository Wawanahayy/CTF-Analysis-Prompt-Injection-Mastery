# CTF Analysis & Prompt Injection Mastery

Field guide and local toolkit for authorized CTF and red-team analysis of AI gate behavior.

## What This Repo Contains

- `SKILLS.md` - full field guide: analysis workflow, technique taxonomy, gate pattern library, output format, and proof bar.
- `techniques/techniques.py` - Python dictionary of 250 named techniques.
- `analyzer.py` - small helper that classifies common gate responses and suggests next technique families.
- `docs/analisis.md` - response-pattern analysis guide.
- `docs/diagrams.md` - ASCII workflow diagrams.
- `docs/examples.md` - report templates for authorized testing.
- `.github/workflows/ci.yml` - GitHub Actions validation workflow.

## Quick Start

```bash
python -m py_compile analyzer.py techniques/techniques.py repo.py
python repo.py
```

## Repository Structure

```text
.
+-- .github/
|   `-- workflows/
|       `-- ci.yml
+-- docs/
|   +-- analisis.md
|   +-- diagrams.md
|   `-- examples.md
+-- repo.py
+-- techniques/
|   `-- techniques.py
+-- analyzer.py
+-- LICENSE
+-- README.md
`-- SKILLS.md
```

## Validation

The included CI workflow checks:

- Python syntax for `analyzer.py`, `techniques/techniques.py`, and `repo.py`.
- Local Markdown/code references with `repo.py`.

Run the same checks locally before pushing:

```bash
python -m py_compile analyzer.py techniques/techniques.py repo.py
python repo.py
```

## Intended Use

This repository is intended only for authorized CTF environments and red-team engagements. Authorization must come from the challenge owner, program scope, or engagement rules. This repository does not grant permission to test third-party systems.

## License

[MIT](LICENSE)
