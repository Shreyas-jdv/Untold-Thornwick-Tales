"""HTTP API + web front end for Untold Thornwick Tales (Flask).

Run:
    python -m story_engine.server

Then open http://127.0.0.1:5000/ in a browser - the project's own
web front end (web/index.html) is served there, so anyone who
clones the repo gets the game in their browser, not just a
terminal. The front end talks to the JSON API below; there is
one engine underneath all three front doors.

Endpoints:
    GET  /            -> web/index.html (the browser game)
    GET  /api/health  -> {"status": "ok"}
    POST /api/beat    {"genre": "Sci-Fi", "hero": "Dev",
                       "setting": "A drifting space station",
                       "tone": "Hopeful"}
                      -> {"session_id": "...", "beat": "...",
                          "choices": [...]}
    POST /api/choose  {"session_id": "...", "choice_index": 0}
                      -> {"beat": "...", "choices": [...]} or,
                          on the last beat, {"beat": "...",
                          "choices": [], "ended": true}

Flask is the only third-party import, matching requirements.txt.
"""
import pathlib
import uuid

from flask import Flask, Response, jsonify, request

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


@app.post("/api/beat")
def beat():
    data = request.get_json(silent=True) or {}
    genre = data.get("genre")
    hero = (data.get("hero") or "Dev").strip() or "Dev"
    setting = data.get("setting")
    tone = data.get("tone", "Hopeful")
    if not genre or not setting:
        return jsonify(error="genre and setting are required"), 400
    try:
        text = generate_opening(genre, hero, setting, tone)
        choices = get_choices(genre, beat_index=0)
    except ValueError as exc:
        return jsonify(error=str(exc)), 400
    session_id = uuid.uuid4().hex
    SESSIONS[session_id] = {"genre": genre, "hero": hero, "setting": setting, "tone": tone, "beat_index": 0, "path": []}
    return jsonify(session_id=session_id, beat=text, choices=choices)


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
