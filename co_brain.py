from Automation.Automation_Brain import Auto_main_brain,clear_file
from NetHyTechSTT.listen import listen
from TextToSpeech.Fast_DF_TTS import speak
import threading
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

def check_inputs():
    output_text = ""
    while True:
        try:
            with open("input.txt","r") as file:
                input_text = file.read().lower() 
            if input_text != output_text:
                output_text = input_text
                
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
            continue

def process_single_command(output_text):
    """Process a single command with comprehensive error handling."""
    try:
        if not output_text or output_text.strip() == "":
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
            clear_file()
                    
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
            clear_file()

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
            finally:
                clear_file()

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
            finally:
                clear_file()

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
            finally:
                clear_file()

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
            finally:
                clear_file()

        elif "time" in output_text and ("what" in output_text or "tell" in output_text or "current" in output_text):
            try:
                from datetime import datetime
                now = datetime.now()
                current_time = now.strftime("%I:%M %p")
                speak(f"The current time is {current_time}")
            except Exception as e:
                print(f"Time error: {e}")
            finally:
                clear_file()

        elif "date" in output_text and ("what" in output_text or "tell" in output_text or "today" in output_text):
            try:
                from datetime import datetime
                now = datetime.now()
                current_date = now.strftime("%B %d, %Y")
                speak(f"Today is {current_date}")
            except Exception as e:
                print(f"Date error: {e}")
            finally:
                clear_file()

        elif "send message on whatsapp" in output_text or "send a message on whatsapp" in output_text or "send whatsapp" in output_text:
            try:
                send_msg_wa()
            except Exception as e:
                print(f"WhatsApp error: {e}")
                try:
                    speak("WhatsApp feature unavailable.")
                except:
                    pass
            finally:
                clear_file()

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
            finally:
                clear_file()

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
            finally:
                clear_file()

        elif "check speaker" in output_text:
            try:
                speak("Testing speaker...")
                speaker_health_test()
            except Exception as e:
                print(f"Speaker check error: {e}")
            finally:
                clear_file()

        elif "check brightness" in output_text:
            try:
                check_br_persentage()
            except Exception as e:
                print(f"Brightness check error: {e}")
            finally:
                clear_file()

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
            finally:
                clear_file()

        elif "check volume" in output_text:
            try:
                get_volume_windows()
            except Exception as e:
                print(f"Volume check error: {e}")
            finally:
                clear_file()
            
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
            finally:
                clear_file()

        elif "check running" in output_text or "check application" in output_text:
            try:
                check_running_app()
            except Exception as e:
                print(f"App check error: {e}")
            finally:
                clear_file()
# Extract song name
                text = output_text
                for word in ["play", "song", "music", "on youtube", "youtube", "the"]:
                    text = text.replace(word, "")
                text = text.strip()
                
                if text and len(text) > 1:
                    speak(f"Playing {text}")
                    success = play_music_on_youtube(text)
                    if not success:
                        speak("Could not play the song. Please try again."ay", "").replace("song", "").replace("music", "").replace("on youtube", "").replace("a", "", 1).strip()
                if text:
                    speak(f"Playing {text} on YouTube")
                    play_music_on_youtube(text)
                else:
                    speak("What song would you like to play?")
            except Exception as e:
                print(f"Music playback error: {e}")
                try:
                    speak("Could not play music.")
                except:
                    pass
            finally:
                clear_file()

        else:
            # Default: use LLM for general queries
            try:
                Auto_main_brain(output_text)
            except Exception as e:
                print(f"LLM error: {e}")
                try:
                    speak("I could not process that command.")
                except:
                    pass
            finally:
                clear_file()
                
    except Exception as e:
        print(f"Unexpected error in command processing: {e}")
        clear_file()
                
                

def Jarvis():
    clear_file()
    t1 = threading.Thread(target=listen)
    t2 = threading.Thread(target=check_inputs)
    t1.start()
    t2.start()
    t1.join()
    t2.join()