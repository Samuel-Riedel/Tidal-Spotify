from dotenv import load_dotenv
import os
import spotipy
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()

client_id = os.getenv("SPOTIPY_CLIENT_ID")
client_secret = os.getenv("SPOTIPY_CLIENT_SECRET")
redirect_uri = os.getenv("SPOTIPY_REDIRECT_URI")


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

query = "track:Me sube la bilirrubina artist:Juan Luis Guerra"
result = sp.search(q=query, type="track",limit=1)

items =result["tracks"]["items"]

if items:
    first_track = items[0]
    track_name = first_track["name"]
    artist_name = first_track["artists"][0]["name"]
    track_id = first_track["id"]
    
    print("Found:", track_name,"-",artist_name)
    print("Track_ID", track_id)

    sp.playlist_add_items(playlist["id"],[track_id])
    print("Cancion añadida a la playlist")

else:
    print("No se encontro la canción")
