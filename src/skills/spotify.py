"""
Spotify Skill (Optional)
Control Spotify playback - requires setup

To use this:
1. Install spotipy: pip install spotipy
2. Create a Spotify app at https://developer.spotify.com/dashboard
3. Add your credentials to .env file
4. Set redirect URI in Spotify dashboard
"""

import os
from typing import Optional

# Uncomment when you're ready to set this up:
# import spotipy
# from spotipy.oauth2 import SpotifyOAuth


class SpotifySkill:
    def __init__(self):
        self.sp = None
        self.enabled = False
        
        # Try to initialize Spotify client
        # self._init_spotify()
    
    def _init_spotify(self):
        """Initialize Spotify client (requires credentials)"""
        try:
            client_id = os.getenv("SPOTIFY_CLIENT_ID")
            client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")
            redirect_uri = os.getenv("SPOTIFY_REDIRECT_URI", "http://localhost:8888/callback")
            
            if not client_id or not client_secret:
                print("Spotify credentials not found. Spotify features disabled.")
                return
            
            # Uncomment when ready:
            # self.sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
            #     client_id=client_id,
            #     client_secret=client_secret,
            #     redirect_uri=redirect_uri,
            #     scope="user-modify-playback-state user-read-playback-state"
            # ))
            # self.enabled = True
            # print("Spotify integration enabled")
            
        except Exception as e:
            print(f"Spotify init error: {e}")
            self.enabled = False
    
    async def play(self, track_name: Optional[str] = None):
        """
        Play a track or resume playback
        
        Args:
            track_name: Name of track to play (optional)
        
        Returns:
            Response text
        """
        if not self.enabled:
            return "Spotify is not configured. Check the setup instructions."
        
        try:
            if track_name:
                # Search for track
                results = self.sp.search(q=track_name, limit=1, type="track")
                if results["tracks"]["items"]:
                    track_uri = results["tracks"]["items"][0]["uri"]
                    self.sp.start_playback(uris=[track_uri])
                    return f"Playing {track_name} on Spotify."
                else:
                    return f"I couldn't find '{track_name}' on Spotify."
            else:
                # Resume playback
                self.sp.start_playback()
                return "Resuming Spotify."
                
        except Exception as e:
            print(f"Spotify play error: {e}")
            return "I had trouble with Spotify."
    
    async def pause(self):
        """Pause playback"""
        if not self.enabled:
            return "Spotify is not configured."
        
        try:
            self.sp.pause_playback()
            return "Paused."
        except Exception as e:
            print(f"Spotify pause error: {e}")
            return "I couldn't pause Spotify."
    
    async def next_track(self):
        """Skip to next track"""
        if not self.enabled:
            return "Spotify is not configured."
        
        try:
            self.sp.next_track()
            return "Next track."
        except Exception as e:
            print(f"Spotify next error: {e}")
            return "I couldn't skip tracks."
    
    async def previous_track(self):
        """Go to previous track"""
        if not self.enabled:
            return "Spotify is not configured."
        
        try:
            self.sp.previous_track()
            return "Previous track."
        except Exception as e:
            print(f"Spotify previous error: {e}")
            return "I couldn't go back."
    
    async def get_current_track(self):
        """Get currently playing track info"""
        if not self.enabled:
            return "Spotify is not configured."
        
        try:
            current = self.sp.current_playback()
            if current and current["item"]:
                track = current["item"]["name"]
                artist = current["item"]["artists"][0]["name"]
                return f"Currently playing {track} by {artist}."
            else:
                return "Nothing is playing on Spotify."
        except Exception as e:
            print(f"Spotify current track error: {e}")
            return "I couldn't check what's playing."