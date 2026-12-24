"""Story beat generator for PlotQuest.

Templates + seed material, combined by rule. No model is bundled.

Data source, in order:
  1. data/stories.json, when that file is present (the full seed
     library, built as the next step of this project).
  2. The compact built-in fallback below, which mirrors the
     browser demo, so main.py already runs end to end.

If model_path is supplied, transformers may be used for extra
phrasing. That path is optional and off by default - see the
README section 'What it does not do'.
"""
import json
import pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data" / "stories.json"

_FALLBACK = {
    "Sci-Fi": {
        "opening": "{hero} woke three weeks before everyone else. The colony systems had chosen {setting} as the place no one was meant to see alone - and on the main screen, a message was waiting that was not in any log: WE KEPT YOUR SEAT WARM.",
        "continuations": [
            "The message was a recording - of {hero}, older, tired, and very clear: do not trust the second sunrise. Outside, the light was already changing.",
            "The crew woke angry, then quiet. Someone had wiped the navigation core in the night, and the only backup was locked behind a voice print - {hero}'s voice print, recorded before launch.",
            "The air was fine. Too fine. Every filter read perfect, which on a ship this old meant the sensors were lying, and lying together.",
        ],
        "ending": "At the second sunrise, {hero} was ready - because of every choice that came before. The ship did not find the world it was promised. It found the world it had earned, and {hero} stepped out first, into light that finally told the truth.",
    },
    "Fantasy": {
        "opening": "{hero} found the door on the last night of the library's life. Every book in {setting} was being carried out and burned by order of the new king - except the one chained to the floor, open, blank, and writing itself.",
        "continuations": [
            "The page answered before it was asked: a name - {hero}'s name - in a hand that had not existed for three hundred years, and under it, a debt coming due.",
            "The book weighed nothing in the street and a fortune in the dark. Every shadow between the fires leaned toward it, patient as creditors.",
            "It spoke the way rain speaks on a roof: everywhere at once. It said the kingdom had not banned stories. It had banned one story - this one.",
        ],
        "ending": "By dawn the square was full and no one was holding a torch. {hero} closed the book on the final line - the one that had waited three hundred years for a reader brave enough - and the kingdom remembered itself, out loud, all at once.",
    },
    "Mystery": {
        "opening": "{hero} arrived at {setting} with one suitcase, one question, and a photograph of a person everyone insisted had never existed. By midnight, the photograph was missing from a locked room - and breakfast was set for two.",
        "continuations": [
            "The second guest never sat down. But the tea went cold in two cups, and in the steam above one of them, just for a second, a face {hero} knew from the photograph.",
            "Behind the panel: a second room, identical, dustless, lived in. Someone had been living the same night, one wall away, for a very long time.",
            "The staff answered together, too together: 'We set for whoever the house expects.' Then the oldest of them slipped {hero} a key with no number, only a date - tomorrow's.",
        ],
        "ending": "The key did not open a door. It opened the story. {hero} finally understood who the second guest had always been, why the house kept a place set, and why the photograph had to disappear - and walked out into the morning carrying the one copy of the truth that mattered.",
    },
    "Adventure": {
        "opening": "{hero} bought the map for almost nothing, which should have been the warning. Spread across the table in {setting}, it showed every coast, every reef, every danger - and one island that no chart, no sailor and no satellite had ever seen.",
        "continuations": [
            "Halfway out, the compass gave up and pointed at the island like a dog pointing at game. The sea went flat. The island was closer than the map allowed, and it was watching the weather change its mind.",
            "The map-seller was gone, but he had left his shop unlocked, his tea warm, and a second map on the counter - of the same island, drawn from the inside.",
            "The harbour master went pale, then careful. 'We take it off the charts every generation,' she said. 'It keeps coming back. So do the people who go looking.'",
        ],
        "ending": "Whatever the island was keeping, it was no longer keeping it alone. {hero} came home with wet boots, an empty map that now showed one island fewer, and a story no tavern would ever fully believe - which, as every adventurer knows, is how you can tell it is true.",
    },
}


def _load_genre(genre):
    if DATA.exists():
        data = json.loads(DATA.read_text(encoding="utf-8"))
        if genre in data:
            return data[genre]
    if genre not in _FALLBACK:
        raise ValueError(f"Unknown genre: {genre!r}. Choose one of: {', '.join(sorted(_FALLBACK))}")
    return _FALLBACK[genre]


def _fill(text, hero, setting, tone):
    setting_sentence = (setting[:1].lower() + setting[1:]) if setting else setting
    return (text.replace("{hero}", hero)
                .replace("{setting}", setting_sentence)
                .replace("{tone}", tone))


def _maybe_model_phrasing(text, model_path):
    # Optional path only. No model is bundled and the default
    # install does not include transformers or torch - see
    # requirements.txt. Without a model_path this is a no-op.
    if not model_path:
        return text
    try:
        import transformers  # noqa: F401
    except ImportError as exc:
        raise RuntimeError("model_path was supplied, but transformers is not installed. Uncomment the optional lines in requirements.txt first.") from exc
    # A real deployment would run the supplied model here to
    # rephrase `text`. The engine never downloads a model itself.
    return text


def generate_opening(genre, hero, setting, tone="Hopeful", model_path=None):
    seeds = _load_genre(genre)
    return _maybe_model_phrasing(_fill(seeds["opening"], hero, setting, tone), model_path)


def generate_next_beat(genre, hero, setting, tone="Hopeful", choice_index=0, beat_index=0, path=None, model_path=None):
    seeds = _load_genre(genre)
    continuations = seeds.get("continuations", [])
    # The final beat main.py asks for uses the ending when the
    # caller has already walked the choice beats; continuations
    # are indexed by the choice that led here.
    if beat_index >= len(continuations) and seeds.get("ending"):
        text = seeds["ending"]
    elif continuations:
        idx = choice_index % len(continuations) if beat_index == 0 else (beat_index + choice_index) % len(continuations)
        text = continuations[idx]
    else:
        text = seeds.get("ending", seeds["opening"])
    return _maybe_model_phrasing(_fill(text, hero, setting, tone), model_path)


def generate_ending(genre, hero, setting, tone="Hopeful", choice_index=0, path=None, model_path=None):
    seeds = _load_genre(genre)
    text = seeds.get("ending", seeds["opening"])
    return _maybe_model_phrasing(_fill(text, hero, setting, tone), model_path)
