import wmi
from TextToSpeech.Fast_DF_TTS import speak

def get_brightness_windows():
    """Get current screen brightness percentage on Windows."""
    try:
        # Try WMI method first (most reliable)
        w = wmi.WMI(namespace='wmi')
        brightness_methods = w.WmiMonitorBrightness()
        
        # Check if any brightness monitor was found
        if not brightness_methods:
            print("✗ No brightness monitors found via WMI")
            return None
        
        brightness_percentage = brightness_methods[0].CurrentBrightness
        
        # Validate brightness value
        if brightness_percentage is None:
            print("✗ Brightness value is None")
            return None
        
        # Ensure it's in valid range 0-100
        if not 0 <= brightness_percentage <= 100:
            print(f"⚠ Brightness value out of range: {brightness_percentage}")
            return None
        
        print(f"✓ Brightness retrieved: {brightness_percentage}%")
        return brightness_percentage
        
    except PermissionError:
        print("✗ Permission denied: Run with administrator privileges")
        return None
    except AttributeError:
        print("✗ WMI attribute error - brightness monitor not accessible")
        return None
    except Exception as e:
        print(f"✗ Error getting brightness: {e}")
        return None

def check_br_persentage():
    """Check and announce current screen brightness."""
    try:
        brightness = get_brightness_windows()
        
        if brightness is None:
            try:
                speak("Could not retrieve brightness information. You may need to run as administrator.")
            except:
                pass
            return False
        
        # Provide feedback based on brightness level
        if brightness < 30:
            description = "quite dim"
        elif brightness < 60:
            description = "moderately bright"
        elif brightness < 80:
            description = "bright"
        else:
            description = "very bright"
        
        message = f"Current brightness is {int(brightness)} percent, which is {description}"
        speak(message)
        print(f"✓ {message}")
        return True
        
    except Exception as e:
        print(f"✗ Error checking brightness: {e}")
        try:
            speak("Could not check brightness.")
        except:
            pass
        return False

# Alias for backwards compatibility
check_brightness_percentage = check_br_persentage

