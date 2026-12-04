class Song:
    def __init__(self, song_id, title, artist, album, duration):
        if isinstance(song_id, bool) or not isinstance(song_id, (int, str)):
            raise ValueError("Song ID must be an integer or a string.")
        if isinstance(song_id, str) and not song_id.strip():
            raise ValueError("Song ID cannot be empty.")
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Title must be a non-empty string.")
        if not isinstance(artist, str) or not artist.strip():
            raise ValueError("Artist must be a non-empty string.")
        if not isinstance(album, str) or not album.strip():
            raise ValueError("Album must be a non-empty string.")
        if isinstance(duration, bool) or not isinstance(duration, int) or duration <= 0:
            raise ValueError("Duration must be a positive integer.")

        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration

class SinglyNode:
    def __init__(self, song: Song):
        self.song = song
        self.next = None

class DoublyNode:
    def __init__(self, song: Song):
        self.song = song
        self.next = None
        self.previous = None

class CircularNode:
    def __init__(self, song: Song):
        self.song = song
        self.next = None

class SinglyPlaylist:

    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0
        self.last_message = ""

    def _id_exists(self, song_id):
        node = self.head
        while node is not None:
            if node.song.song_id == song_id:
                return True
            node = node.next
        return False

    def _validate_new_song(self, song):
        if not isinstance(song, Song):
            raise TypeError("song must be a Song object.")
        if self._id_exists(song.song_id):
            raise ValueError(f"Duplicate song id: {song.song_id}")

    def add_song(self, song):
        self._validate_new_song(song)
        new_node = SinglyNode(song)
        if self.head is None:
            self.head = self.tail = self.current = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
        self.last_message = "Song added"

    def insert_song(self, position, song):
        if not isinstance(position, int) or isinstance(position, bool) or not 0 <= position <= self.size:
            raise IndexError("Insertion position must be between 0 and the playlist size")
        self._validate_new_song(song)
        new_node = SinglyNode(song)

        if position == 0:
            new_node.next = self.head
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
                self.current = new_node
        elif position == self.size:
            self.tail.next = new_node
            self.tail = new_node
        else:
            previous = self.head
            for _ in range(position - 1):
                previous = previous.next
            new_node.next = previous.next
            previous.next = new_node

        self.size += 1
        self.last_message = "Song inserted"

    def remove_song(self, song_id):
        previous = None
        node = self.head
        while node is not None and node.song.song_id != song_id:
            previous = node
            node = node.next

        if node is None:
            self.last_message = f"Song id {song_id} was not found"
            return False

        successor = node.next
        predecessor = previous
        if previous is None:
            self.head = node.next
        else:
            previous.next = node.next

        if node is self.tail:
            self.tail = previous

        if node is self.current:
            self.current = successor if successor is not None else predecessor

        self.size -= 1
        if self.size == 0:
            self.head = self.tail = self.current = None

        node.next = None
        self.last_message = "Song removed"
        return True

    def search_song(self, title):
        matches = []
        node = self.head
        while node is not None:
            if node.song.title.casefold() == title.casefold():
                matches.append(node.song)
            node = node.next
        return matches

    def current_song(self):
        return None if self.current is None else self.current.song

    def next_song(self):
        if self.current is None:
            self.last_message = "Playlist is empty."
            return None
        if self.current.next is None:
            self.last_message = "End of playlist current song was not changed"
            return self.current.song
        self.current = self.current.next
        self.last_message = "Moved to next song."
        return self.current.song

    def display_playlist(self):
        songs = []
        node = self.head
        while node is not None:
            songs.append(node.song)
            node = node.next
        return songs

    def total_duration(self):
        total = 0
        node = self.head
        while node is not None:
            total += node.song.duration
            node = node.next
        return total

    def reverse_playlist(self):
        if self.size < 2:
            self.last_message = "Playlist reversed ."
            return
        old_head = self.head
        previous = None
        node = self.head
        while node is not None:
            following = node.next
            node.next = previous
            previous = node
            node = following
        self.head = previous
        self.tail = old_head
        self.last_message = "Playlist reversed"


class DoublyPlaylist:

    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0
        self.last_message = ""

    def _id_exists(self, song_id):
        node = self.head
        while node is not None:
            if node.song.song_id == song_id:
                return True
            node = node.next
        return False

    def _validate_new_song(self, song):
        if not isinstance(song, Song):
            raise TypeError("song must be a Song object.")
        if self._id_exists(song.song_id):
            raise ValueError(f"Duplicate song id: {song.song_id}")

    def add_song(self, song):
        self._validate_new_song(song)
        new_node = DoublyNode(song)
        if self.head is None:
            self.head = self.tail = self.current = new_node
        else:
            new_node.previous = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
        self.last_message = "Song added."

    def insert_song(self, position, song):
        if not isinstance(position, int) or isinstance(position, bool) or not 0 <= position <= self.size:
            raise IndexError("Insertion position must be between 0 and the playlist size")
        self._validate_new_song(song)
        new_node = DoublyNode(song)

        if position == 0:
            new_node.next = self.head
            if self.head is None:
                self.tail = new_node
                self.current = new_node
            else:
                self.head.previous = new_node
            self.head = new_node
        elif position == self.size:
            new_node.previous = self.tail
            self.tail.next = new_node
            self.tail = new_node
        else:
            target = self.head
            for _ in range(position):
                target = target.next
            before = target.previous
            new_node.previous = before
            new_node.next = target
            before.next = new_node
            target.previous = new_node

        self.size += 1
        self.last_message = "Song inserted."

    def remove_song(self, song_id):
        node = self.head
        while node is not None and node.song.song_id != song_id:
            node = node.next
        if node is None:
            self.last_message = f"Song id {song_id} was not found."
            return False

        successor = node.next
        predecessor = node.previous
        if predecessor is None:
            self.head = successor
        else:
            predecessor.next = successor
        if successor is None:
            self.tail = predecessor
        else:
            successor.previous = predecessor

        if node is self.current:
            self.current = successor if successor is not None else predecessor

        self.size -= 1
        if self.size == 0:
            self.head = self.tail = self.current = None

        node.next = node.previous = None
        self.last_message = "Song removed."
        return True

    def search_song(self, title):
        matches = []
        node = self.head
        while node is not None:
            if node.song.title.casefold() == title.casefold():
                matches.append(node.song)
            node = node.next
        return matches

    def current_song(self):
        return None if self.current is None else self.current.song

    def next_song(self):
        if self.current is None:
            self.last_message = "Playlist is empty."
            return None
        if self.current.next is None:
            self.last_message = "End of playlist; current song was not changed."
            return self.current.song
        self.current = self.current.next
        self.last_message = "Moved to next song."
        return self.current.song

    def previous_song(self):
        if self.current is None:
            self.last_message = "Playlist is empty"
            return None
        if self.current.previous is None:
            self.last_message = "Start of playlist current song was not changed."
            return self.current.song
        self.current = self.current.previous
        self.last_message = "Moved to previous song"
        return self.current.song

    def display_playlist(self):
        songs = []
        node = self.head
        while node is not None:
            songs.append(node.song)
            node = node.next
        return songs

    def total_duration(self):
        total = 0
        node = self.head
        while node is not None:
            total += node.song.duration
            node = node.next
        return total

    def reverse_playlist(self):
        node = self.head
        while node is not None:
            old_next = node.next
            node.next = node.previous
            node.previous = old_next
            node = old_next
        self.head, self.tail = self.tail, self.head
        self.last_message = "Playlist reversed."

class CircularSinglyPlaylist:

    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0
        self.last_message = ""

    def _id_exists(self, song_id):
        if self.head is None:
            return False
        node = self.head
        while True:
            if node.song.song_id == song_id:
                return True
            node = node.next
            if node is self.head:
                return False

    def _validate_new_song(self, song):
        if not isinstance(song, Song):
            raise TypeError("song must be a Song object.")
        if self._id_exists(song.song_id):
            raise ValueError(f"Duplicate song id: {song.song_id}")

    def add_song(self, song):
        self._validate_new_song(song)
        new_node = CircularNode(song)
        if self.head is None:
            self.head = self.tail = self.current = new_node
            new_node.next = new_node
        else:
            new_node.next = self.head
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
        self.last_message = "Song added."

    def insert_song(self, position, song):
        if not isinstance(position, int) or isinstance(position, bool) or not 0 <= position <= self.size:
            raise IndexError("Insertion position must be between 0 and the playlist size")
        self._validate_new_song(song)
        new_node = CircularNode(song)

        if self.size == 0:
            self.head = self.tail = self.current = new_node
            new_node.next = new_node
        elif position == 0:
            new_node.next = self.head
            self.head = new_node
            self.tail.next = self.head
        elif position == self.size:
            new_node.next = self.head
            self.tail.next = new_node
            self.tail = new_node
        else:
            previous = self.head
            for _ in range(position - 1):
                previous = previous.next
            new_node.next = previous.next
            previous.next = new_node

        self.size += 1
        self.last_message = "Song inserted."

    def remove_song(self, song_id):
        if self.head is None:
            self.last_message = "Playlist is empty"
            return False

        previous = self.tail
        node = self.head
        while node.song.song_id != song_id:
            previous = node
            node = node.next
            if node is self.head:
                self.last_message = f"Song id {song_id} was not found."
                return False

        if self.size == 1:
            self.head = self.tail = self.current = None
        else:
            successor = node.next
            predecessor = previous
            previous.next = successor
            if node is self.head:
                self.head = successor
            if node is self.tail:
                self.tail = previous
            self.tail.next = self.head
            if node is self.current:
                self.current = successor

        self.size -= 1
        node.next = None
        self.last_message = "Song removed."
        return True

    def search_song(self, title):
        matches = []
        if self.head is None:
            return matches
        node = self.head
        while True:
            if node.song.title.casefold() == title.casefold():
                matches.append(node.song)
            node = node.next
            if node is self.head:
                break
        return matches

    def current_song(self):
        return None if self.current is None else self.current.song

    def next_song(self):
        if self.current is None:
            self.last_message = "Playlist is empty."
            return None
        self.current = self.current.next
        self.last_message = "Moved to next song"
        return self.current.song

    def display_playlist(self):
        songs = []
        if self.head is None:
            return songs
        node = self.head
        while True:
            songs.append(node.song)
            node = node.next
            if node is self.head:
                break
        return songs

    def total_duration(self):
        total = 0
        if self.head is None:
            return total
        node = self.head
        while True:
            total += node.song.duration
            node = node.next
            if node is self.head:
                break
        return total

    def reverse_playlist(self):
        if self.size < 2:
            self.last_message = "Playlist reversed "
            return
        old_head = self.head
        previous = self.tail
        node = self.head
        for _ in range(self.size):
            following = node.next
            node.next = previous
            previous = node
            node = following
        self.head = self.tail
        self.tail = old_head
        self.tail.next = self.head
        self.last_message = "Playlist reversed"