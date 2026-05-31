"""
Mallory Rich
IS 303

Context: playlist
Domain: music
Item Class: song
Container Class: playlist

Inputs:
- song titles, artists, and lengths

Processes:
- Song class: stores song titles, artists, and lengths, displays info
- Playlist class: stores songs in a list, Add song, remove song, find total duration,
                  find longest song, displays all songs

Outputs:
- each song's info, total duration of playlist, longest song


CLASS: Song
RESPONSIBILITIES                    | COLLABORATORS
------------------------------------|-------------
Knows title, artist, minutes        |
Can display self as str             |


CLASS: Playlist
RESPONSIBILITIES                    | COLLABORATORS
------------------------------------|-------------
Knows playlist name                 |
Knows songs in playlist             |
Can add or remove song              | Song
Can calculate total duration        | Song
Can find longest song               | Song
Can display self as str             | Song

"""

#Classes and Functions

class Song:
    def __init__(self, title, artist, minutes):
        self.title = title
        self.artist = artist
        self.minutes = minutes

    def __str__(self):
        return f"'{self.title}' by {self.artist} ({self.minutes} minutes)"
    
class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)

    def remove_song(self, song):
        self.songs.remove(song)

    def calc_tot_duration(self):
        if len(self.songs) == 0:
            return 0
        total = sum(song.minutes for song in self.songs)
        return total
    
    def find_longest_song(self):
        if len(self.songs) == 0:
            return None
        longest = self.songs[0]
        for song in self.songs:
            if song.minutes > longest.minutes:
                longest = song
        return longest
    
    def __str__(self):
        header = f"Playlist: {self.name} ({self.calc_tot_duration()} minutes)"
        song_list = ""
        for song in self.songs:
            song_list = song_list + f"\n - {song}"
        return header + song_list
    

# Main Flow

playlist = Playlist("Stargazing")

playlist.add_song(Song("Be By You", "Luke Combs", 3))
playlist.add_song(Song("The Painter", "Cody Johnson", 3))
playlist.add_song(Song("'Til You Can't", "Cody Johnson", 4))

print(playlist)
print(f"Longest Song: {playlist.find_longest_song()}")