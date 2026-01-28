import webbrowser
import time
from Automation.Web_Data import websites
from TextToSpeech.Fast_DF_TTS import speak

def openweb(webname):
    """Open website by name with error handling and fallback."""
    try:
        # Import fresh to get latest data
        from Automation.Web_Data import websites as current_websites
        
        # Clean input
        webname = webname.lower().strip()
        
        if not webname:
            speak("Please specify a website name.")
            return False
        
        # Remove common prefixes
        webname = webname.replace("open ", "").replace("visit ", "").replace("go to ", "").replace("website", "").strip()
        
        print(f"[DEBUG] Looking for website: '{webname}'")
        
        # Try exact match first
        if webname in current_websites:
            url = current_websites[webname]
            print(f"✓ Found exact match: {webname} → {url}")
            try:
                print(f"Opening website: {webname}")
                webbrowser.open(url, new=1, autoraise=True)  # new=1: same window, autoraise=True: focus window
                time.sleep(2)
                return True
            except Exception as e:
                print(f"Error opening {webname}: {e}")
                return False
        
        # Try partial match (if user says "google" or "search google")
        words = webname.split()
        for word in words:
            if word in current_websites:
                url = current_websites[word]
                print(f"✓ Found partial match: {word} → {url}")
                try:
                    print(f"Opening website: {word}")
                    webbrowser.open(url, new=1, autoraise=True)
                    time.sleep(2)
                    return True
                except Exception as e:
                    print(f"Error opening {word}: {e}")
                    return False
        
        # Fallback: Try to open as URL if it looks like one
        if "." in webname and " " not in webname:
            try:
                if not webname.startswith("http"):
                    webname = "https://" + webname
                print(f"Opening URL: {webname}")
                webbrowser.open(webname, new=1, autoraise=True)
                time.sleep(2)
                return True
            except Exception as e:
                print(f"Error opening URL {webname}: {e}")
        
        # Website not found
        available = ", ".join(list(current_websites.keys())[:5])
        print(f"✗ Website '{webname}' not found. Available: {available}...")
        try:
            speak(f"Website not found. Available: {available}")
        except:
            pass
        return False
        
    except Exception as e:
        print(f"Web open error: {e}")
        try:
            speak("Could not open website.")
        except:
            pass
        return False