# Music Playlist Engine

A music playlist engine built in Python for a Data Structures and Algorithms mini-project. It stores songs in three kinds of linked lists written from scratch (no built-in lists, dictionaries or `deque` are used to hold the playlist):

- **Singly linked list** (`SinglyPlaylist`)
- **Doubly linked list** (`DoublyPlaylist`)
- **Circular singly linked list** (`CircularSinglyPlaylist`)

The program only simulates a playlist by moving a "current song" pointer. It does not play audio or have a user interface.

## Files

| File | Purpose |
|---|---|
| `playlist_engine.py` | `Song` class, the node classes and the three playlist classes |
| `demo.py` | Runs the example from the assignment (songs A, B, C) on all three playlists |
| `test_playlist.py` | Automated tests written with `unittest` |

## How to run

Requires Python 3 only (no external libraries). Put the three files in the same folder, then:

```
python demo.py
python -m unittest -v test_playlist.py
```

`python -m unittest -v` also works and shows each test name.

## Song data

Each `Song` has an ID (integer or string), a title, an artist, an album and a duration in seconds.

```python
Song(1, "Hello", "Adele", "25", 295)
```

The `Song` constructor raises a `ValueError` if the ID, title, artist or album is empty, or if the duration is not a positive integer. Duplicate titles are allowed. Duplicate IDs in the same playlist are rejected.

## Operations

All three playlists have the same methods (except `previous_song`, which only the doubly linked playlist has).

| Method | What it does |
|---|---|
| `add_song(song)` | Adds a song at the end |
| `insert_song(position, song)` | Inserts at a zero-based position from 0 up to the current size |
| `remove_song(song_id)` | Removes the song with that ID. Returns `True` or `False` |
| `search_song(title)` | Returns a list of all songs with that title, ignoring letter case |
| `current_song()` | Returns the selected song, or `None` if the playlist is empty |
| `next_song()` | Moves to the next song and returns it |
| `previous_song()` | Moves back one song (doubly linked only) |
| `display_playlist()` | Returns the songs in order as a list |
| `total_duration()` | Returns the total length in seconds |
| `reverse_playlist()` | Reverses the list by changing node references |

### Errors and messages

- A duplicate ID raises `ValueError`.
- An invalid insert position raises `IndexError`.
- In both cases the playlist is not changed.
- `remove_song` on a missing ID or an empty playlist returns `False` instead of crashing.
- Every playlist has a `last_message` attribute that describes what the last operation did, for example `"End of playlist..."` when you try to go past the last song.

## Design summary

Every playlist keeps four things: `head`, `tail`, `current` and `size`. When the playlist is empty, `head`, `tail` and `current` are all `None`.

**Singly linked.** Each node has `next`. The tail's `next` is `None`, so `next_song()` stops at the end, leaves the current song unchanged and sets `last_message`.

**Doubly linked.** Each node has `next` and `previous`. The head's `previous` and the tail's `next` are `None`. Both `next_song()` and `previous_song()` stop at the ends. Reversing swaps `next` and `previous` in every node and then swaps `head` and `tail`.

**Circular singly linked.** Each node has `next`, and the tail's `next` always points back to the head. Calling `next_song()` on the last song moves to the first one. Because there is no `None` at the end, loops stop when they get back to the head, so each node is visited exactly once.

### Rules that all three follow

- The first song added becomes the current song.
- Adding more songs or reversing the list does not change the current song.
- If the current song is deleted, the current song becomes its successor. If there is no successor, it becomes the predecessor. In the circular list the successor wraps around to the head. Deleting the only song sets `current` to `None`.
- Reversing is done by rearranging the `next` (and `previous`) references. Song records are never swapped and no extra list is used.

## Expected demo output

With A = 180s, B = 240s and C = 200s added in that order:

- The total duration is 620 seconds.
- Singly: advancing at C reports the end and C stays selected.
- Doubly: B, then C, then back to B.
- Circular: advancing from C selects A.
- With B selected, deleting B gives A, C with C selected and a total of 380 seconds. Reversing gives C, A with C still selected.

## Tests

`test_playlist.py` has 27 tests, and all of them pass. They cover:

- empty and single-song playlists
- inserting and removing at the head, middle and tail
- duplicate IDs, invalid durations and out-of-range positions
- case-insensitive search and the total duration
- deleting the current song and keeping the selection after a reverse
- singly: stopping at the end of the playlist
- doubly: moving backwards and forwards, boundary messages, and that `next` and `previous` links stay consistent after inserts, removals and a reverse
- circular: wrapping around, traversal that finishes, and that the tail always points to the head

## Complexity

Assuming `head`, `tail`, `current` and `size` are kept up to date, and the duplicate-ID check walks the whole list:

| Operation | Time | Extra space |
|---|---|---|
| `add_song` | O(n) | O(1) |
| `insert_song` | O(n) | O(1) |
| `remove_song` | O(n) | O(1) |
| `search_song` | O(n) | O(k) for k matches |
| `current_song`, `next_song` | O(1) | O(1) |
| `previous_song` (doubly only) | O(1) | O(1) |
| `display_playlist` | O(n) | O(n) for the returned list |
| `total_duration`, `reverse_playlist` | O(n) | O(1) |

Each singly or circular node stores one reference (`next`) and each doubly node stores two (`next` and `previous`). For a playlist that needs backward navigation, the doubly linked list is the best choice because `previous_song()` takes O(1) time, while a singly linked list would need to walk from the head to find the previous node.
