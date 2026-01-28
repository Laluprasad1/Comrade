from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from TextToSpeech.Fast_DF_TTS import speak

def get_volume_interface():
    """Helper function to get volume interface with error handling."""
    try:
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        volume = cast(interface, POINTER(IAudioEndpointVolume))
        return volume
    except Exception as e:
        print(f"Error accessing audio device: {e}")
        try:
            speak("Could not access audio device.")
        except:
            pass
        return None

# Function to get current volume
def get_volume_windows():
    """Get and announce current system volume."""
    try:
        volume = get_volume_interface()
        if volume is None:
            return False
        
        current_volume = volume.GetMasterVolumeLevelScalar() * 100
        volume_level = int(round(current_volume, 2))
        speak(f"The device is running on {volume_level} percent volume level")
        print(f"✓ Current volume: {volume_level}%")
        return True
    except Exception as e:
        print(f"✗ Error getting volume: {e}")
        try:
            speak("Could not get volume information.")
        except:
            pass
        return False

# Function to set the system volume
def set_volume_windows(percentage):
    """Set system volume with validation."""
    try:
        # Validate input
        if not isinstance(percentage, (int, float)):
            try:
                percentage = int(percentage)
            except ValueError:
                speak("Please specify a valid volume percentage between 0 and 100")
                return False
        
        # Clamp percentage to 0-100 range
        if percentage < 0:
            percentage = 0
            speak("Volume cannot be negative. Setting to 0 percent")
        elif percentage > 100:
            percentage = 100
            speak("Volume cannot exceed 100 percent. Setting to 100 percent")
        
        volume = get_volume_interface()
        if volume is None:
            return False
        
        # Convert percentage to scalar value (0.0 to 1.0)
        volume.SetMasterVolumeLevelScalar(percentage / 100, None)
        speak(f"Volume set to {int(percentage)} percent")
        print(f"✓ Volume set to {int(percentage)}%")
        return True
    except Exception as e:
        print(f"✗ Error setting volume: {e}")
        try:
            speak("Could not set volume. Please try again.")
        except:
            pass
        return False

