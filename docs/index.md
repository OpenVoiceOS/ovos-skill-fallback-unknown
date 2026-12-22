# How the skill picks an answer
<!-- agent-hint
covers: the matching rule, the dialog files, the languages and the limits
source: ovos_skill_fallback_unknown/__init__.py, ovos_skill_fallback_unknown/locale/
generated: no
verify: python docs/check_examples.py
see: ../README.md
-->

This page tells you which answer the skill gives and why. The `ovos-fallback-pipeline-plugin-low` stage of the pipeline calls the skill, and this stage is the last one in the default pipeline.

## The rule

The skill compares the sentence, in lower case, with the word lists of the language. The longest phrase that is in the sentence wins. The skill then speaks one random line from the dialog file with the same name.

| Dialog | Word list | en-US words |
| :--- | :--- | :--- |
| `question` | `question.voc`, and `question_start.voc` | what, when or where, then a verb such as "is" or "will" |
| `who_is` | `who_is.voc` | "who is", "who did", "who do", "who does", "who will" |
| `why_is` | `why_is.voc` | "why is", "why did", "why do", "why does", "why will" |
| `unknown` | none | used when no list matches |

A phrase can be anywhere in the sentence: "tell me what is new" gets the `question` answer. A phrase from `question_start.voc` counts only when it starts the sentence. Some languages have this file.

## Languages

The leader languages with files are pt-PT, pt-BR, es-CO, fr-FR, it-IT, de-DE, nl-NL, da-DK and kab.

hi-IN, bn-IN and mwr have no files.

This command prints all the languages:

```bash
ls ovos_skill_fallback_unknown/locale
```

## Limits

- The word lists hold a few question forms. "why are cats so lazy" and "what's a quasar" get the `unknown` answer.
- In de-DE, "warum ist der Himmel blau" gets the `unknown` answer. "wieso ist der Himmel blau" gets the `why_is` answer.
- In a language with no files, the skill says the word "unknown".
