"""Worked example: play a full story using the engine as a library.

Run it from the project root:

    python examples/play_demo.py

Unlike main.py, nothing here waits for typing - the book,
character, scene, mood and the three choices are fixed at the
top of the file, so the script runs start to finish and prints
a complete five-beat story. Change BOOK, HERO, SETTING, TONE
or PICKS and run it again to get a different story. That is
the whole point of the example: story_engine is a library
first - main.py (typing) and server.py (HTTP) are only two
of the ways to drive it. The book, scene, character and mood
below are the same values the web page offers, taken from
story_engine/catalog.py.

Uses only the standard library plus story_engine, and reads the
same data/stories.json (or the built-in fallback) as everything
else - no server, no install.
"""
import sys
from pathlib import Path

# Make `python examples/play_demo.py` work from any folder:
# put the project root (this file's parent's parent) on the path
# so `import story_engine` finds the package next to main.py.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from story_engine.catalog import BOOK_TO_GENRE, SCENES
from story_engine.choices import PathTracker, get_choices
from story_engine.generator import generate_ending, generate_next_beat, generate_opening

BOOK = "Harry Potter and the Order of the Phoenix"
GENRE = BOOK_TO_GENRE[BOOK]  # the engine's internal tale key for the book
HERO = "Harry"
SETTING = SCENES[BOOK][0]  # the book's first scene, exactly as the page lists it
TONE = "Hopeful"
PICKS = [0, 1, 2]  # one choice index per choice beat (Beats 2, 3 and 4)


def main():
    tracker = PathTracker()

    print(f"{BOOK} - {HERO} - {TONE}")
    print(f"Scene: {SETTING}\n")

    # Beat 1 of 5 - the opening, exactly as main.py gets it.
    print("--- Beat 1 of 5: The Opening ---\n")
    print(generate_opening(GENRE, HERO, SETTING, TONE) + "\n")

    # Beats 2, 3 and 4 of 5 - at each beat, show the choices the
    # engine offers, take the scripted pick, record it on the
    # path, and print the beat that follows from it.
    for beat_index, pick in enumerate(PICKS):
        choices = get_choices(GENRE, beat_index=beat_index)
        tracker.record(pick)
        print(f"--- Beat {beat_index + 2} of 5 ---")
        for i, text in enumerate(choices, start=1):
            marker = ">" if i - 1 == pick else " "
            print(f" {marker} {i}. {text}")
        print("")
        print(generate_next_beat(GENRE, HERO, SETTING, TONE, pick, beat_index=beat_index) + "\n")

    # Beat 5 of 5 - the ending, shaped by the recorded path.
    print("--- Beat 5 of 5: The Ending ---\n")
    print(generate_ending(GENRE, HERO, SETTING, TONE, PICKS[-1], path=tracker.path) + "\n")
    print("The End.")
    print(f"(Path taken: {tracker.describe()})")


if __name__ == "__main__":
    main()
