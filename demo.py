from playlist_engine import Song, SinglyPlaylist, DoublyPlaylist, CircularSinglyPlaylist

def names(playlist):
    return " -> ".join(song.title for song in playlist.display_playlist())

def run_demo(playlist_class, label):
    playlist = playlist_class()
    a = Song("A", "Song A", "Artist A", "Album A", 180)
    b = Song("B", "Song B", "Artist B", "Album B", 240)
    c = Song("C", "Song C", "Artist C", "Album C", 200)

    playlist.add_song(a)
    playlist.add_song(b)
    playlist.add_song(c)
    print(f"\n{label}: {names(playlist)}")
    print("Total duration:", playlist.total_duration(), "seconds")

    if isinstance(playlist, DoublyPlaylist):
        playlist.next_song()       
        playlist.next_song()       
        playlist.previous_song()   
        print("After B -> C -> B navigation, current:", playlist.current_song().title)
    elif isinstance(playlist, SinglyPlaylist):
        playlist.next_song()       
        playlist.next_song()      
        playlist.next_song()       
        print("Boundary message:", playlist.last_message)
    else:
        playlist.next_song()       
        playlist.next_song()       
        playlist.next_song()      
        print("After advancing from C, current:", playlist.current_song().title)

    if isinstance(playlist, CircularSinglyPlaylist):
        playlist.current = playlist.head.next  
    else:
        playlist.current = playlist.head.next  
    playlist.remove_song("B")
    print("After deleting B:", names(playlist))
    print("Selected song:", playlist.current_song().title)
    print("Duration:", playlist.total_duration(), "seconds")
    playlist.reverse_playlist()
    print("After reverse:", names(playlist))
    print("Selected song remains:", playlist.current_song().title)


if __name__ == "__main__":
    run_demo(SinglyPlaylist, "Singly linked")
    run_demo(DoublyPlaylist, "Doubly linked")
    run_demo(CircularSinglyPlaylist, "Circular singly linked")