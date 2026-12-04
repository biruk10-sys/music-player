import unittest
from playlist_engine import Song, SinglyPlaylist, DoublyPlaylist, CircularSinglyPlaylist

def song(song_id, title=None, duration=10):
    return Song(song_id, title or f"Song {song_id}", "Test Artist", "Test Album", duration)

class CommonPlaylistTests:
    playlist_class = None

    def setUp(self):
        self.p = self.playlist_class()

    def test_empty_state_and_operations(self):
        self.assertIsNone(self.p.head)
        self.assertIsNone(self.p.tail)
        self.assertIsNone(self.p.current)
        self.assertIsNone(self.p.current_song())
        self.assertIsNone(self.p.next_song())
        self.assertEqual(self.p.display_playlist(), [])
        self.assertEqual(self.p.total_duration(), 0)
        self.p.reverse_playlist()
        self.assertFalse(self.p.remove_song("missing"))

    def test_add_search_duration_and_duplicate_id(self):
        self.p.add_song(song(1, "Hello", 180))
        self.p.add_song(song(2, "HELLO", 240))
        self.p.add_song(song(3, "Other", 200))
        self.assertEqual(len(self.p.search_song("hello")), 2)
        self.assertEqual(self.p.total_duration(), 620)
        with self.assertRaises(ValueError):
            self.p.add_song(song(2, "Different title"))
        self.assertEqual(self.p.size, 3)

    def test_insert_at_head_middle_tail_and_invalid_position(self):
        self.p.add_song(song(2))
        self.p.insert_song(0, song(1))
        self.p.insert_song(2, song(3))
        self.assertEqual([x.song_id for x in self.p.display_playlist()], [1, 2, 3])
        with self.assertRaises(IndexError):
            self.p.insert_song(5, song(4))
        self.assertEqual(self.p.size, 3)

    def test_invalid_duration(self):
        with self.assertRaises(ValueError):
            Song(99, "Bad", "Artist", "Album", 0)

    def test_remove_head_middle_tail_and_missing(self):
        for i in range(1, 4):
            self.p.add_song(song(i))
        self.assertFalse(self.p.remove_song(99))
        self.assertTrue(self.p.remove_song(1))
        self.assertTrue(self.p.remove_song(2))
        self.assertTrue(self.p.remove_song(3))
        self.assertEqual(self.p.size, 0)
        self.assertIsNone(self.p.head)
        self.assertIsNone(self.p.tail)
        self.assertIsNone(self.p.current)

    def test_current_deletion_and_reverse_preserve_selection(self):
        for i in range(1, 4):
            self.p.add_song(song(i))
        self.p.current = self.p.head.next
        self.assertTrue(self.p.remove_song(2))
        self.assertEqual(self.p.current_song().song_id, 3)
        self.p.reverse_playlist()
        self.assertEqual([x.song_id for x in self.p.display_playlist()], [3, 1])
        self.assertEqual(self.p.current_song().song_id, 3)

    def test_single_node(self):
        self.p.add_song(song(1))
        self.p.remove_song(1)
        self.assertIsNone(self.p.current_song())
        self.assertEqual(self.p.display_playlist(), [])


class TestSingly(CommonPlaylistTests, unittest.TestCase):
    playlist_class = SinglyPlaylist

    def test_next_boundary(self):
        self.p.add_song(song(1))
        self.p.add_song(song(2))
        self.p.next_song()
        self.p.next_song()
        self.assertEqual(self.p.current_song().song_id, 2)
        self.p.next_song()
        self.assertEqual(self.p.current_song().song_id, 2)
        self.assertIn("End", self.p.last_message)


class TestDoubly(CommonPlaylistTests, unittest.TestCase):
    playlist_class = DoublyPlaylist

    def test_backward_forward_and_boundaries(self):
        for i in range(1, 4):
            self.p.add_song(song(i))
        self.p.next_song()
        self.p.next_song()
        self.assertEqual(self.p.previous_song().song_id, 2)
        self.p.previous_song()
        self.assertEqual(self.p.current_song().song_id, 1)
        self.p.previous_song()
        self.assertEqual(self.p.current_song().song_id, 1)
        self.assertIn("Start", self.p.last_message)

    def test_links_after_mutations_and_reverse(self):
        for i in range(1, 5):
            self.p.add_song(song(i))
        self.p.insert_song(2, song(9))
        self.p.remove_song(2)
        self.p.reverse_playlist()
        node = self.p.head
        previous = None
        count = 0
        while node is not None:
            self.assertIs(node.previous, previous)
            previous = node
            node = node.next
            count += 1
        self.assertIs(previous, self.p.tail)
        self.assertEqual(count, self.p.size)
        self.assertIsNone(self.p.head.previous)
        self.assertIsNone(self.p.tail.next)


class TestCircular(CommonPlaylistTests, unittest.TestCase):
    playlist_class = CircularSinglyPlaylist

    def test_wraparound_and_traversal_terminates(self):
        for i in range(1, 4):
            self.p.add_song(song(i))
        self.p.current = self.p.tail
        self.assertEqual(self.p.next_song().song_id, 1)
        self.assertEqual(len(self.p.display_playlist()), 3)
        self.assertEqual(self.p.total_duration(), 30)
        self.assertIs(self.p.tail.next, self.p.head)

    def test_circular_links_after_insert_remove_reverse(self):
        for i in range(1, 4):
            self.p.add_song(song(i))
        self.p.insert_song(0, song(0))
        self.p.remove_song(2)
        self.p.reverse_playlist()
        self.assertIs(self.p.tail.next, self.p.head)
        self.assertEqual(len(self.p.display_playlist()), self.p.size)
        self.assertEqual([x.song_id for x in self.p.display_playlist()], [3, 1, 0])

    def test_current_deletion_selects_circular_successor(self):
        for i in range(1, 4):
            self.p.add_song(song(i))
        self.p.current = self.p.tail
        self.p.remove_song(3)
        self.assertEqual(self.p.current_song().song_id, 1)


if __name__ == "__main__":
    unittest.main()