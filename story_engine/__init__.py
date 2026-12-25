"""Untold Thornwick Tales package.

One engine, three front doors: main.py (the terminal game),
story_engine/server.py (the HTTP API) and web/index.html (the
browser front end the server serves) all run on this package.
"""
from .catalog import BOOKS, CHARACTERS, MOODS, SCENES
from .generator import generate_ending, generate_next_beat, generate_opening
from .choices import get_choices

__all__ = ["generate_opening", "generate_next_beat", "generate_ending", "get_choices", "BOOKS", "SCENES", "CHARACTERS", "MOODS"]
__version__ = "1.0.0"
