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
| `docs/check_examples.py` | runs the examples of the pages |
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
- `python docs/check_examples.py` runs the examples of `README.md` and `docs/index.md`. Run it after a change to the pages, the code or the word lists.
