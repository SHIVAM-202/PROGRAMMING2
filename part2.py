# Shivam patel - 25114960

class Song:
    def __init__(self, song_id, title, artist, duration):
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.duration = duration

    def display_song_info(self):
        print(f"ID: {self.song_id} | {self.title} by {self.artist}")

class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = [] # List to hold our song objects

    def add_song(self, song):
        self.songs.append(song)
        print(f"Added: {song.title}")

    def remove_song(self, song_id):
        for song in self.songs:
            if song.song_id == song_id:
                self.songs.remove(song)
                print(f"Removed: {song.title}")
                return
        print("Song not found.")

    def view_playlist(self):
        print(f"\n--- {self.name} Playlist ---")
        for song in self.songs:
            song.display_song_info()

# --- DEMONSTRATION CODE ---

# 1. Create the playlist
my_radio = Playlist("Shivam's Hits")

# 2. Add songs manually using inputs
print("Enter details for a new song:")
id1 = input("Song ID: ")
name1 = input("Title: ")
art1 = input("Artist: ")
dur1 = int(input("Duration (sec): "))

s1 = Song(id1, name1, art1, dur1)
my_radio.add_song(s1)

# 3. Add a second song automatically (for speed)
s2 = Song("2", "Stayin' Alive", "Bee Gees", 285)
my_radio.add_song(s2)

# 4. Show everything
my_radio.view_playlist()

# 5. Remove one
rem_id = input("\nEnter a Song ID to remove: ")
my_radio.remove_song(rem_id)

# 6. Show final list
my_radio.view_playlist()