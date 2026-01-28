import threading
from internet_check import is_Online
from Alert import Alert
from Data.DLG_Data import online_dlg,offline_dlg
import random
from co_brain import Jarvis
from TextToSpeech.Fast_DF_TTS import speak
from Automation.Battery  import check_plug
from Time_Operations.throw_alert import check_schedule,check_Alam
from os import getcwd
import os
from datetime import datetime

Alam_path = f"{getcwd()}\\Alam_data.txt"
file_path = f'{getcwd()}\\schedule.txt'
gif_path = f'{getcwd()}\\cbe227_fb70e39e9dd94e30bbe30c48b2367dd8~mv2.gif'

ran_online_dlg = random.choice(online_dlg)
ran_offline_dlg = random.choice(offline_dlg)

# ===== ESC KEY PAUSE/RESUME FUNCTIONALITY =====
esc_pause_state = False
esc_lock = threading.Lock()

# ===== STARTUP GREETINGS =====
STARTUP_GREETINGS = {
    "morning": [
        "Good morning! I'm JARVIS, your personal assistant. Ready to start your day!",
        "Good morning! I hope you have a wonderful day ahead. How can I assist you?",
        "Rise and shine! JARVIS here, ready to help you.",
    ],
    "afternoon": [
        "Good afternoon! I'm JARVIS, ready to help you with anything you need.",
        "Afternoon! I hope your day is going great. What can I do for you?",
        "Good afternoon! JARVIS at your service. Let's accomplish great things!",
    ],
    "evening": [
        "Good evening! I'm JARVIS. Let's wrap up the day productively.",
        "Evening! I hope you had a productive day. How can I assist you?",
        "Good evening! JARVIS here. Ready to help you relax or finish tasks.",
    ],
    "night": [
        "Good night! I'm JARVIS. Need help with anything before you rest?",
        "It's getting late! I'm JARVIS. How can I help you?",
        "Night time! JARVIS here. What do you need assistance with?",
    ],
}

def get_time_period():
    """Get current time period (morning, afternoon, evening, night)."""
    hour = datetime.now().hour
    if 5 <= hour < 12:
        return "morning"
    elif 12 <= hour < 17:
        return "afternoon"
    elif 17 <= hour < 21:
        return "evening"
    else:
        return "night"

def get_startup_greeting():
    """Get a time-appropriate startup greeting."""
    time_period = get_time_period()
    greetings = STARTUP_GREETINGS.get(time_period, STARTUP_GREETINGS["afternoon"])
    return random.choice(greetings)


def listen_for_esc_key():
    """Listen for ESC key press to toggle pause/resume.
    
    ESC Press 1: Pauses Jarvis (stops listening and processing)
    ESC Press 2: Resumes Jarvis (starts listening and processing)
    """
    global esc_pause_state
    
    try:
        from pynput import keyboard
        
        def on_press(key):
            global esc_pause_state
            try:
                # Check if ESC key is pressed
                if key == keyboard.Key.esc:
                    with esc_lock:
                        esc_pause_state = not esc_pause_state  # Toggle state
                        
                        if esc_pause_state:
                            # Paused
                            print("\n⏸ [ESC] JARVIS PAUSED - Listening disabled")
                            print("   Press ESC again to resume\n")
                            try:
                                speak("JARVIS paused. Press escape again to resume.")
                            except:
                                pass
                        else:
                            # Resumed
                            print("\n▶ [ESC] JARVIS RESUMED - Listening enabled")
                            print("   Ready to hear commands\n")
                            try:
                                speak("JARVIS resumed. Ready to assist.")
                            except:
                                pass
            except AttributeError:
                pass  # Handle special keys
        
        # Start listening for key press
        with keyboard.Listener(on_press=on_press) as listener:
            listener.join()
            
    except ImportError:
        print("⚠ pynput not installed. ESC key functionality disabled.")
        print("  Install with: pip install pynput")
    except Exception as e:
        print(f"⚠ ESC key listener error: {e}")



def show_startup_gif():
    """Display startup GIF animation in centered window without background."""
    try:
        import tkinter as tk
        from PIL import Image, ImageTk
        
        if not os.path.isfile(gif_path):
            return
        
        # Create window
        root = tk.Tk()
        root.overrideredirect(True)  # Remove window borders
        root.attributes('-topmost', True)  # Keep on top
        root.configure(bg='black')
        
        # Load GIF
        gif = Image.open(gif_path)
        frames = []
        
        try:
            while True:
                frames.append(ImageTk.PhotoImage(gif.copy()))
                gif.seek(len(frames))
        except EOFError:
            pass
        
        # Create label
        label = tk.Label(root, bg='black')
        label.pack()
        
        # Center window
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        gif_width = frames[0].width()
        gif_height = frames[0].height()
        x = (screen_width - gif_width) // 2
        y = (screen_height - gif_height) // 2
        root.geometry(f'{gif_width}x{gif_height}+{x}+{y}')
        
        # Animate GIF
        frame_index = [0]
        def update_frame():
            label.config(image=frames[frame_index[0]])
            frame_index[0] = (frame_index[0] + 1) % len(frames)
            root.after(50, update_frame)
        
        # Close after 3 seconds
        root.after(3000, root.destroy)
        
        print("\n" + "="*60)
        print("J.A.R.V.I.S - Initializing...")
        print("="*60 + "\n")
        
        update_frame()
        root.mainloop()
        
    except Exception as e:
        pass  # Silently fail if PIL or tkinter not available


def main():
    # Show startup GIF in background
    gif_thread = threading.Thread(target=show_startup_gif, daemon=True)
    gif_thread.start()
    
    # Start ESC key listener in background
    esc_thread = threading.Thread(target=listen_for_esc_key, daemon=True)
    esc_thread.start()
    
    if is_Online():
        # Get startup greeting based on time of day
        startup_greeting = get_startup_greeting()
        
        t1 = threading.Thread(target=speak, args=(startup_greeting,))
        t3 = threading.Thread(target=check_plug)
        t4 = threading.Thread(target=check_schedule, args=(file_path,))
        t5 = threading.Thread(target=Jarvis)
        t6 = threading.Thread(target=check_Alam, args=(Alam_path,))
        t1.start()
        t1.join()  # Wait for greeting to finish
        t3.start()
        t4.start()
        t5.start()
        t6.start()
        t3.join()
        t4.join()
        t5.join()
        t6.join()
    else:
        Alert(ran_offline_dlg)

if __name__ == "__main__":
    main()