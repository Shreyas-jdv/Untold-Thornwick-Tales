"""Choice sets and path tracking for Untold Thornwick Tales.

Choices live here, separate from text generation, exactly as the
README describes: generator.py builds the beats, choices.py
decides what the player can do next and remembers the path.

Data source, in order:
  1. data/stories.json, when that file is present.
  2. The built-in fallback below, mirroring the browser demo.
"""
import json
import pathlib

from .catalog import resolve_genre

DATA = pathlib.Path(__file__).resolve().parent.parent / "data" / "stories.json"

_FALLBACK_CHOICES = {
    "Sci-Fi": [
        ["Open the message alone", "Call the ship awake, whatever it costs", "Pretend you never saw it and check the air supply"],
        ["Follow the older voice's warning", "Confront the crew and demand the truth", "Trust the instruments and hold course"],
        ["Face the second sunrise head-on", "Send the warning back to your younger self", "Wake everyone and decide together"],
    ],
    "Fantasy": [
        ["Read the page as it writes", "Cut the chain and run with the book", "Ask the book a question out loud"],
        ["Pay the old debt, whatever it asks", "Hide the book where stories go to sleep", "Read the banned story to the crowd in the square"],
        ["Finish the final line yourself", "Give the book back to the library", "Let the crowd choose the ending"],
    ],
    "Mystery": [
        ["Sit down and wait for the second guest", "Search the room again, inch by inch", "Ask the staff who sets an extra place"],
        ["Use the key at midnight", "Confront the house with everything you know", "Leave, and burn the photograph on the way out"],
        ["Open the story the key unlocks", "Set a place for the guest yourself", "Walk out and never look back"],
    ],
    "Adventure": [
        ["Sail for the unmarked island at first light", "Find the map-seller and ask what else he knows", "Show the map to the harbour master"],
        ["Land, and go inland before dark", "Circle the island and map it yourself first", "Turn back and sell the story instead"],
        ["Follow the island's map from the inside", "Take one thing and leave one thing", "Sail home and draw the island back on the chart"],
    ],
    'Castle Mystery': [['Follow the staircase and try your brass key in the new door', 'Fetch Mira properly - torches, timetable, and a plan', 'Knock three times, the way the portraits seem to expect'], ['Step in with Mira and take the empty seats', 'Ask the voice what lesson this is, and who set it', 'Fetch Professor Alden, whatever the embarrassment'], ['Keep the brass key and return tomorrow, with Mira', 'Tell the room your name, and listen for an answer', 'Close the door gently and let the castle keep its secret one more night']],
    'Forbidden Forest': [['Go in with Bram, wand lit, and follow the note', 'Leave a trail of light for Mira, then answer the note together', 'Answer the note yourself - hum it back, off-key and honest'], ["Tend the creature's injured wing, slowly and aloud", 'Follow the blue path deeper, with Mira and Bram beside you', 'Ask, respectfully, what it was calling for'], ['Leave a gift of food at the forest edge in thanks', 'Ask Bram to teach you the forest signals', 'Promise the creature you will come when it calls again']],
    'Potions & Charms': [['Look through a clear coin at your own desk on Tuesday', 'Stopper the cauldron before whatever is inside knocks again', 'Write down everything, exactly, before the minute fades'], ['Remake it together, with less moonwater, exactly as the note says', 'Take the coins and the notes straight to Professor Alden', 'Keep one clear coin, tell only Mira, and watch Tuesday arrive'], ['Bring the brass key to Professor Alden on Tuesday, as asked', 'Practise the corrected brew until it is ordinary', 'Share the notes with Mira, word for word']],
    'Tournament Trials': [['Accept before the hall can argue - stand, and own it', 'Ask, loudly and fairly, who entered your name', 'Try to give the slip back to the flame'], ['Train in secret with Mira and Bram, and master the basics first', 'Study past tournaments with Mira for every trick they hide', 'Find the scratched-out name before the first task begins'], ['Visit the champions archive with the brass key', 'Thank Mira and Bram properly before the feast', 'Ask Alden what the flame really chooses for']],
}


def _load_choices(genre):
    genre = resolve_genre(genre)
    if DATA.exists():
        data = json.loads(DATA.read_text(encoding="utf-8"))
        if genre in data and data[genre].get("choices"):
            return data[genre]["choices"]
    if genre not in _FALLBACK_CHOICES:
        raise ValueError(f"Unknown genre: {genre!r}. Choose one of: {', '.join(sorted(_FALLBACK_CHOICES))}")
    return _FALLBACK_CHOICES[genre]


def get_choices(genre, beat_index=0):
    choices = _load_choices(genre)
    if not choices:
        return []
    return list(choices[beat_index % len(choices)])


class PathTracker:
    """Remembers the choices a player made, in order."""

    def __init__(self):
        self.path = []

    def record(self, choice_index):
        self.path.append(choice_index)
        return list(self.path)

    def describe(self):
        return " -> ".join(str(n + 1) for n in self.path)

    def reset(self):
        self.path = []
