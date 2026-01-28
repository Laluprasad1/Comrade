import psutil
from TextToSpeech.Fast_DF_TTS import speak

# Common user-facing applications to recognize
USER_APPS = {
    'chrome.exe', 'firefox.exe', 'msedge.exe', 'iexplore.exe',  # Browsers
    'notepad.exe', 'notepad++.exe', 'code.exe', 'sublime_text.exe',  # Editors
    'spotify.exe', 'vlc.exe', 'mediaplayerclassic.exe',  # Media
    'discord.exe', 'slack.exe', 'telegram.exe', 'whatsapp.exe',  # Chat
    'explorer.exe',  # File explorer
    'calculator.exe', 'cmd.exe', 'powershell.exe',  # System
    'steam.exe', 'epic.exe',  # Gaming
    'zoom.exe', 'teams.exe', 'skype.exe',  # Communication
    'word.exe', 'excel.exe', 'powerpnt.exe',  # Office
    'python.exe', 'java.exe', 'node.exe',  # Development
}

def get_running_apps_windows(user_only=True):
    """Get list of running processes on Windows."""
    try:
        processes = set()
        
        # Collect all running processes
        for proc in psutil.process_iter(['name']):
            try:
                process_name = proc.info['name'].lower()
                processes.add(process_name)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        
        # Filter to user-facing apps if requested
        if user_only:
            user_processes = {p for p in processes if p in USER_APPS}
            if user_processes:
                print(f"✓ Found {len(user_processes)} user applications")
                return sorted(list(user_processes))
            else:
                print("⚠ No recognized user applications found, showing all")
                return sorted(list(processes))
        
        print(f"✓ Found {len(processes)} total running processes")
        return sorted(list(processes))
        
    except Exception as e:
        print(f"✗ Error getting running applications: {e}")
        return None

def check_running_app(show_count=10):
    """Check and report currently running applications."""
    try:
        running_apps = get_running_apps_windows(user_only=True)
        
        if running_apps is None:
            try:
                speak("Could not retrieve running applications.")
            except:
                pass
            return False
        
        if not running_apps:
            try:
                speak("No running applications found.")
            except:
                pass
            print("✗ No running applications detected")
            return False
        
        # Limit output to top N apps
        limited_apps = running_apps[:show_count]
        app_count = len(running_apps)
        
        # Display to console
        print(f"\n📊 Currently Running Applications ({app_count} total):")
        print("-" * 50)
        for i, app in enumerate(limited_apps, 1):
            # Clean up filename for display
            app_display = app.replace('.exe', '').replace('_', ' ').title()
            print(f"  {i}. {app_display}")
        
        if app_count > show_count:
            print(f"  ... and {app_count - show_count} more")
        print("-" * 50)
        
        # Speak summary to user
        if app_count == 1:
            speak(f"You have {app_count} application running: {limited_apps[0]}")
        else:
            apps_str = ", ".join([a.replace('.exe', '') for a in limited_apps[:3]])
            if app_count > 3:
                speak(f"You have {app_count} applications running. Top ones include: {apps_str} and more")
            else:
                speak(f"You have {app_count} applications running: {apps_str}")
        
        print(f"✓ Reported {min(show_count, app_count)} applications")
        return True
        
    except Exception as e:
        print(f"✗ Error checking running applications: {e}")
        try:
            speak("Could not check running applications.")
        except:
            pass
        return False

def get_app_count():
    """Get total count of running applications."""
    try:
        apps = get_running_apps_windows(user_only=False)
        if apps is None:
            return 0
        return len(apps)
    except:
        return 0


