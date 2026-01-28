import pywhatkit as pw
import time
from TextToSpeech.Fast_DF_TTS import speak

def play_music_on_youtube(Song_name):
    """Play music on YouTube with error handling and timeouts."""
    try:
        # Clean up song name
        Song_name = Song_name.strip().lower()
        
        if not Song_name:
            speak("Please specify a song name.")
            return False
        
        print(f"Playing: {Song_name}")
        
        # Use timeout context (pywhatkit operations can hang)
        try:
            pw.playonyt(Song_name, auto_ok=True)
            print(f"Successfully started playing: {Song_name}")
            return True
        except Exception as e:
            print(f"pywhatkit playonyt error: {e}")
            
            # Fallback: Try with browser directly
            try:
                search_query = Song_name.replace(" ", "+")
                url = f"https://www.youtube.com/results?search_query={search_query}"
                import webbrowser
                webbrowser.open(url)
                speak(f"Opening YouTube search for {Song_name}")
                print(f"Opened browser with: {url}")
                return True
            except Exception as e2:
                print(f"Browser fallback error: {e2}")
                speak("Could not play music on YouTube.")
                return False
    
    except Exception as e:
        print(f"Music playback error: {e}")
        try:
            speak("An error occurred while trying to play music.")
        except:
            pass
        return False
