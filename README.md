# Soundvenue Top 50 Danish Albums Playlist Creator

Automatically create a Spotify playlist with the top 50 Danish albums from 2000-2025.

## Prerequisites

- Python 3.7 or higher
- A Spotify account
- Spotify Developer API credentials

## Setup

### 1. Get Spotify API Credentials

1. Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Log in with your Spotify account
3. Click "Create app"
4. Fill in the details:
   - App name: "Playlist Creator" (or any name)
   - App description: "Create playlists from album lists"
   - Redirect URI: `http://127.0.0.1:8888/callback`
   - Check the box to agree to terms
5. Click "Save"
6. On your app page, click "Settings"
7. Note your **Client ID** and **Client Secret**

### 2. Configure Environment Variables

Create a `.env` file in the project directory:

```bash
cp .env.example .env
```

Edit `.env` and add your Spotify credentials:

```
SPOTIPY_CLIENT_ID=your_client_id_here
SPOTIPY_CLIENT_SECRET=your_client_secret_here
SPOTIPY_REDIRECT_URI=http://127.0.0.1:8888/callback
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

Run the script to create the playlist:

```bash
python create_playlist.py
```

On first run, the script will:
1. Open your browser to authenticate with Spotify
2. Ask you to authorize the app
3. Redirect to localhost (the page won't load, but that's OK)
4. Copy the entire redirected URL and paste it back into the terminal

The script will then:
- Create a new playlist called "Soundvenue Top 50 DK (2000-2025)"
- Search for each album on Spotify
- Add all tracks from each album to the playlist
- Display a summary with the playlist URL

## Album List

The playlist includes 50 albums from Danish artists spanning 2000-2025:

- Nia Xamanek — Delerio Real (2021)
- Marwan — P.E.R.K.E.R. (2007)
- Guldimund — Jeg venter i lyset (2023)
- Chinah — Once the Lights Are On (2016)
- Tobias Rahim — Når sjælen kaster op (2022)
- And 45 more...

## Troubleshooting

**"No module named 'spotipy'"**
- Make sure you ran `pip install -r requirements.txt`

**"Invalid client"**
- Check that your Client ID and Client Secret are set correctly in `.env`
- Make sure there are no extra spaces in the `.env` file

**"Invalid redirect URI" or "This redirect URI is not secure"**
- Make sure you added `http://127.0.0.1:8888/callback` to your app settings in the Spotify Dashboard
- Check that SPOTIPY_REDIRECT_URI in `.env` matches exactly: `http://127.0.0.1:8888/callback`

**"Album not found"**
- Some albums may not be available on Spotify
- The script will show which albums couldn't be found at the end

## Notes

- The playlist is created as public by default
- If an album isn't found, the script will continue with the remaining albums
- You can run the script multiple times (it will create a new playlist each time)
- Keep your `.env` file secure and never commit it to version control (it's already in `.gitignore`)
