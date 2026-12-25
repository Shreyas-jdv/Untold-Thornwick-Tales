"""Canonical catalogue for Untold Thornwick Tales.

This module is the single source of truth for the values the
player chooses from, and it mirrors web/index.html exactly:
the seven books on the shelf, the three scenes each book
offers, the three characters, and the ten moods of telling.

The story engine underneath still keys its seed material by
the older tale names (Castle Mystery, Forbidden Forest and
so on). BOOK_TO_GENRE is the bridge: every user facing value
is a book, a scene, a character or a mood from this file,
and the tale key is only ever used inside the engine.
"""

BOOKS = [
    "Harry Potter and the Philosopher's Stone",
    'Harry Potter and the Chamber of Secrets',
    'Harry Potter and the Prisoner of Azkaban',
    'Harry Potter and the Goblet of Fire',
    'Harry Potter and the Order of the Phoenix',
    'Harry Potter and the Half-Blood Prince',
    'Harry Potter and the Deathly Hallows',
]

BOOK_TO_GENRE = {
    "Harry Potter and the Philosopher's Stone": 'Castle Mystery',
    'Harry Potter and the Chamber of Secrets': 'Forbidden Forest',
    'Harry Potter and the Prisoner of Azkaban': 'Mystery',
    'Harry Potter and the Goblet of Fire': 'Tournament Trials',
    'Harry Potter and the Order of the Phoenix': 'Fantasy',
    'Harry Potter and the Half-Blood Prince': 'Potions & Charms',
    'Harry Potter and the Deathly Hallows': 'Adventure',
}

GENRE_TO_BOOK = {genre: book for book, genre in BOOK_TO_GENRE.items()}

SCENES = {
    "Harry Potter and the Philosopher's Stone": [
        'A cupboard under the stairs in a perfectly ordinary house, where a letter addressed in emerald ink has just slid through the letterbox',
        'The third floor corridor that is strictly out of bounds, where a trapdoor under a three headed dog leads down into darkness and music',
        'A chamber far below the school, where a tall mirror shows not your face but the one thing you want most in all the world',
    ],
    'Harry Potter and the Chamber of Secrets': [
        'A bedroom with bars on the window in a quiet suburban street, where a house elf is begging you not to return to school this year',
        "A flooded girls' bathroom that nobody uses, where a diary that writes back lies open and a voice has begun to hiss inside the walls",
        'A vast chamber deep beneath the school, where stone serpents coil around the pillars and something ancient is waking in the dark',
    ],
    'Harry Potter and the Prisoner of Azkaban': [
        'A triple decker knight bus careering through the night, while an escaped prisoner from the wizard prison stares from every front page',
        'A shrieking shack beyond the village, reached by a tunnel under a violent tree, where the truth about an old betrayal is waiting',
        'The edge of a black lake beneath a sky full of dementors, where a hundred cloaked figures close in and only one happy memory can hold them back',
    ],
    'Harry Potter and the Goblet of Fire': [
        'A stadium of a hundred thousand witches and wizards on World Cup final night, with dark trouble brewing in the fields beyond the tents',
        "The champions' tent moments after the selection flame spoke your name, though you never entered",
        'A graveyard in a forgotten village, where a portkey has dropped its travellers among the tombstones and a high, cold voice is giving orders',
    ],
    'Harry Potter and the Order of the Phoenix': [
        'A sweltering suburban street at dusk, where two dementors have just drifted out of the alley shadows in a place they should never be',
        'A secret room that appears only for those who truly need it, where an underground defence class is practising far from watching eyes',
        'A hall of prophecy deep inside the Ministry, where rows of glass orbs glow in the dark and masked figures hunt for one particular sphere',
    ],
    'Harry Potter and the Half-Blood Prince': [
        "A dungeon potions classroom under a new master, where a battered second hand textbook is filled with someone else's brilliant notes",
        'A sea cave by a storm lashed coast, where a small boat waits to carry two travellers to an island of rock and a basin of potion',
        'The top of the tallest tower under a sky lit by a dark mark, where wands are raised and nothing will be the same again',
    ],
    'Harry Potter and the Deathly Hallows': [
        'A tent pitched in a silent forest far from any road, where three friends on the run guard a locket that whispers and will not open',
        'A vault deep beneath the wizarding bank, where everything you touch multiplies and burns, and a dragon is chained in the dark',
        'A school courtyard at dawn beneath a broken sky, on the morning of the final battle, where everyone you love is making a stand',
    ],
}

CHARACTERS = ['Harry', 'Hermione', 'Ron']

MOODS = [
    'Hopeful',
    'Mischievous',
    'Dark',
    'Spine-Chilling',
    'Funny',
    'Whimsical',
    'Mysterious',
    'Epic',
    'Grim',
    'Triumphant',
]


def resolve_genre(book_or_genre):
    """Return the internal tale key for a book title or a tale key.

    Accepts exactly the values the web page can send: a full
    book title, or (for older callers) an internal tale key.
    Anything else is rejected with the book list, so the error
    a player sees only ever names real books.
    """
    if book_or_genre in BOOK_TO_GENRE:
        return BOOK_TO_GENRE[book_or_genre]
    if book_or_genre in GENRE_TO_BOOK:
        return book_or_genre
    raise ValueError(
        f"Unknown book: {book_or_genre!r}. Choose one of: {', '.join(BOOKS)}"
    )


def resolve_book(book_or_genre):
    """Return the full book title for a book title or a tale key."""
    return GENRE_TO_BOOK[resolve_genre(book_or_genre)]


def scenes_for(book_or_genre):
    """Return the three scenes for a book, in shelf order."""
    return list(SCENES[resolve_book(book_or_genre)])

