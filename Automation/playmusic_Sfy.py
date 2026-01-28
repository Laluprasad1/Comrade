import webbrowser
import pyautogui as ui
import time
from TextToSpeech.Fast_DF_TTS import speak

def play_music_on_spotify(song_name):
    """Play music on Spotify with error handling."""
    try:
        # Clean up song name
        song_name = song_name.strip().lower()
        
        if not song_name:
            speak("Please specify a song name.")
            return False
        
        print(f"Opening Spotify for: {song_name}")
        
        try:
            # Open Spotify
            webbrowser.open("https://open.spotify.com/")
            time.sleep(5)  # Wait for page to load
            
            # Try search with keyboard shortcut Ctrl+F (find in browser)
            ui.hotkey("ctrl", "f")
            time.sleep(0.5)
            
            # Type song name
            ui.typewrite(song_name, interval=0.05)
            time.sleep(1)
            
            # Try pressing Enter to search
            ui.press("enter")
            time.sleep(2)
            
            speak(f"Searching for {song_name} on Spotify")
            print(f"Successfully opened Spotify search for: {song_name}")
            return True
            
        except Exception as e:
            print(f"Spotify browser automation error: {e}")
            
            # Fallback: Open Spotify directly with search URL
            try:
                search_query = song_name.replace(" ", "%20")
                spotify_url = f"https://open.spotify.com/search/{search_query}"
                webbrowser.open(spotify_url)
                speak(f"Opening Spotify search for {song_name}")
                print(f"Opened: {spotify_url}")
                return True
            except Exception as e2:
                print(f"Spotify fallback error: {e2}")
                speak("Could not open Spotify.")
                return False
    
    except Exception as e:
        print(f"Music playback error: {e}")
        try:
            speak("An error occurred while trying to play music on Spotify.")
        except:
            pass
        return False
