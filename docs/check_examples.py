"""Run the examples of the README and the docs. Exit 1 when one differs.

Run it with the Python of an environment that has the skill installed.
"""
import os
import re
import sys
import tempfile
import threading
from pathlib import Path

HOME = tempfile.mkdtemp()
for key in ("XDG_CONFIG_HOME", "XDG_DATA_HOME", "XDG_CACHE_HOME", "XDG_STATE_HOME"):
    os.environ[key] = HOME

from ovos_bus_client.message import Message
from ovos_bus_client.session import Session
from ovos_utils.fakebus import FakeBus
from ovos_utils.log import LOG
from ovos_skill_fallback_unknown import UnknownSkill

ROOT = Path(__file__).resolve().parent.parent
README = (ROOT / "README.md").read_text(encoding="utf-8")
INDEX = (ROOT / "docs" / "index.md").read_text(encoding="utf-8")
LOCALE = ROOT / "ovos_skill_fallback_unknown" / "locale"
SKILL_ID = "ovos-skill-fallback-unknown.openvoiceos"

# page, language, sentence on the page, dialog that answers it
SENTENCES = [
    (README, "pt-PT", "porque é que o céu é azul", "why_is"),
    (README, "fr-FR", "qui est le président de la République", "who_is"),
    (README, "nl-NL", "waarom is de lucht blauw", "why_is"),
    (INDEX, "en-US", "tell me what is new", "question"),
    (INDEX, "en-US", "why are cats so lazy", "unknown"),
    (INDEX, "en-US", "what's a quasar", "unknown"),
    (INDEX, "de-DE", "warum ist der Himmel blau", "unknown"),
    (INDEX, "de-DE", "wieso ist der Himmel blau", "why_is"),
]

LOG.set_level("CRITICAL")
bus = FakeBus()
spoken, done = [], threading.Event()
bus.on("speak", spoken.append)
bus.on(f"ovos.skills.fallback.{SKILL_ID}.response", lambda message: done.set())
skill = UnknownSkill(bus=bus, skill_id=SKILL_ID)


def ask(sentence, lang):
    spoken.clear()
    done.clear()
    bus.emit(Message(f"ovos.skills.fallback.{SKILL_ID}.request",
                     {"utterance": sentence, "lang": lang, "skill_id": SKILL_ID},
                     {"session": Session("docs", lang=lang).serialize()}))
    if not done.wait(120) or not spoken:
        sys.exit(f"no answer: {sentence}")
    return spoken[0].data.get("meta", {}).get("dialog"), spoken[0].data["utterance"]


failed = []
rows = re.findall(r'^\| "(.+)" \| `(\w+)` \| (.+) \|$', README, re.M)
for sentence, dialog, line in rows:
    got = ask(sentence, "en-US")[0]
    lines = (LOCALE / "en-US" / f"{dialog}.dialog").read_text(encoding="utf-8").splitlines()
    if got != dialog or line not in lines:
        failed.append(f"{sentence!r}: the page says {dialog} / {line!r}, the run gives {got}")
for page, lang, sentence, dialog in SENTENCES:
    got = ask(sentence, lang)[0]
    if sentence not in page or got != dialog:
        failed.append(f"{lang} {sentence!r}: expected {dialog} on the page, the run gives {got}")
if ask("why is the sky blue", "hi-IN")[1] != "unknown" or 'the word "unknown"' not in INDEX:
    failed.append("a language with no files does not say the word 'unknown'")
if f"priority {skill.priority}." not in README:
    failed.append(f"README does not give priority {skill.priority}")

print(f"{len(rows) + len(SENTENCES) + 2} checks, {len(failed)} failed")
print("Not run: the install command, the mycroft.conf block, the intent pipeline, audio")
for failure in failed:
    print(failure)
sys.exit(1 if failed or not rows else 0)
