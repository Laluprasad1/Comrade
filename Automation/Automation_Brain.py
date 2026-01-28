from Automation.open_App import open_App
from Automation.Web_Open import openweb
import pyautogui as gui
from Automation.Play_Music_YT import play_music_on_youtube
from TextToSpeech import Fast_DF_TTS
from Automation.playmusic_Sfy import play_music_on_spotify
from Automation.Battery import check_percentage
from os import getcwd
import time
from Automation.tab_automation import perform_browser_action
from Automation.Youtube_play_back import perform_media_action
import pywhatkit
from Automation.scrool_system import perform_scroll_action
import threading
from TextToSpeech.Fast_DF_TTS import speak

def play():
    gui.press("space")
    
def search_google(text):
    """Search Google using URL method (most reliable).
    
    Args:
        text (str): Search query
        
    Returns:
        bool: True if search initiated successfully
    """
    try:
        import webbrowser
        
        if not text or not text.strip():
            print("✗ Empty search query")
            return False
        
        # Encode query for URL (replace spaces with +)
        query = text.strip().replace(" ", "+")
        
        # Create Google search URL
        url = f"https://www.google.com/search?q={query}"
        
        print(f"Opening Google search: {text}")
        print(f"URL: {url}")
        
        # Open in default browser
        webbrowser.open(url)
        
        print(f"✓ Google search opened for: {text}")
        return True
        
    except Exception as e:
        print(f"✗ Google search error: {e}")
        return False

def close():
    """Close active window using Alt+F4."""
    gui.hotkey('alt','f4')

def close_application(app_name):
    """Close a specific application by name.
    
    Args:
        app_name (str): Application name (e.g., 'notepad', 'calculator', 'chrome')
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        import subprocess
        import time
        
        app_name = app_name.lower().strip()
        
        # Map common app names to process names
        app_mapping = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "paint": "mspaint.exe",
            "word": "winword.exe",
            "excel": "excel.exe",
            "powerpoint": "powerpnt.exe",
            "chrome": "chrome.exe",
            "firefox": "firefox.exe",
            "edge": "msedge.exe",
            "opera": "opera.exe",
            "vlc": "vlc.exe",
            "spotify": "spotify.exe",
            "teams": "teams.exe",
            "discord": "discord.exe",
            "telegram": "telegram.exe",
            "whatsapp": "whatsapp.exe",
        }
        
        # Get process name from mapping
        process_name = app_mapping.get(app_name, f"{app_name}.exe")
        
        # Use taskkill to close the application
        result = subprocess.run(
            ["taskkill", "/IM", process_name, "/F"],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print(f"✓ Closed {app_name}")
            return True
        else:
            print(f"✗ Could not find or close {app_name}")
            return False
            
    except Exception as e:
        print(f"✗ Error closing application: {e}")
        return False
    
def search(text):
    gui.press("/")
    time.sleep(0.3)
    gui.typewrite(text, interval=0.05)

def Open_Brain(text):
    """Open application or website with error handling."""
    try:
        if "website" in text or "open website" in text:
            text = text.replace("open","").replace("website","").strip()
            speak(f"Navigating to {text}")
            openweb(text)
        else:
            text = text.replace("open","").replace("app","").strip()
            speak(f"Opening {text}")
            open_App(text)
    except Exception as e:
        print(f"Open brain error: {e}")
        try:
            speak("Could not open that application.")
        except:
            pass
    finally:
        clear_file()
        
def clear_file():
    try:
        with open(f"{getcwd()}\\input.txt","w") as file:
            file.truncate(0)
    except Exception as e:
        print(f"Error clearing file: {e}")

def Auto_main_brain(text):
    """Process automation commands with comprehensive error handling."""
    try:
        if text.startswith("open"):
            Open_Brain(text)
            
        elif "close" in text:
            try:
                # Check if specific app to close is mentioned
                app_keywords = ["notepad", "calculator", "paint", "word", "excel", "powerpoint", 
                               "chrome", "firefox", "edge", "opera", "vlc", "spotify", 
                               "teams", "discord", "telegram", "whatsapp"]
                
                app_to_close = None
                for app in app_keywords:
                    if app in text.lower():
                        app_to_close = app
                        break
                
                if app_to_close:
                    # Close specific application
                    speak(f"Closing {app_to_close}")
                    success = close_application(app_to_close)
                    if success:
                        speak(f"{app_to_close} closed successfully")
                    else:
                        speak(f"Could not close {app_to_close}. It might not be open.")
                else:
                    # Close active window
                    close()
                    speak("Window closed")
                    
            except Exception as e:
                print(f"Close error: {e}")
                try:
                    speak("Could not close that application.")
                except:
                    pass
            finally:
                clear_file()
        elif "play music" in text or "play music on youtube" in text:
            try:
                speak("Which song do you want to play?")
                clear_file()
                output_text = ""
                attempts = 0
                max_attempts = 30  # 30 seconds timeout
                
                while attempts < max_attempts:
                    try:
                        with open("input.txt","r") as file:
                            input_text = file.read().lower().strip()
                        if input_text and input_text != output_text:
                            output_text = input_text
                            # Play any non-empty input as song name
                            play_music_on_youtube(output_text)
                            clear_file()
                            break
                    except Exception as e:
                        print(f"Music input error: {e}")
                    
                    attempts += 1
                    time.sleep(1)
                
                if attempts >= max_attempts:
                    speak("Music request timeout.")
                    clear_file()
            except Exception as e:
                print(f"YouTube music error: {e}")
                clear_file()
            
        elif "play some music" in text or "play music on spotify" in text:
            try:
                speak("Which song do you want to play?")
                clear_file()
                output_text = ""
                attempts = 0
                max_attempts = 30
                
                while attempts < max_attempts:
                    try:
                        with open("input.txt", "r") as file:
                            input_text = file.read().lower().strip()
                        if input_text and input_text != output_text:
                            output_text = input_text
                            play_music_on_spotify(output_text)
                            clear_file()
                            break
                    except Exception as e:
                        print(f"Spotify input error: {e}")
                    
                    attempts += 1
                    time.sleep(1)
                
                if attempts >= max_attempts:
                    speak("Music request timeout.")
                    clear_file()
            except Exception as e:
                print(f"Spotify music error: {e}")
                clear_file()

        elif "check battery" in text:
            try:
                check_percentage()
            except Exception as e:
                print(f"Battery check error: {e}")
            finally:
                clear_file()
                
        elif text.startswith("search"):
            try:
                text = text.replace("search","").strip()
                speak(f"Searching for {text}")
                search(text)
                time.sleep(0.5)
                gui.press("enter")
            except Exception as e:
                print(f"Search error: {e}")
            finally:
                clear_file()
                
        elif "search in google" in text or "google search" in text:
            try:
                text = text.replace("search in google","").replace("google search","").strip()
                speak(f"Searching {text} on Google")
                search_google(text)
            except Exception as e:
                print(f"Google search error: {e}")
            finally:
                clear_file()
                
        elif "play" in text or "stop" in text or "pause" in text:
            try:
                play()
            except Exception as e:
                print(f"Playback control error: {e}")
            finally:
                clear_file()
                
        else:
            # Try browser, media, and scroll actions
            try:
                perform_browser_action(text)
            except Exception as e:
                print(f"Browser action error: {e}")
            
            try:
                perform_media_action(text)
            except Exception as e:
                print(f"Media action error: {e}")
            
            try:
                perform_scroll_action(text)
            except Exception as e:
                print(f"Scroll action error: {e}")
            
            clear_file()
        
    except Exception as e:
        print(f"Auto main brain error: {str(e)}")
        try:
            speak("An error occurred while processing that command.")
        except:
            pass
        finally:
            clear_file()
       