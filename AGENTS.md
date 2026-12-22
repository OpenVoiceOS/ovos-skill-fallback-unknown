# ovos-skill-fallback-unknown

The fallback skill that answers when nothing else handles a sentence.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_skill_fallback_unknown/__init__.py` | `UnknownSkill`: one fallback handler at priority 100 |
| `ovos_skill_fallback_unknown/locale/<lang>/` | word lists (`.voc`) and answers (`.dialog`) |
| `test/unittests/`, `test/test_locale_templates.py` | unit tests |
| `test/end2end/` | golden and negative utterances, run with ovoscope |
| `docs/index.md` | matching rule, languages, limits |
| `setup.py`, `requirements.txt` | packaging and the `opm.skill` entry point |

## Setup and tests

```bash
uv venv -p 3.11
uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/python -m pytest test/unittests test/test_locale_templates.py
.venv/bin/python -m pytest test/end2end
```

## Rules

- Open pull requests against `dev`, with conventional commit titles.
- The release workflow writes `ovos_skill_fallback_unknown/version.py`. Do not edit it.
- Each agent hint in `README.md` and `docs/index.md` holds a `verify` command that compares the page with the code and the word lists. Run it after a change to either.
