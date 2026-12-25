"""Untold Thornwick Tales - terminal entry point.

Run:
    python main.py

Plays the same engine as the browser demo and the HTTP API:
pull a book off the shelf, choose a character, pick one of
that book's three scenes and a mood of the telling, then play
through five beats - an opening, three choice-driven beats,
and an ending shaped by your choices - picking a number at
each choice point. The books, scenes, characters and moods
are exactly the ones the web page offers; they live in
story_engine/catalog.py, the single source of truth. Uses
only the standard library plus story_engine - no extra
install needed for this entry point (Flask is only for
story_engine/server.py).
"""
from story_engine.catalog import BOOKS, BOOK_TO_GENRE, CHARACTERS, MOODS, SCENES
from story_engine.generator import generate_ending, generate_next_beat, generate_opening
from story_engine.choices import get_choices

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


def _ask_numbered(label, options):
    print(label)
    for i, text in enumerate(options, start=1):
        print(f"  {i}. {text}")
    while True:
        raw = input("Your pick: ").strip()
        try:
            pick = int(raw) - 1
        except ValueError:
            print("Please enter a number.")
            continue
        if 0 <= pick < len(options):
            return options[pick]
        print(f"Please enter a number between 1 and {len(options)}.")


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

    book = _ask_numbered("Pull one off the shelf - pick a book:", BOOKS)
    genre = BOOK_TO_GENRE[book]
    hero = _ask_from_list("Choose a character", CHARACTERS, "Harry")
    setting = _ask_numbered("Where the tale unfolds - pick a scene:", SCENES[book])
    tone = _ask_from_list("The mood of the telling", MOODS, "Hopeful")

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
