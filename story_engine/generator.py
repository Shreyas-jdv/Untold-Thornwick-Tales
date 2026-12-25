"""Story beat generator for Untold Thornwick Tales.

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

from .catalog import resolve_genre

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
    'Castle Mystery': {
        "opening": "{hero} arrived at Thornwick Castle with a trunk, a wand that had chosen {hero} (not the other way round), and a brass key from home that fit no door anyone knew. On the third week, in {setting}, the staircase moved - deliberately - and pointed like a finger at a door that had not been there at breakfast. Behind it, a light was already on, and {hero}'s friend Mira whispered: 'That wing has been locked since before Professor Alden was a student.'",
        "continuations": ["The brass key turned. It had never fit a door at home because it was never a home key. Inside was a classroom with one desk, one blackboard, and chalk writing itself into a single sentence: THE CASTLE KEEPS WHAT ITS STUDENTS FORGET. Under it, a list of names was forming - and the last name was {hero}'s.", "Mira believed {hero} instantly, which was almost worse. She brought the castle timetable, three torches, and the one fact that mattered: 'That door appears when the castle wants something found. Last time, it took a whole term to give it back.' Together, they watched the door breathe - once - like something asleep deciding whether to wake.", "Three knocks were answered from inside - by {hero}'s own voice, cheerful and unhurried: 'You're late. We've already started without you.' Mira grabbed {hero}'s sleeve. The light under the door flickered once, like a blink. Whatever was in there knew {hero}'s voice, {hero}'s name, and exactly how long {hero} would stand in a corridor deciding."],
        "ending": 'By morning the staircase had swung back and the door was a wall again - but not before {hero} and Mira learned what the castle had been keeping: a room where forgotten lessons wait for a student stubborn enough to come back for them. Professor Alden said nothing at breakfast, except to slide the brass key back across the table with a single nod. Some lessons never appear on a timetable. Those are the ones Thornwick makes sure you remember.',
    },
    'Forbidden Forest': {
        "opening": "{hero}'s brass key had been cold all term - until the night it went warm in {hero}'s pocket at the edge of the Forbidden Forest. From {setting} came a sound that was not quite a cry: a low, patient note that made the trees lean in to listen. Bram the keeper, lantern in hand, found {hero} already listening. 'Heard it too, then,' he said. 'Means it trusts the sound of you. Mira's waiting by the gate - she heard it from the library.'",
        "continuations": ["The creature was larger than any description in the textbook and considerably more polite. It regarded {hero}'s lit wand, then deliberately looked away - the forest's way of saying a guest is welcome. One wing was folded wrong, and the brass key in {hero}'s pocket stayed warm, like a small, steady heartbeat pointing the way to help.", "Bram did not hurry, and neither did the forest. 'It calls once a generation,' he said, as Mira caught up, breathless, carrying the spare lantern. 'Last time, nobody answered in time.' The trail of light behind them glowed faintly blue - the forest approving of a rescue that had remembered to bring friends.", 'The answering note - hummed, off-key - worked. Something vast exhaled in relief, and a path opened where no path had been, lined with mushrooms glowing faintly blue. Mira arrived at a run, Bram at a stroll, both in time to see the forest itself make way for the student who had answered in its own language, however badly.'],
        "ending": "Dawn found {hero}, Mira and Bram back at the forest's edge - boots muddy, sleeves torn, and the brass key finally cool again, its work done. The creature's gift was a single feather that no textbook could identify, and Bram's verdict was the only one that mattered: 'Forest vouched for you. That doesn't happen twice.' Professor Alden asked no questions at breakfast. He simply set an extra place - for news he already seemed to know was coming.",
    },
    'Potions & Charms': {
        "opening": "The potion was supposed to turn copper coins gold for exactly one minute - a harmless classroom trick Professor Alden set every year in {setting}. {hero}'s cauldron, stirred by Mira's careful counting and one drop too much moonwater, had other ambitions. It turned the coins clear as glass - and through a clear coin, if you looked carefully, you could see next Tuesday. On next Tuesday's desk sat a note in {hero}'s own handwriting. Mira read it over {hero}'s shoulder and went very quiet.",
        "continuations": ["Through the glass coin, next Tuesday's desk was tidy, the homework done, and the note - folded under the inkwell, dated today - said only: ADD LESS MOONWATER. It was {hero}'s handwriting, Mira confirmed, down to the crossed t. The potion had not shown the future. It had sent a message back from it, and the sender was {hero}.", "The stopper held - barely - while the cauldron ticked like a cooling engine. Inside, something knocked, politely, from within the glass. Once. Twice. Then, considerate as a guest, it stopped. Mira, pale, said what they were both thinking: 'Potions don't knock, {hero}. Charms knock. Something in there is trying to be let out - or let in.'", "The notes were perfect until the last line, which {hero} did not remember writing and could not quite read, because the ink kept rearranging itself whenever the cauldron bubbled. Mira copied it three times, three ways, before it settled into words: A KEY THAT FITS NO DOOR STIRS BEST. In {hero}'s pocket, the brass key was, unmistakably, warm."],
        "ending": "The second brew - less moonwater, Mira counting, the brass key left deliberately on the desk where everyone could see it - worked exactly as the textbook promised: one golden minute, no Tuesdays visible, nothing knocking. Professor Alden kept the class back for one sentence only, written in the margin of {hero}'s notes: 'Promising. Terrifying, but promising. Bring the key to my office on Tuesday.' Next Tuesday, as it turned out, was right on time.",
    },
    'Tournament Trials': {
        "opening": "{hero} had not entered the Tournament. That was the first problem. The second was the enchanted slip of paper, warm from the selection flame, now resting in {hero}'s breakfast porridge in {setting}, bearing a name in undeniable, official handwriting: {hero}'s. Mira read it twice. Bram, delivering the morning post, read it once and said, 'Well. Flame's never been much for paperwork.' Professor Alden merely studied {hero} over his spectacles - and the brass key in {hero}'s pocket, for the first time all term, was warm with something like approval.",
        "continuations": ["The hall erupted - half outrage, half delight. Alden raised one hand and the noise folded away. 'The flame has never chosen paperwork,' he said. 'It chooses character.' Mira was already making a training timetable on the back of a napkin. Whatever had entered {hero}'s name, standing up had entered {hero} properly - and the Tournament, like the castle, respects a student who stays.", "Nobody confessed, but three people would not meet {hero}'s eyes, one portrait suddenly found the ceiling fascinating, and the slip itself, held to the light by Mira's steady hand, showed a second name underneath - scratched out, but not quite gone. Someone had been champion first. Someone had given the place up - or had it taken - and chosen {hero} instead.", "The flame took the slip, considered it, and returned it - now edged in gold, with the brass key answering warm against {hero}'s ribs. 'Some contracts are not with the school,' Alden said quietly, for {hero} alone. 'They are with the task itself. Yours, I think, has been waiting rather a long time.'"],
        "ending": "Whatever the tasks demanded - lake, maze, sky - they demanded it of the {hero} who had been chosen by accident and stayed by decision, with Mira's timetables, Bram's steady lantern, and a brass key that finally found its door in the champions' archive. The cup, in the end, mattered less than the moment the hall stopped whispering 'the accidental champion' and started, simply, chanting the name. Alden's toast said the rest: 'To the student the flame chose - and who, when it mattered, chose back.'",
    },
}


def _load_genre(genre):
    # Callers name a book (the web page, the API, the terminal);
    # the seed library is keyed by the internal tale name, and
    # the catalog resolves one to the other.
    genre = resolve_genre(genre)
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
