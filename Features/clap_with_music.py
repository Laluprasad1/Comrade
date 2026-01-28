import os
import sys
import pygame
import random
from pygame import mixer
from pathlib import Path
from TextToSpeech.Fast_DF_TTS import speak

try:
    from Features.clap_d import TapTester, REQUIRED_CLAPS
except ImportError:
    print("⚠ clap_d module not found")
    TapTester = None
    REQUIRED_CLAPS = 3

# Get music folder path - use project DATA folder
PROJECT_ROOT = Path(__file__).parent.parent
DEFAULT_MUSIC_FOLDER = PROJECT_ROOT / "DATA" / "MUSIC"

def get_music_folder():
    """Get music folder path, fallback to desktop if not found."""
    if DEFAULT_MUSIC_FOLDER.exists():
        return str(DEFAULT_MUSIC_FOLDER)
    
    # Fallback to common music locations
    home = Path.home()
    fallback_paths = [
        home / "Music",
        home / "Desktop",
        home / "OneDrive" / "Desktop",
    ]
    
    for path in fallback_paths:
        if path.exists():
            print(f"⚠ Using fallback music folder: {path}")
            return str(path)
    
    return None

def play_random_music(folder_path=None):
    """Play a random music file from specified folder."""
    try:
        # Use default folder if not specified
        if folder_path is None:
            folder_path = get_music_folder()
        
        if folder_path is None:
            print("✗ No music folder found")
            try:
                speak("No music folder found.")
            except:
                pass
            return False
        
        # Check if folder exists
        if not os.path.isdir(folder_path):
            print(f"✗ Music folder not found: {folder_path}")
            try:
                speak(f"Music folder not found at {folder_path}")
            except:
                pass
            return False
        
        # Find music files
        music_files = [
            file for file in os.listdir(folder_path) 
            if file.lower().endswith(('.mp3', '.wav', '.ogg', '.flac', '.wma'))
        ]
        
        if not music_files:
            print(f"✗ No music files found in: {folder_path}")
            try:
                speak("No music files found in the music folder.")
            except:
                pass
            return False
        
        # Select and play random music
        selected_music = random.choice(music_files)
        music_path = os.path.join(folder_path, selected_music)
        
        print(f"✓ Playing: {selected_music}")
        
        try:
            # Initialize pygame mixer if not already done
            if not mixer.get_init():
                pygame.init()
                mixer.init()
            
            # Load and play music
            mixer.music.load(music_path)
            mixer.music.play()
            
            try:
                speak(f"Now playing: {selected_music.replace('.mp3', '').replace('.wav', '')}")
            except:
                pass
            
            # Wait for music to finish
            clock = pygame.time.Clock()
            while mixer.music.get_busy():
                clock.tick(10)
            
            print(f"✓ Finished playing: {selected_music}")
            return True
            
        except Exception as e:
            print(f"✗ Error playing music: {e}")
            try:
                speak("Could not play the music file.")
            except:
                pass
            return False
            
    except Exception as e:
        print(f"✗ Error in play_random_music: {e}")
        try:
            speak("An error occurred while playing music.")
        except:
            pass
        return False
    finally:
        # Cleanup mixer
        try:
            mixer.stop()
        except:
            pass

def clap_to_music(duration=30, max_iterations=5):
    """Listen for claps and play music when threshold reached."""
    try:
        # Check if TapTester is available
        if TapTester is None:
            print("✗ TapTester not available")
            try:
                speak("Clap detection is not available.")
            except:
                pass
            return False
        
        print(f"🎵 Clap Detection Mode - Listen for {REQUIRED_CLAPS} claps (timeout: {duration}s)")
        try:
            speak(f"Clap {REQUIRED_CLAPS} times to play music")
        except:
            pass
        
        iteration = 0
        while iteration < max_iterations:
            iteration += 1
            tt = TapTester()
            clap_count = 0
            
            print(f"🎤 Listening for claps (attempt {iteration}/{max_iterations})...")
            
            clap_timeout = 0
            while clap_timeout < duration:
                try:
                    if tt.listen():
                        clap_count += 2
                        print(f"👏 Clap detected! Count: {clap_count}")
                        
                        if clap_count >= REQUIRED_CLAPS:
                            print(f"✓ Required claps reached ({clap_count})!")
                            success = play_random_music()
                            if success:
                                return True
                            break
                    
                    clap_timeout += 1
                    
                except KeyboardInterrupt:
                    print("⚠ Clap detection stopped by user")
                    try:
                        speak("Clap detection stopped.")
                    except:
                        pass
                    return False
                except Exception as e:
                    print(f"⚠ Error in clap detection: {e}")
                    clap_timeout += 1
            
            if iteration < max_iterations:
                print(f"⏱ Timeout - restarting clap detection...")
        
        print("✗ Max attempts reached")
        return False
        
    except Exception as e:
        print(f"✗ Error in clap_to_music: {e}")
        try:
            speak("Clap detection encountered an error.")
        except:
            pass
        return False
    finally:
        # Cleanup
        try:
            mixer.stop()
            pygame.quit()
        except:
            pass

# Standalone test function
def test_clap_music():
    """Test the clap to music functionality."""
    print("Testing Clap to Music Feature...")
    result = clap_to_music(duration=10, max_iterations=1)
    if result:
        print("✓ Test passed")
    else:
        print("✗ Test failed")
    return result