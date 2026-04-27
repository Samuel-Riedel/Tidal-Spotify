from dotenv import load_dotenv
import os
import spotipy
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()

client_id = os.getenv("SPOTIPY_CLIENT_ID")
client_secret = os.getenv("SPOTIPY_CLIENT_SECRET")
redirect_uri = os.getenv("SPOTIPY_REDIRECT_URI")

def load_songs(file_path):
    songs = []

    with open(file_path, "r") as file:
        for line in file:
            clean_line = line.strip()

            if clean_line:
                songs.append(clean_line)
                print(f"Loaded from file: {clean_line}")

            else:
                print(f"Error on song {clean_line}")
    return songs


def parse_song_line(line):
    if " - " not in line:
        return None, None
    artist, song = line.split(" - ", 1)
    return artist.strip(), song.strip()

def search_track(sp,artist,song):
    query = f"track:{song} artist:{artist}"
    result = sp.search(q=query, type="track", limit=1)
    items = result["tracks"]["items"]

    if not items:
        return None
    return items[0]

def write_log(message):
    with open("logs.txt","a") as file:
        file.write(message + "\n")

def add_tracks_to_playlist(sp, playlist_id, track_ids):
    chunk_size = 100

    for i in range(0, len(track_ids), chunk_size):
        chunk = track_ids[i:i + chunk_size]
        sp.playlist_add_items(playlist_id,chunk)
        print(f"Added chunk:{len(chunk)}songs")

print("CLIENT_ID loaded:", bool(client_id))
print("CLIENT_SECRET loaded:", bool(client_secret))
print("REDIRECT_URI loaded:",bool(redirect_uri))

scope = "playlist-modify-private playlist-modify-public"

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        client_id=client_id,
        client_secret=client_secret,
        redirect_uri=redirect_uri,
        scope=scope,
        open_browser=False,
        cache_path=".cache"
    )
)

me= sp.current_user()
print("Logged in as:",me["display_name"])
print("User ID:", me["id"])

user_id = me["id"]

playlist = sp.current_user_playlist_create(
    name="TIDAL Import Test",
    public=False,
    description="Playlist de prueba importada desde TIDAL"
)

print("Playlist creada:", playlist["name"])
print("Playlist ID:", playlist["id"])
print("Playlist URL:", playlist["external_urls"]["spotify"])

songs = load_songs("songs.txt")
track_ids = []

for line in songs:
    artist,song = parse_song_line(line)

    if not artist or not song:
        print("Formato Invalido:", line)
        write_log(f"INVALID FORMAT {line}")
        continue

    track = search_track(sp,artist,song)

    if track:
        track_ids.append(track["id"])
        print("Found:", track["name"],"-", track["artists"][0]["name"])
    else:
        print("No encontrada:",line)
        write_log(f"NOT FOUND {line}")
if track_ids:
    add_tracks_to_playlist(sp, playlist["id"], track_ids)
    print(f"Se añadieron {len(track_ids)} canciones a la playlist")

else:
    print("No se encontro ninguna cancion")





