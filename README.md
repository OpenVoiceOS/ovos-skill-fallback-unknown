# Unknown Handler
<!-- agent-hint
covers: what the skill does, install, example sentences and the priority override
source: ovos_skill_fallback_unknown/__init__.py, ovos_skill_fallback_unknown/locale/en-US/
generated: no
verify: python3 -c 'import re,pathlib as P; d=P.Path("ovos_skill_fallback_unknown/locale/en-US"); v={n:(d/(n+".voc")).read_text().split("\n") for n in ("question","who_is","why_is")}; t=P.Path("README.md").read_text(); r=re.findall(r"^\| \"(.+)\" \| `(\w+)` \| (.+) \|$",t,re.M); assert r and all(max([(len(x),n) for n in v for x in v[n] if x and x in s] or [(0,"unknown")])[1]==g and a in (d/(g+".dialog")).read_text().split("\n") for s,g,a in r); c=re.search(r"priority=(\d+)",P.Path("ovos_skill_fallback_unknown/__init__.py").read_text())[1]; assert "priority "+c+"." in t'
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill answers when no other part of the assistant handles a sentence. It says that it does not understand. For a question, it picks an answer that fits the kind of question.

## Install

```bash
uv pip install --prerelease=allow ovos-skill-fallback-unknown
```

Restart OpenVoiceOS after the install. The skill needs no network and no API key.

## What to say

The skill has no command. It gets the sentences that nothing else handles, for example:

| You say | Dialog | One of its lines |
| :--- | :--- | :--- |
| "what is the meaning of life" | `question` | I'm not sure how to answer that. |
| "who is the king of the moon" | `who_is` | I don't know who that is. |
| "why is the sky blue" | `why_is` | I'm not sure. |
| "purple monkey dishwasher" | `unknown` | Sorry, I didn't catch that. |

The skill also knows question words in other languages: "porque é que o céu é azul" (pt-PT), "qui est le président de la République" (fr-FR), "waarom is de lucht blauw" (nl-NL).

## Settings

The skill has no settings. It registers as a fallback with priority 100. OpenVoiceOS asks the fallback skills with a lower number first. To change the number, set it in `mycroft.conf`:

```json
{
  "skills": {
    "fallbacks": {
      "fallback_priorities": {
        "ovos-skill-fallback-unknown.openvoiceos": 101
      }
    }
  }
}
```

A number of 90 or less moves the skill to an earlier fallback stage. Then it takes sentences before the later stages of the pipeline see them.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [How the skill picks an answer](docs/index.md) | the matching rule, the languages and the limits |

The [OpenVoiceOS technical manual](https://openvoiceos.github.io/ovos-technical-manual/) describes the fallback pipeline.

## Credits

Original skill by Mycroft AI.

## License

[Apache-2.0](LICENSE).
