"""Untold Thornwick Tales - terminal entry point.

Run:
    python main.py

Plays the same engine as the browser demo and the HTTP API:
pick a genre, name your hero, choose a setting and tone, then
play through five beats - an opening, three choice-driven
beats, and an ending shaped by your choices - picking a
number at each choice point. Uses only the standard library
plus story_engine - no extra install needed for this entry
point (Flask is only for story_engine/server.py).
"""
from story_engine.generator import generate_ending, generate_next_beat, generate_opening
from story_engine.choices import get_choices

GENRES = ["Sci-Fi", "Fantasy", "Mystery", "Adventure", "Castle Mystery", "Forbidden Forest", "Potions & Charms", "Tournament Trials"]
TONES = ["Hopeful", "Mischievous", "Cosy", "Dark", "Spine-Chilling", "Funny", "Whimsical", "Mysterious", "Epic", "Grim", "Heartbreaking", "Triumphant"]
DEFAULT_SETTINGS = {
    "Sci-Fi": "A drifting space station",
    "Fantasy": "A drowned royal library",
    "Mystery": "A locked lighthouse in a storm",
    "Adventure": "A map with one island too many",
    "Castle Mystery": "Thornwick Castle, by the moving staircase",
    "Forbidden Forest": "The edge of the Forbidden Forest",
    "Potions & Charms": "The dungeon potions classroom, after hours",
    "Tournament Trials": "The great hall at breakfast",
}
TOTAL_BEATS = 5


def _ask(label, default=""):
    value = input(label).strip()
    return value or default


def _ask_from_list(label, options, default):
    print(f"{label} ({' / '.join(options)})")
    value = _ask("> ", default)
    for opt in options:
        if value.lower() == opt.lower():
            return opt
    print(f"Using default: {default}")
    return default


def _ask_choice(choices):
    for i, text in enumerate(choices, start=1):
        print(f"  {i}. {text}")
    while True:
        raw = input("Your choice: ").strip()
        try:
            pick = int(raw) - 1
        except ValueError:
            print("Please enter a number.")
            continue
        if 0 <= pick < len(choices):
            return pick
        print(f"Please enter a number between 1 and {len(choices)}.")


def main():
    print("Untold Thornwick Tales")
    print("One engine, three front doors - this is the terminal door.\n")

    genre = _ask_from_list("Genre", GENRES, "Sci-Fi")
    hero = _ask("Hero name [Dev]: ", "Dev")
    setting = _ask("Setting (leave blank for the genre default): ", "")
    if not setting:
        setting = DEFAULT_SETTINGS[genre]
    tone = _ask_from_list("Tone", TONES, "Hopeful")

    # Beat 1 of 5 - the opening.
    print("\n--- Beat 1 of 5: The Opening ---\n")
    opening = generate_opening(genre=genre, hero=hero, setting=setting, tone=tone)
    print(opening + "\n")

    # Beats 2, 3 and 4 of 5 - choice-driven continuations.
    path = []
    for beat_index in range(TOTAL_BEATS - 2):
        beat_number = beat_index + 2
        print(f"--- Beat {beat_number} of 5 ---\n")
        choices = get_choices(genre, beat_index=beat_index)
        pick = _ask_choice(choices)
        path.append(pick)
        print("")
        print(generate_next_beat(genre, hero, setting, tone, pick, beat_index=beat_index) + "\n")

    # Beat 5 of 5 - the ending, shaped by every earlier choice.
    print(f"--- Beat {TOTAL_BEATS} of 5: The Ending ---\n")
    final_pick = path[-1] if path else 0
    print(generate_ending(genre, hero, setting, tone, final_pick, path=path) + "\n")
    print("The End.")
    if path:
        print(f"(Your path: {' -> '.join(str(n + 1) for n in path)})")
    print(f"\nThanks for playing, {hero}.")


if __name__ == "__main__":
    main()
