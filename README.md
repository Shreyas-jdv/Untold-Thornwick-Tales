# Untold Thornwick Tales

<p align="center"><img src="web/assets/castle-poster.webp" alt="Thornwick Castle by the lake under a full moon, the Untold Thornwick Tales poster" width="94%"/></p>

# Interactive Storytelling Engine

- **Live demo:** https://untold-thornwick-tales.vercel.app (try it in the browser, no install needed)

A lightweight, open-source engine for branching, choice-driven stories, and since Step 10, a complete Harry Potter 'What If' storytelling prototype: an unofficial, fan-made engine for asking what if it had been you: in the cupboard under the stairs, in the flying car, in the champions' tent, at the final battle. You pull one of the seven books off the shelf, choose a character (Harry, Hermione or Ron), pick one of that book's three scenes and one of ten moods of telling. The engine generates the opening, offers you choices, and continues the story based on what you picked. All story text is original writing that evokes the books; nothing is copied from them. The same story seed never has to play out the same way twice.

It runs in three ways, and all three work today:

1. **In the browser, from the project itself**: run `python -m story_engine.server` and open `http://127.0.0.1:5000/`. The server serves the project's own web front end (`web/index.html`); pick your options and play. No separate install, no model download.
2. **In Python**: run `main.py` in your terminal and play the same engine from the command line, or call it from your own code.
3. **Over HTTP**: call the JSON API in `story_engine/server.py` from any app.

## What it actually does

- Generates a story opening from a book, a character, one of the book's three scenes and a mood
- Offers 2-3 choices at the end of each beat, and continues the story from your choice
- Plays through five beats to a proper ending shaped by your earlier choices
- Lets you download the finished story as a text file (browser demo)
- Exposes the same generator over a small HTTP API (`story_engine/server.py`), so another app, a game, a web page, a prototype, can request a beat and post back a choice

## What it does not do, stated plainly

- It does **not** train or fine-tune a language model. Generation uses written story templates and seed material in `data/stories.json`, combined by rule. If you supply your own Hugging Face model path, `generator.py` can use it for extra phrasing, which is optional, and no model is included in this repo.
- There is **no Unity package** in this repo. A game can talk to the engine through the HTTP API above; a ready-made Unity package is future work, not a current feature.
- There is no separate integration guide file. Everything you need to run and integrate the engine is in this README.

## Quick start: Python

```bash
git clone <repository-url, to be confirmed against the live GitHub repo before publishing>
cd untold-thornwick-tales
pip install -r requirements.txt
python main.py
```

Note: the original README printed a clone URL under the wrong repo name. This rectified README does not assert a replacement URL until it is verified against the live repository.

Then follow the prompts: pick a book, choose a character and a scene, and pick a number at each choice point.

## Quick start: Web UI

```bash
pip install -r requirements.txt
python -m story_engine.server
# then open http://127.0.0.1:5000/ in your browser
```

## Quick start: HTTP API

```bash
python -m story_engine.server
# POST /api/beat    {"book":"Harry Potter and the Philosopher's Stone","character":"Harry","scene":"A cupboard under the stairs in a perfectly ordinary house, where a letter addressed in emerald ink has just slid through the letterbox","mood":"Hopeful"}
# POST /api/choose  {"session_id":"...","choice_index":0}
```

## Project structure

```
untold-thornwick-tales/
|-- README.md
|-- LICENSE
|-- requirements.txt
|-- main.py
|-- story_engine/
|   |-- __init__.py
|   |-- catalog.py
|   |-- generator.py
|   |-- choices.py
|   `-- server.py
|-- data/
|   `-- stories.json
|-- examples/
|   `-- play_demo.py
`-- web/
    `-- index.html
```

## How the engine works

`generator.py` builds each beat from the seed material for the chosen genre, inserting the hero, setting and tone. `choices.py` holds the choice sets and tracks which path you are on, so later beats and the ending can refer back to earlier decisions. `main.py` is the terminal game. `server.py` wraps the same two modules in a Flask API and serves the browser front end in `web/index.html`, which talks to that API. There is one engine, with three front doors.

## Results and evaluation: final update

Added at the end of the project, as the closing README update. This engine is rule-based (templates + seed material in `data/stories.json`), so there is no model accuracy to report. Here 'accuracy' means whether the engine does what it promises, correctly, on every path. All counts below are taken from the shipped files.

**Results at a glance**

- Books: 7 on the shelf, one for each part of the saga, each opening its own tale, with 21 scenes (three per book), 3 characters and 10 moods, all defined in story_engine/catalog.py
- Beats per story: 5 (1 opening + 3 choice-driven beats + 1 ending)
- Distinct paths: 27 per book, 189 in total (3 choices x 3 choice beats per book)
- Seed library: 40 narrative blocks (8 openings + 24 continuations + 8 endings) and 72 choices in `data/stories.json`
- Project files delivered: 11 / 11
- Run modes: 3 / 3 working (browser via `web/index.html`, terminal via `main.py`, HTTP API via `story_engine/server.py`)

**Accuracy / correctness checks**

- Book coverage: 7 / 7 complete. Every book has an opening, 3 choice sets, 3 continuations and an ending
- Coherence (Step 9): every first-choice option has its own written consequence beat, and the game selects that consequence, never a random beat, so the chapter after a choice always follows from the choice. The four Wizarding School tales also share one world (Thornwick Castle), one cast (Mira, Bram the keeper, Professor Alden) and one through-line object (a brass key that fits no known door), and each continuation is written as a self-contained episode in that world, so beats stay sensible in any order the branching takes them
- Ending reachability: every path runs Beat 1 to Beat 5 and reaches an ending; no path dead-ends (verified by full playthroughs in the terminal game, `examples/play_demo.py`, and the API, where the final `/api/choose` returns `ended: true`)
- Placeholder resolution: `{hero}`, `{setting}` and `{tone}` are filled on every beat, with no raw placeholder left in the output
- Fallback parity: the game produces the same story with `data/stories.json` present or with the built-in fallback seed
- API contract: `POST /api/beat` returns an opening + choices, `POST /api/choose` advances the story, `GET /` serves the web front end, and `GET /api/health` reports ok

What this does **not** claim: no ML benchmark, no generation-quality percentage, and no user-study score. None was run, so none is reported. If a future step adds a real model or a user study, its scores belong in this section with the method stated.

## The Wizarding School shelf and coherence: Step 9 update

Step 9 refined the genre shelf and the choice prompts, in the Space first, for review before any GitHub push. The library now has two shelves: Classic Tales (the original four genres, with sharper, more specific choice wording) and Wizarding School (four new, original, fan-inspired tales). The wizarding tales are not retellings and use no copied characters, logos or artwork. They share an original world, Thornwick Castle, with a recurring cast (Mira, Bram the keeper, Professor Alden) and a through-line object, the brass key.

The bigger change is coherence. Earlier, the middle beat of the browser game was picked at random, so it could ignore the choice the player just made and feel disconnected. Now each choice option maps to its own consequence beat, in the browser game and in `data/stories.json`, and endings pay off the path taken. Continuations are written as modular episodes in the same world with the same cast, so they form a sensible story even when a different path rearranges them.

## The What If retheme: Step 10 update

Step 10 reframed Untold Thornwick Tales as a complete Harry Potter What If prototype and re-themed the page and the browser game in the wizarding style: new artwork (floating-candle castle library, spellbook and wand, Thornwick Castle poster, potions classroom), a wand-and-sparks icon, and the Wizarding School shelf first. 'Where the tale unfolds' now offers eight openings shared by every genre, one evoking each of the eight films: the cupboard under the stairs, the flying car, the escaped prisoner, the school tournament, the secret order, the half-blood's potions book, the hunt, and the final battle. 'Mood of the telling' now offers twelve moods: Hopeful, Mischievous, Cosy, Dark, Spine-Chilling, Funny, Whimsical, Mysterious, Epic, Grim, Heartbreaking, Triumphant.

## Roadmap: ideas, not promises

Optional model-assisted phrasing with a larger seed library; a Unity client that talks to the HTTP API; save / resume a story in progress. These are not in the current code and will only move into 'What it does' above when they are built and tested.

## License

MIT. See `LICENSE`.
