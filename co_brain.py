from Automation.Automation_Brain import Auto_main_brain,clear_file,search_google
from SpeechRecognition import listen as listen_module
from SpeechRecognition.listen import listen
from TextToSpeech.Fast_DF_TTS import speak
import threading
import time
from Data.DLG_Data import online_dlg,offline_dlg
import random
from Automation.Battery import battery_Alert
from Time_Operations.brain import input_manage,input_manage_Alam
from Brain.brain import Main_Brain
from Features.create_file import create_file
from Vision.Vbrain import *
from Vision.MVbrain import *
from Weather_Check.check_weather import get_weather_by_address
from Whatsapp_automation.wa import send_msg_wa
from Automation.Play_Music_YT import play_music_on_youtube
from TextToImage.gen_image import generate_image
from Features.mike_health import mike_health
from Features.speaker_health import speaker_health_test
from Features.br_persentage import check_br_persentage
from Features.set_br import set_brightness_windows
from Features.set_get_volume import *
from Features.check_running_app import *

numbers = ["1:","2:","3:","4:","5:","6:","7:","8:","9:"]
spl_numbers = ["11:","12:"]

ran_online_dlg = random.choice(online_dlg)
ran_offline_dlg = random.choice(offline_dlg)

# ===== PAUSE/RESUME FUNCTIONALITY =====
jarvis_paused = False
pause_lock = threading.Lock()

# ===== ESC KEY PAUSE STATE (from jarvis.py) =====
def get_esc_pause_state():
    """Get ESC key pause state from jarvis module."""
    try:
        import jarvis as jarvis_module
        return jarvis_module.esc_pause_state
    except:
        return False

def set_listen_paused(state):
    """Set the pause state for listening"""
    listen_module.listen_paused = state

# ===== GREETING RESPONSES (EXPANDED) =====
GREETINGS = {
    # Simple greetings
    "hello": ["Hello! How can I help?", "Hi there!", "Hello! What can I do for you?", "Hey! Ready to assist!"],
    "hi": ["Hi! I'm ready to help!", "Hi there!", "Hey! What's up?", "Hi! What can I do?"],
    "hey": ["Hey! How are you?", "Hey there!", "Yes, I'm here!", "Hey! Ready to help!"],
    
    # Time-based greetings
    "good morning": ["Good morning! Hope you have a great day!", "Morning! Ready to assist!", "Good morning!", "Namaste! Starting your day?"],
    "good afternoon": ["Good afternoon! What can I do?", "Afternoon!", "Good afternoon!", "Hope your day is going well!"],
    "good evening": ["Good evening! How can I help?", "Evening!", "Good evening!", "Hope you had a great day!"],
    "good night": ["Good night! Sleep well!", "Night! See you tomorrow!", "Good night!", "Sweet dreams!"],
    
    # Conversational greetings
    "how are you": ["I'm doing great, thank you!", "All systems operational!", "I'm good, thanks for asking!", "Perfect! Ready to help you!"],
    "what's up": ["Not much! Ready to help!", "All good here! What's on your mind?", "Just vibing! What do you need?"],
    "how's it going": ["Going great! How about you?", "All good! What can I do?", "Things are running smoothly!"],
    
    # Polite greetings
    "welcome": ["Thank you! Ready to assist!", "Welcome! How can I help?", "Thanks for having me!"],
    "thanks": ["You're welcome! Need anything else?", "Happy to help! What else?", "Anytime! What's next?"],
    "thank you": ["You're welcome! Anything else?", "My pleasure! What else can I do?", "Happy to help!"],
}


def get_greeting_response(text):
    """Check if input is a greeting and return response.
    
    Args:
        text (str): User input
    
    Returns:
        str or None: Greeting response if matched, None otherwise
    """
    text_lower = text.lower().strip()
    
    # Remove "jarvis" suffix for greeting matching
    text_cleaned = text_lower.replace("jarvis", "").strip()
    
    # Check for greeting keywords (order matters - check longer phrases first)
    for greeting_keyword in ["good morning", "good afternoon", "good evening", "good night", "how are you", "hello", "hey", "hi"]:
        if greeting_keyword in text_cleaned:
            import random
            responses = GREETINGS.get(greeting_keyword, [])
            if responses:
                response = random.choice(responses)
                print(f"✓ Detected greeting: '{greeting_keyword}'")
                return response
    
    return None


def check_inputs():
    output_text = ""
    global jarvis_paused
    
    while True:
        try:
            with open("input.txt","r") as file:
                input_text = file.read().lower() 
            if input_text != output_text and input_text.strip():
                output_text = input_text
                # Clear file IMMEDIATELY to prevent double processing
                clear_file()
                
                # Check ESC key pause state first
                if get_esc_pause_state():
                    continue
                
                # Check for wait/resume commands first
                if "jarvis wait" in output_text:
                    with pause_lock:
                        jarvis_paused = True
                    # Stop listening completely
                    set_listen_paused(True)
                    speak("Jarvis waiting. Say jarvis resume to continue.")
                    continue
                
                elif "jarvis resume" in output_text:
                    with pause_lock:
                        jarvis_paused = False
                    # Resume listening
                    set_listen_paused(False)
                    speak("Jarvis resumed. I'm ready to help.")
                    continue
                
                # Skip command processing if paused
                if jarvis_paused:
                    continue
                
                # ===== CHECK FOR GREETINGS FIRST =====
                greeting_response = get_greeting_response(output_text)
                if greeting_response:
                    try:
                        speak(greeting_response)
                        print(f"✓ Greeting: {greeting_response}")
                    except Exception as e:
                        print(f"Greeting error: {e}")
                    continue
                
                # Wrap command processing in try-except
                try:
                    process_single_command(output_text)
                except Exception as e:
                    print(f"Command processing error: {e}")
                    try:
                        speak("Sorry, I encountered an error. Please try again.")
                    except:
                        pass
        except Exception as e:
            print(f"Input reading error: {e}")
        
        # Small delay to prevent CPU spinning
        time.sleep(0.1)

def process_single_command(output_text):
    """Process a single command with comprehensive error handling.
    
    AVAILABLE COMMANDS:
    ===================
    TIME & ALARMS:
      - "tell me 2:30 pm" → Speak the time
      - "set alarm 5:00 am" → Set alarm
    
    FILE OPERATIONS:
      - "create file filename" → Create a file
      - "create python file test" → Create Python file
    
    VISION:
      - "what do you see" / "what is this" → Analyze camera view
    
    WEATHER:
      - "weather in london" / "check weather in paris" → Get weather
    
    SYSTEM INFO:
      - "what time is it" / "tell me time" → Get current time
      - "what is the date" / "today's date" → Get date
      - "check brightness" → Check screen brightness
      - "set brightness 50" → Set brightness (0-100)
      - "check volume" → Get system volume
      - "set volume 70" → Set volume (0-100)
    
    APPLICATIONS:
      - "check running applications" → List running apps
      - "check microphone" → Test mic health
      - "check speaker" → Test speaker
    
    COMMUNICATION:
      - "send message on whatsapp" → Send WhatsApp message
    
    MEDIA:
      - "play song name" / "play music name" → Play on YouTube
      - "search google for keyword" → Google search
    
    IMAGE GENERATION:
      - "generate image cat" / "create image sunset" → AI image generation
    
    BROWSER:
      - "new tab" / "open tab" → Open browser tab
      - "close tab" / "close tab 2" → Close tab (specific or current)
      - "refresh" / "reload" → Refresh page
      - "zoom in" / "zoom out" → Adjust zoom
      - "find on page" → Find text
      - "history" / "bookmarks" → Browser features
    
    SYSTEM CONTROL:
      - "jarvis wait" → Pause Jarvis listening
      - "jarvis resume" → Resume Jarvis listening
    """
    try:
        if not output_text or output_text.strip() == "":
            return
        
        # Skip if this looks like a greeting (shouldn't reach here but safety check)
        greeting_check = get_greeting_response(output_text)
        if greeting_check:
            print(f"[DEBUG] Greeting matched in process_single_command (should have been caught earlier)")
            return
            
        if output_text.startswith("tell me"):
            output_text = output_text.replace(" p.m.","PM")
            output_text = output_text.replace(" a.m.","AM")
            if "11:" in output_text or "12:" in output_text:
                input_manage(output_text)
            else:
                for number in numbers:
                    if number in output_text:
                        output_text = output_text.replace(number,f"0{number}")
                        input_manage(output_text)
                        break
                    
        elif output_text.startswith("set alarm"):
            output_text = output_text.replace(" p.m.","PM")
            output_text = output_text.replace(" a.m.","AM")
            if "11:" in output_text or "12:" in output_text:
                input_manage_Alam(output_text)
            else:
                for number in numbers:
                    if number in output_text:
                        output_text = output_text.replace(number,f"0{number}")
                        input_manage_Alam(output_text)
                        break

        elif "jarvis" in output_text:
            try:
                f = open('log.txt','a')
                f.write('\n'+'You : '+ output_text)
                response = Main_Brain(output_text)
                f.write('\n'+'jarvis : '+ response)
                f.close()
                speak(response)
            except Exception as e:
                print(f"Jarvis response error: {e}")
                try:
                    speak("Sorry, I had trouble understanding that.")
                except:
                    pass

        elif output_text.startswith("create"):
            try:
                if "file" in output_text:
                    create_file(output_text)
            except Exception as e:
                print(f"File creation error: {e}")
                try:
                    speak("Could not create file.")
                except:
                    pass

        elif "what" in output_text and ("see" in output_text or "this" in output_text):
            try:
                speak("Let me take a look...")
                # Use the refactored analyze_laptop_camera function
                from Vision.Vbrain import analyze_laptop_camera
                result = analyze_laptop_camera(prompt="What do you see in this image?")
                
                if result and not result.startswith("Failed") and not result.startswith("Error"):
                    speak(result)
                else:
                    speak("I couldn't capture or analyze the image. Please check your camera.")
            except Exception as e:
                print(f"Vision error: {e}")
                try:
                    speak("Vision feature is currently unavailable.")
                except:
                    pass

        elif "weather" in output_text or "whether" in output_text:
            try:
                text = output_text.lower()
                for phrase in ["check weather in", "weather in", "whether in", "weather like in", "weather at"]:
                    text = text.replace(phrase, "")
                text = text.replace("check", "").replace("what is the", "").replace("what's the", "").strip()
                if text:
                    ans = get_weather_by_address(text)
                    speak(ans)
                else:
                    speak("Please specify a location for the weather check")
            except Exception as e:
                print(f"Weather error: {e}")
                try:
                    speak("Could not retrieve weather information.")
                except:
                    pass

        elif "time" in output_text and ("what" in output_text or "tell" in output_text or "current" in output_text):
            try:
                from datetime import datetime
                now = datetime.now()
                current_time = now.strftime("%I:%M %p")
                speak(f"The current time is {current_time}")
            except Exception as e:
                print(f"Time error: {e}")

        elif "date" in output_text and ("what" in output_text or "tell" in output_text or "today" in output_text):
            try:
                from datetime import datetime
                now = datetime.now()
                current_date = now.strftime("%B %d, %Y")
                speak(f"Today is {current_date}")
            except Exception as e:
                print(f"Date error: {e}")

        elif "send message on whatsapp" in output_text or "send a message on whatsapp" in output_text or "send whatsapp" in output_text:
            try:
                send_msg_wa()
            except Exception as e:
                print(f"WhatsApp error: {e}")
                try:
                    speak("WhatsApp feature unavailable.")
                except:
                    pass

        elif "generate image" in output_text or "create image" in output_text:
            try:
                text = output_text.replace("generate image", "").replace("create image", "").replace("of", "", 1).strip()
                if text and len(text) > 3:
                    speak("Generating your image. This may take a moment...")
                    result = generate_image(text)
                    if result:
                        speak("Image generated successfully!")
                    else:
                        speak("Image generation failed. Please try again.")
                else:
                    speak("Please describe what image you want me to generate.")
            except Exception as e:
                print(f"Image generation error: {e}")
                try:
                    speak("Could not generate image.")
                except:
                    pass

        elif "check mike" in output_text or "check microphone" in output_text:
            try:
                speak("Testing microphone...")
                mike_health()
            except Exception as e:
                print(f"Microphone check error: {e}")
                try:
                    speak("Microphone check failed.")
                except:
                    pass

        elif "check speaker" in output_text:
            try:
                speak("Testing speaker...")
                speaker_health_test()
            except Exception as e:
                print(f"Speaker check error: {e}")

        elif "check brightness" in output_text:
            try:
                check_br_persentage()
            except Exception as e:
                print(f"Brightness check error: {e}")

        elif "set brightness" in output_text:
            try:
                set_val = output_text.replace("set brightness percentage","").replace("set brightness","").strip()
                if set_val.isdigit():
                    set_brightness_windows(int(set_val))
                else:
                    speak("Please specify a brightness value between 0 and 100")
            except Exception as e:
                print(f"Brightness set error: {e}")
                try:
                    speak("Could not set brightness.")
                except:
                    pass

        elif "check volume" in output_text:
            try:
                get_volume_windows()
            except Exception as e:
                print(f"Volume check error: {e}")
            
        elif "set volume" in output_text:
            try:
                set_val = output_text.replace("set volume level","").replace("set volume","").replace("%","").strip()
                if set_val.isdigit():
                    set_volume_windows(int(set_val))
                else:
                    speak("Please specify a volume value between 0 and 100")
            except Exception as e:
                print(f"Volume set error: {e}")
                try:
                    speak("Could not set volume.")
                except:
                    pass

        elif "check running" in output_text or "check application" in output_text:
            try:
                check_running_app()
            except Exception as e:
                print(f"App check error: {e}")

        elif "play" in output_text and ("song" in output_text or "music" in output_text):
            try:
                # Extract song name
                text = output_text
                for word in ["play", "song", "music", "on youtube", "youtube", "the"]:
                    text = text.replace(word, "")
                text = text.strip()
                
                if text and len(text) > 1:
                    speak(f"Playing {text}")
                    success = play_music_on_youtube(text)
                    if not success:
                        speak("Could not play the song. Please try again.")
                else:
                    speak("What song would you like to play?")
            except Exception as e:
                print(f"Music playback error: {e}")
                try:
                    speak("Could not play music.")
                except:
                    pass

        elif "search" in output_text and "google" in output_text:
            try:
                # Extract search query
                text = output_text
                for phrase in ["search google for", "search in google", "google search", "search google", "google"]:
                    text = text.replace(phrase, "").strip()
                
                text = text.strip()
                if text and len(text) > 2:
                    speak(f"Searching Google for {text}")
                    print(f"[DEBUG] Searching: {text}")
                    search_google(text)
                else:
                    speak("What would you like to search for?")
            except Exception as e:
                print(f"✗ Google search error: {e}")
                try:
                    speak("Google search failed. Please try again.")
                except:
                    pass

        else:
            # Default: use LLM for general queries
            try:
                response = Auto_main_brain(output_text)
                # Silently skip if no response (don't annoy user with repeated messages)
            except Exception as e:
                print(f"LLM error: {e}")
                
    except Exception as e:
        print(f"Unexpected error in command processing: {e}")

def Jarvis():
    clear_file()
    t1 = threading.Thread(target=listen)
    t2 = threading.Thread(target=check_inputs)
    t1.start()
    t2.start()
    t1.join()
    t2.join()