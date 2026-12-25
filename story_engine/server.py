"""HTTP API + web front end for Untold Thornwick Tales (Flask).

Run:
    python -m story_engine.server

Then open http://127.0.0.1:5000/ in a browser - the project's own
web front end (web/index.html) is served there, so anyone who
clones the repo gets the game in their browser, not just a
terminal. The front end talks to the JSON API below; there is
one engine underneath all three front doors.

The API speaks the same language as the page, and the values
come from story_engine/catalog.py, the single source of truth:
seven books, three scenes per book, three characters (Harry,
Hermione, Ron) and ten moods. Older field names (genre, hero,
setting, tone) are still accepted and normalised to the same
values, but a value the page could never send is rejected.

Endpoints:
    GET  /            -> web/index.html (the browser game)
    GET  /api/health  -> {"status": "ok"}
    GET  /api/catalog -> {"books": [...], "scenes": {...},
                          "characters": [...], "moods": [...]}
    POST /api/beat    {"book": "Harry Potter and the Philosopher's Stone",
                       "character": "Harry",
                       "scene": "A cupboard under the stairs in a perfectly ordinary house, where a letter addressed in emerald ink has just slid through the letterbox",
                       "mood": "Hopeful"}
                      -> {"session_id": "...", "beat": "...",
                          "choices": [...], "book": "...",
                          "character": "...", "scene": "...",
                          "mood": "..."}
    POST /api/choose  {"session_id": "...", "choice_index": 0}
                      -> {"beat": "...", "choices": [...]} or,
                          on the last beat, {"beat": "...",
                          "choices": [], "ended": true}

Flask is the only third-party import, matching requirements.txt.
"""
import pathlib
import uuid

from flask import Flask, Response, jsonify, request

from .catalog import BOOKS, CHARACTERS, GENRE_TO_BOOK, MOODS, SCENES, resolve_genre
from .choices import get_choices
from .generator import generate_ending, generate_next_beat, generate_opening

app = Flask(__name__)
SESSIONS = {}
TOTAL_CHOICE_BEATS = 3
WEB_INDEX = pathlib.Path(__file__).resolve().parent.parent / "web" / "index.html"


@app.get("/")
def index():
    if WEB_INDEX.exists():
        return Response(WEB_INDEX.read_text(encoding="utf-8"), mimetype="text/html")
    return jsonify(error="web/index.html not found - keep the web/ folder next to main.py"), 404


@app.get("/api/health")
def health():
    return jsonify(status="ok")


@app.get("/api/catalog")
def catalog():
    return jsonify(books=BOOKS, scenes=SCENES, characters=CHARACTERS, moods=MOODS)


@app.post("/api/beat")
def beat():
    data = request.get_json(silent=True) or {}

    raw_book = data.get("book") or data.get("genre")
    if not raw_book:
        return jsonify(error="book is required - choose one of: " + ", ".join(BOOKS)), 400
    try:
        genre = resolve_genre(raw_book)
    except ValueError as exc:
        return jsonify(error=str(exc)), 400
    book = GENRE_TO_BOOK[genre]

    character = data.get("character") or data.get("hero") or "Harry"
    character = str(character).strip()
    if character not in CHARACTERS:
        return jsonify(error="character must be one of: " + ", ".join(CHARACTERS)), 400

    setting = data.get("scene") or data.get("setting")
    if not setting:
        return jsonify(error="scene is required - choose one of the three scenes for " + book), 400
    if setting not in SCENES[book]:
        return jsonify(error="scene must be one of the three scenes for " + book + ": " + " | ".join(SCENES[book])), 400

    tone = data.get("mood") or data.get("tone") or "Hopeful"
    if tone not in MOODS:
        return jsonify(error="mood must be one of: " + ", ".join(MOODS)), 400

    try:
        text = generate_opening(genre, character, setting, tone)
        choices = get_choices(genre, beat_index=0)
    except ValueError as exc:
        return jsonify(error=str(exc)), 400
    session_id = uuid.uuid4().hex
    SESSIONS[session_id] = {"genre": genre, "book": book, "hero": character, "setting": setting, "tone": tone, "beat_index": 0, "path": []}
    return jsonify(session_id=session_id, beat=text, choices=choices,
                   book=book, character=character, scene=setting, mood=tone,
                   genre=genre, hero=character, setting=setting, tone=tone)


@app.post("/api/choose")
def choose():
    data = request.get_json(silent=True) or {}
    session = SESSIONS.get(data.get("session_id", ""))
    if session is None:
        return jsonify(error="unknown session_id - start with POST /api/beat"), 404
    choices = get_choices(session["genre"], beat_index=session["beat_index"])
    choice_index = data.get("choice_index")
    if not isinstance(choice_index, int) or not 0 <= choice_index < len(choices):
        return jsonify(error=f"choice_index must be between 0 and {len(choices) - 1}"), 400
    session["path"].append(choice_index)
    session["beat_index"] += 1
    ended = session["beat_index"] >= TOTAL_CHOICE_BEATS
    text = generate_ending(session["genre"], session["hero"], session["setting"], session["tone"], choice_index, path=session["path"]) if ended else generate_next_beat(session["genre"], session["hero"], session["setting"], session["tone"], choice_index, beat_index=session["beat_index"], path=session["path"])
    next_choices = [] if ended else get_choices(session["genre"], beat_index=session["beat_index"])
    return jsonify(beat=text, choices=next_choices, ended=ended, path=session["path"])


if __name__ == "__main__":
    app.run(port=5000)
