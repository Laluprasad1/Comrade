import wmi
from TextToSpeech.Fast_DF_TTS import speak

def set_brightness_windows(percentage):
    """Set screen brightness on Windows to specified percentage."""
    try:
        # Validate input type
        try:
            brightness_value = int(percentage)
        except (ValueError, TypeError):
            print(f"✗ Invalid brightness value: {percentage}")
            try:
                speak("Please specify a valid brightness percentage between 0 and 100.")
            except:
                pass
            return False
        
        # Validate brightness range
        if brightness_value < 0:
            print("⚠ Brightness value is negative, clamping to 0%")
            brightness_value = 0
            try:
                speak("Brightness cannot be negative. Setting to 0 percent")
            except:
                pass
        elif brightness_value > 100:
            print("⚠ Brightness value exceeds 100, clamping to 100%")
            brightness_value = 100
            try:
                speak("Brightness cannot exceed 100 percent. Setting to 100 percent")
            except:
                pass
        
        # Get WMI interface
        w = wmi.WMI(namespace='wmi')
        brightness_methods = w.WmiMonitorBrightnessMethods()
        
        # Check if any brightness methods available
        if not brightness_methods:
            print("✗ No brightness control methods found")
            print("  Note: This may require running as administrator")
            try:
                speak("Brightness control is not available. Try running as administrator.")
            except:
                pass
            return False
        
        # Set brightness (second parameter 0 = timeout in seconds)
        try:
            brightness_methods[0].WmiSetBrightness(brightness_value, 0)
            speak(f"Brightness set to {brightness_value} percent")
            print(f"✓ Brightness set to {brightness_value}%")
            return True
        except Exception as e:
            print(f"✗ Failed to set brightness: {e}")
            try:
                speak("Could not set brightness. Try running as administrator.")
            except:
                pass
            return False
        
    except PermissionError:
        print("✗ Permission denied: Run with administrator privileges")
        try:
            speak("Permission denied. Please run as administrator to adjust brightness.")
        except:
            pass
        return False
    except AttributeError as e:
        print(f"✗ WMI attribute error: {e}")
        try:
            speak("Brightness control is not available on this system.")
        except:
            pass
        return False
    except Exception as e:
        print(f"✗ Unexpected error setting brightness: {e}")
        try:
            speak("Could not set brightness. Please try again.")
        except:
            pass
        return False
