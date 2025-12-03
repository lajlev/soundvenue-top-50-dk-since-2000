#!/usr/bin/env python3
"""
Create a Spotify playlist from a list of Danish albums (2000-2025)
"""

import spotipy
from spotipy.oauth2 import SpotifyOAuth
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Album list
ALBUMS = [
    {"artist": "Nia Xamanek", "album": "Delerio Real", "year": 2021},
    {"artist": "Marwan", "album": "P.E.R.K.E.R.", "year": 2007},
    {"artist": "Guldimund", "album": "Jeg venter i lyset", "year": 2023},
    {"artist": "Chinah", "album": "Once the Lights Are On", "year": 2016},
    {"artist": "Tobias Rahim", "album": "Når sjælen kaster op", "year": 2022},
    {"artist": "Soho Rezanejad", "album": "Idolatry", "year": 2015},
    {"artist": "Superheroes", "album": "Igloo", "year": 2000},
    {"artist": "Lord Siva", "album": "100 / 180", "year": 2014},
    {"artist": "Lucy Love", "album": "Superbillion(s)", "year": 2009},
    {"artist": "Nik & Jay", "album": "Nik & Jay", "year": 2002},
    {"artist": "Fallulah", "album": "The Black Cat Neighbourhood", "year": 2010},
    {"artist": "Outlandish", "album": "Outland's Official", "year": 2000},
    {"artist": "ML Buch", "album": "Skinned", "year": 2020},
    {"artist": "Malk de Koijn", "album": "Sneglzilla", "year": 2002},
    {"artist": "Peter Sommer", "album": "På den anden side", "year": 2004},
    {"artist": "Annika", "album": "AW", "year": 2025},
    {"artist": "Den Sorte Skole", "album": "Lektion #1", "year": 2006},
    {"artist": "Lise Westzynthius", "album": "Tæt på en kold favn", "year": 2012},
    {"artist": "Hans Philip", "album": "Forevigt", "year": 2019},
    {"artist": "Blue Foundation", "album": "Sweep of Days", "year": 2004},
    {"artist": "Fraads", "album": "Fryys", "year": 2018},
    {"artist": "DJ Static", "album": "Rolig under pres", "year": 2012},
    {"artist": "Jamaika", "album": "SxB på fri fod", "year": 2016},
    {"artist": "Andreas Odbjerg", "album": "Hjem fra fabrikken", "year": 2022},
    {"artist": "Speaker Bite Me", "album": "If Love Is Missing It Must Be Imposed", "year": 2000},
    {"artist": "Gilli", "album": "Kiko", "year": 2019},
    {"artist": "Figurines", "album": "Skeleton", "year": 2005},
    {"artist": "Courtesy", "album": "Fra eufori", "year": 2023},
    {"artist": "Ganger", "album": "Mørk", "year": 2019},
    {"artist": "Bisse", "album": "Bitchin", "year": 2016},
    {"artist": "Junior Senior", "album": "D-D-Don't Stop the Beat", "year": 2002},
    {"artist": "Xet", "album": "Xet", "year": 2015},
    {"artist": "The Minds of 99", "album": "Solkongen", "year": 2018},
    {"artist": "Quadron", "album": "Avalanche", "year": 2013},
    {"artist": "Medina", "album": "Velkommen til Medina", "year": 2009},
    {"artist": "Iceage", "album": "New Brigade", "year": 2011},
    {"artist": "AV AV AV", "album": "They Live", "year": 2016},
    {"artist": "Ulige Numre", "album": "Ulige Numre", "year": 2011},
    {"artist": "Suspekt", "album": "Primær", "year": 2007},
    {"artist": "Liss", "album": "First", "year": 2016},
    {"artist": "Trentemøller", "album": "The Last Resort", "year": 2006},
    {"artist": "C.V. Jørgensen", "album": "Fraklip fra det fjerne", "year": 2017},
    {"artist": "Rasmus Seebach", "album": "Rasmus Seebach", "year": 2009},
    {"artist": "MØ", "album": "No Mythologies to Follow", "year": 2014},
    {"artist": "Sivas", "album": "d.a.u.d.a. II", "year": 2014},
    {"artist": "Agnes Obel", "album": "Philharmonics", "year": 2010},
    {"artist": "Nephew", "album": "USADSB", "year": 2004},
    {"artist": "The Raveonettes", "album": "Whip It On", "year": 2002},
    {"artist": "Efterklang", "album": "Piramida", "year": 2012},
    {"artist": "Ukendt Kunstner", "album": "Neonlys", "year": 2014},
]

PLAYLIST_NAME = "Soundvenue Top 50 DK (2000-2025)"
PLAYLIST_DESCRIPTION = "Danish albums from 2000-2025"


def search_album(sp, artist, album_name, year):
    """
    Search for an album using multiple strategies to increase success rate
    Returns album dict if found, None otherwise
    """

    # Strategy 1: Structured search with album and artist fields
    query = f"album:{album_name} artist:{artist}"
    results = sp.search(q=query, type='album', limit=10)
    if results['albums']['items']:
        return results['albums']['items'][0]

    # Strategy 2: Simple combined search
    query = f"{album_name} {artist}"
    results = sp.search(q=query, type='album', limit=10)
    if results['albums']['items']:
        # Filter by artist name (case-insensitive partial match)
        for album in results['albums']['items']:
            album_artist = album['artists'][0]['name'].lower()
            if artist.lower() in album_artist or album_artist in artist.lower():
                return album

    # Strategy 3: Search by artist first, then filter albums
    query = f"artist:{artist}"
    results = sp.search(q=query, type='artist', limit=5)
    if results['artists']['items']:
        artist_id = results['artists']['items'][0]['id']
        # Get all albums from this artist
        albums = sp.artist_albums(artist_id, album_type='album', limit=50)

        # Try exact match first
        album_name_lower = album_name.lower()
        for album in albums['items']:
            if album['name'].lower() == album_name_lower:
                return album

        # Try partial match
        for album in albums['items']:
            if album_name_lower in album['name'].lower() or album['name'].lower() in album_name_lower:
                # Check if year matches (if available)
                if year and 'release_date' in album:
                    album_year = int(album['release_date'][:4])
                    if abs(album_year - year) <= 1:  # Allow 1 year difference
                        return album
                else:
                    return album

    # Strategy 4: Very loose search - just the album name
    query = album_name
    results = sp.search(q=query, type='album', limit=20)
    if results['albums']['items']:
        # Try to find a match with year
        for album in results['albums']['items']:
            album_artist = album['artists'][0]['name'].lower()
            if artist.lower() in album_artist or album_artist in artist.lower():
                if year and 'release_date' in album:
                    album_year = int(album['release_date'][:4])
                    if abs(album_year - year) <= 1:
                        return album

    return None


def create_spotify_playlist():
    """Create Spotify playlist and add all tracks from the albums"""

    # Set up Spotify authentication
    scope = "playlist-modify-public playlist-modify-private"
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(scope=scope))

    # Get current user
    user = sp.current_user()
    user_id = user['id']
    print(f"Authenticated as: {user['display_name']} ({user_id})")

    # Create playlist
    playlist = sp.user_playlist_create(
        user_id,
        PLAYLIST_NAME,
        public=True,
        description=PLAYLIST_DESCRIPTION
    )
    playlist_id = playlist['id']
    print(f"\nCreated playlist: {PLAYLIST_NAME}")
    print(f"Playlist URL: {playlist['external_urls']['spotify']}")

    # Search for each album and add tracks
    track_uris = []
    not_found = []

    for idx, album_info in enumerate(ALBUMS, 1):
        artist = album_info['artist']
        album_name = album_info['album']
        year = album_info['year']

        print(f"\n[{idx}/{len(ALBUMS)}] Searching: {artist} - {album_name} ({year})")

        # Search for the album using multiple strategies
        album = search_album(sp, artist, album_name, year)

        if album:
            album_id = album['id']
            album_url = album['external_urls']['spotify']

            print(f"  ✓ Found: {album['name']} by {album['artists'][0]['name']}")
            print(f"    URL: {album_url}")

            # Get all tracks from the album
            tracks = sp.album_tracks(album_id)
            album_track_uris = [track['uri'] for track in tracks['items']]
            track_uris.extend(album_track_uris)

            print(f"    Added {len(album_track_uris)} tracks")
        else:
            print(f"  ✗ Not found")
            not_found.append(f"{artist} - {album_name} ({year})")

    # Add all tracks to playlist (Spotify allows max 100 tracks per request)
    if track_uris:
        print(f"\n\nAdding {len(track_uris)} tracks to playlist...")
        for i in range(0, len(track_uris), 100):
            batch = track_uris[i:i+100]
            sp.playlist_add_items(playlist_id, batch)
        print("✓ All tracks added!")

    # Summary
    print(f"\n{'='*60}")
    print(f"SUMMARY")
    print(f"{'='*60}")
    print(f"Playlist: {PLAYLIST_NAME}")
    print(f"URL: {playlist['external_urls']['spotify']}")
    print(f"Total tracks added: {len(track_uris)}")
    print(f"Albums found: {len(ALBUMS) - len(not_found)}/{len(ALBUMS)}")

    if not_found:
        print(f"\n⚠ Albums not found on Spotify ({len(not_found)}):")
        for album in not_found:
            print(f"  - {album}")

    return playlist['external_urls']['spotify']


if __name__ == "__main__":
    try:
        playlist_url = create_spotify_playlist()
        print(f"\n✓ Success! Open your playlist: {playlist_url}")
    except Exception as e:
        print(f"\n✗ Error: {e}", file=sys.stderr)
        sys.exit(1)
