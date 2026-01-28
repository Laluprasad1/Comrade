# pip install psutil
import psutil
import time
from TextToSpeech.Fast_DF_TTS import speak
from Alert import Alert

def get_battery_info():
    """Safely get battery information."""
    try:
        battery = psutil.sensors_battery()
        if battery is None:
            return None
        return battery
    except Exception as e:
        print(f"Battery info error: {e}")
        return None

def battery_Alert():
    """Monitor battery percentage and alert when low or fully charged."""
    last_alert_percentage = -1  # Track last alert to avoid spam
    
    while True:
        try:
            battery = get_battery_info()
            if battery is None:
                time.sleep(5)
                continue
            
            percentage = int(battery.percent)
            
            # Only alert when percentage changes significantly (at thresholds)
            if percentage == 100 and last_alert_percentage != 100:
                Alert("100% charged")
                speak("Battery is fully charged. Please unplug the charger.")
                last_alert_percentage = 100
                
            elif percentage <= 5 and last_alert_percentage > 5:
                Alert("Critical battery")
                speak("Critical battery level. Please charge immediately.")
                last_alert_percentage = 5
                
            elif percentage <= 10 and last_alert_percentage > 10:
                Alert("Battery very low")
                speak("Battery is very low. Please charge soon.")
                last_alert_percentage = 10
                
            elif percentage <= 20 and last_alert_percentage > 20:
                Alert("Battery low")
                speak("Battery is low. Please consider charging.")
                last_alert_percentage = 20
            
            # Reset alert when battery improves
            if percentage > last_alert_percentage + 10:
                last_alert_percentage = -1
                
        except Exception as e:
            print(f"Battery alert error: {e}")
        
        time.sleep(10)

def check_plug():
    """Monitor charging status changes."""
    print("_____started___")
    try:
        battery = get_battery_info()
        if battery is None:
            print("Battery monitoring unavailable")
            return
        
        previous_state = battery.power_plugged
    except Exception as e:
        print(f"Initial battery check error: {e}")
        return
    
    while True:
        try:
            battery = get_battery_info()
            if battery is None:
                time.sleep(5)
                continue
            
            if battery.power_plugged != previous_state:
                if battery.power_plugged:
                    Alert("Charging started")
                    speak("Charging started")
                else:
                    Alert("Charging stopped")
                    speak("Charging stopped")
                
                previous_state = battery.power_plugged
            
            time.sleep(5)
            
        except Exception as e:
            print(f"Plug check error: {e}")
            time.sleep(5)

def check_percentage():
    """Report current battery percentage."""
    try:
        battery = get_battery_info()
        if battery is None:
            speak("Could not retrieve battery information.")
            return
        
        percent = int(battery.percent)
        plugged = "charging" if battery.power_plugged else "unplugged"
        
        Alert(f"Battery: {percent}%")
        speak(f"Battery is at {percent} percent and {plugged}")
        
    except Exception as e:
        print(f"Check percentage error: {e}")
        try:
            speak("Could not check battery percentage.")
        except:
            pass
    

