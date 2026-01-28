import pyautogui as gui
import subprocess
import time
import os

def open_App(text):
    """Open application by name or path with multiple fallback methods."""
    text = text.replace("open ", "").replace("launch ", "").strip()
    
    if not text:
        return False
    
    # Method 1: Try common application paths (with proper URL handling)
    app_paths = {
        "microsoft edge": ["msedge.exe"],
        "chrome": ["chrome.exe"],
        "google chrome": ["chrome.exe"],
        "firefox": ["firefox.exe"],
        "notepad": ["notepad.exe"],
        "word": ["winword.exe"],
        "excel": ["excel.exe"],
        "powerpoint": ["powerpnt.exe"],
        "calculator": ["calc.exe"],
        "paint": ["mspaint.exe"],
        "youtube": ["chrome.exe", "https://youtube.com"],
        "google": ["chrome.exe", "https://google.com"],
    }
    
    text_lower = text.lower()
    for app_name, app_command in app_paths.items():
        if app_name in text_lower:
            try:
                print(f"✓ Found app: {app_name}")
                print(f"  Executing: {' '.join(app_command)}")
                subprocess.Popen(app_command, shell=False)
                print(f"✓ Launched: {app_name}")
                time.sleep(2)
                return True
            except Exception as e:
                print(f"✗ Failed to launch {app_name}: {e}")
                # Fallback: try with shell=True as string
                try:
                    print(f"  Trying fallback with shell=True...")
                    subprocess.Popen(" ".join(app_command), shell=True)
                    print(f"✓ Launched via fallback: {app_name}")
                    time.sleep(2)
                    return True
                except Exception as e2:
                    print(f"✗ Fallback also failed: {e2}")
    
    # Method 2: Try direct subprocess with shell (for installed apps in PATH)
    try:
        print(f"Trying direct app launch: {text}")
        subprocess.Popen(text, shell=True)
        time.sleep(1)
        return True
    except Exception as e:
        print(f"Direct app launch failed: {e}")
    
    # Method 3: Try Windows search (Win key)
    try:
        print(f"Trying Windows search for: {text}")
        gui.press("win")
        time.sleep(0.3)
        gui.typewrite(text, interval=0.05)
        time.sleep(0.3)
        gui.press("enter")
        time.sleep(1)
        return True
    except Exception as e:
        print(f"Windows search fallback failed: {e}")
    
    print(f"✗ Could not open application: {text}")
    return False