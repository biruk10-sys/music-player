# Music Playlist Engine — Short Project Report

## 1. Overview and design

This project implements the same playlist operations with three node structures:
a singly linked list, a doubly linked list, and a circular singly linked list.
Each node stores a `Song` object and references to neighbouring nodes. The
playlist object maintains `head`, `tail`, `current`, and `size`.

`Song` is an immutable data class containing a unique ID, title, artist, album,
and positive duration in seconds. IDs must be integers or non-empty strings.
Titles may repeat. A duplicate ID is rejected within its playlist.

### Singly linked

```text
head                                      tail
  |                                         |
  v                                         v
[A | next] -> [B | next] -> [C | None]
                 ^
               current
```

Each node has one forward reference. The tail points to `None`. Navigation is
forward-only, and advancing at the tail leaves `current` unchanged.

### Doubly linked

```text
None <- [A] <=> [B] <=> [C] -> None
                  ^
                current
```

Each node has `next` and `previous`. The head's `previous` and tail's `next`
are always `None`. This supports constant-time movement to an adjacent song.

### Circular singly linked

```text
       +-------------------------------+
       |                               |
       v                               |
head -> [A] -> [B] -> [C] --------------+
                  ^
                current
```

The tail points to the head. Advancing from the tail wraps to the head.
Circular traversals stop when the traversal pointer returns to the head, so
each node is visited exactly once.

## 2. Main implementation decisions

- The linked nodes are the playlist storage; no Python list, dictionary, set,
  deque, or external linked-list package is used to implement the structure.
- `display_playlist()` and `search_song()` return Python lists because the
  specification explicitly permits collections for returned results.
- Duplicate-ID validation traverses the playlist. This keeps the implementation
  simple and avoids a dictionary-based ID index.
- `current` is a node reference, not an integer position. Insertions and
  reversals therefore do not invalidate the selected song.
- When the current linear-list node is removed, its successor is selected if
  present; otherwise its predecessor is selected. In the circular list, the
  circular successor is selected.
- Reversal changes node references in place. Song records are not swapped and
  no auxiliary array is created.
- Each playlist stores a `last_message` string to explain boundary and missing
  item cases. Methods also return useful values such as the selected song or
  `False` for an unsuccessful removal.

## 3. Complexity analysis

Let `n` be the number of songs and `k` the number of matches returned by a
search. Complexities below are worst-case. Auxiliary space excludes the
existing nodes and includes returned output storage where relevant.

| Operation | Singly | Doubly | Circular singly |
|---|---:|---:|---:|
| `add_song` | O(n) / O(1) | O(n) / O(1) | O(n) / O(1) |
| `insert_song` | O(n) / O(1) | O(n) / O(1) | O(n) / O(1) |
| `remove_song` | O(n) / O(1) | O(n) / O(1) | O(n) / O(1) |
| `search_song` | O(n) / O(k) | O(n) / O(k) | O(n) / O(k) |
| `current_song` | O(1) / O(1) | O(1) / O(1) | O(1) / O(1) |
| `next_song` | O(1) / O(1) | O(1) / O(1) | O(1) / O(1) |
| `previous_song` | Not required | O(1) / O(1) | Not required |
| `display_playlist` | O(n) / O(n) | O(n) / O(n) | O(n) / O(n) |
| `total_duration` | O(n) / O(1) | O(n) / O(1) | O(n) / O(1) |
| `reverse_playlist` | O(n) / O(1) | O(n) / O(1) | O(n) / O(1) |

Space column is auxiliary space. `display_playlist` uses O(n) because it
constructs the returned song collection; search uses O(k) for matches.
Other operations use O(1) auxiliary space.

**Important assumption:** `add_song` and `insert_song` first scan for a
duplicate ID, so even appending at the tail is O(n), despite the maintained
tail reference. If a hash-based ID index were permitted, duplicate checking
could be expected O(1), but dictionaries are excluded by this assignment.
Insertion by position is O(n) because the target node must be located.
Doubly linked lists can start from the closer end, but their worst case remains
O(n). The table reports the implementation's worst-case bounds.

## 4. Memory comparison and choice

A singly linked node stores one link (`next`). A circular singly linked node
also stores one link, but the final link points to the head instead of `None`.
A doubly linked node stores two links (`next` and `previous`), so it has one
additional reference per song and therefore higher per-node memory overhead.
All playlist variants additionally store their head, tail, current, and size
references.

For a playlist that must support backward navigation, I would choose the
**doubly linked list**. `previous_song()` is O(1), and each node already knows
its predecessor. A singly linked list would need a traversal from the head to
move backwards, while a circular singly linked list still has no direct
backward link.

## 5. Test outcomes and execution

The assertion-based tests cover:
- empty playlists and empty operations;
- adding songs, case-insensitive title search, and total duration;
- duplicate IDs and invalid durations;
- insertion at head, middle, and tail, plus invalid positions;
- removing head, middle, tail, and missing IDs;
- deleting the current song and preserving selection during reversal;
- forward/backward navigation boundaries;
- circular wraparound and finite traversal;
- doubly linked pointer consistency and circular tail-to-head integrity.

Run the project from this directory:

```bash
python demo.py
python -m unittest -v test_playlist.py
```

The demonstration uses songs A, B, and C with durations 180, 240, and 200
seconds. The initial duration is 620 seconds. After deleting B it is 380
seconds; reversing the remaining playlist changes its order from A, C to C, A
while keeping C selected.
