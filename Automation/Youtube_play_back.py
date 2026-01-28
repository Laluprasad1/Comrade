import pyautogui
import time

def volume_up():
    """Increase YouTube video volume."""
    try:
        print("YouTube: Increasing volume...")
        pyautogui.press('up')
        time.sleep(0.2)
        return True
    except Exception as e:
        print(f"Volume up error: {e}")
        return False

def volume_down():
    """Decrease YouTube video volume."""
    try:
        print("YouTube: Decreasing volume...")
        pyautogui.press('down')
        time.sleep(0.2)
        return True
    except Exception as e:
        print(f"Volume down error: {e}")
        return False

def seek_forward():
    """Seek forward 5 seconds."""
    try:
        print("YouTube: Seeking forward 5s...")
        pyautogui.press('right')
        time.sleep(0.2)
        return True
    except Exception as e:
        print(f"Seek forward error: {e}")
        return False

def seek_backward():
    """Seek backward 5 seconds."""
    try:
        print("YouTube: Seeking backward 5s...")
        pyautogui.press('left')
        time.sleep(0.2)
        return True
    except Exception as e:
        print(f"Seek backward error: {e}")
        return False

def seek_forward_10s():
    """Seek forward 10 seconds (YouTube shortcut: L)."""
    try:
        print("YouTube: Seeking forward 10s...")
        pyautogui.press('l')
        time.sleep(0.2)
        return True
    except Exception as e:
        print(f"Seek forward 10s error: {e}")
        return False

def seek_backward_10s():
    """Seek backward 10 seconds (YouTube shortcut: J)."""
    try:
        print("YouTube: Seeking backward 10s...")
        pyautogui.press('j')
        time.sleep(0.2)
        return True
    except Exception as e:
        print(f"Seek backward 10s error: {e}")
        return False

def seek_backward_frame():
    """Seek backward one frame (when paused)."""
    try:
        print("YouTube: Seeking backward one frame...")
        pyautogui.press(',')
        time.sleep(0.2)
        return True
    except Exception as e:
        print(f"Seek backward frame error: {e}")
        return False

def seek_forward_frame():
    """Seek forward one frame (when paused)."""
    try:
        print("YouTube: Seeking forward one frame...")
        pyautogui.press('.')
        time.sleep(0.2)
        return True
    except Exception as e:
        print(f"Seek forward frame error: {e}")
        return False

def seek_to_beginning():
    """Seek to beginning of video."""
    try:
        print("YouTube: Seeking to beginning...")
        pyautogui.press('home')
        time.sleep(0.3)
        return True
    except Exception as e:
        print(f"Seek to beginning error: {e}")
        return False

def seek_to_end():
    """Seek to end of video."""
    try:
        print("YouTube: Seeking to end...")
        pyautogui.press('end')
        time.sleep(0.3)
        return True
    except Exception as e:
        print(f"Seek to end error: {e}")
        return False

def seek_to_previous_chapter():
    """Seek to previous chapter/section."""
    try:
        print("YouTube: Seeking to previous chapter...")
        pyautogui.hotkey('ctrl', 'left')
        time.sleep(0.3)
        return True
    except Exception as e:
        print(f"Seek to previous chapter error: {e}")
        return False

def seek_to_next_chapter():
    """Seek to next chapter/section."""
    try:
        print("YouTube: Seeking to next chapter...")
        pyautogui.hotkey('ctrl', 'right')
        time.sleep(0.3)
        return True
    except Exception as e:
        print(f"Seek to next chapter error: {e}")
        return False

def decrease_playback_speed():
    """Decrease video playback speed."""
    try:
        print("YouTube: Decreasing playback speed...")
        pyautogui.hotkey('shift', ',')
        time.sleep(0.3)
        return True
    except Exception as e:
        print(f"Decrease playback speed error: {e}")
        return False

def increase_playback_speed():
    """Increase video playback speed."""
    try:
        print("YouTube: Increasing playback speed...")
        pyautogui.hotkey('shift', '.')
        time.sleep(0.3)
        return True
    except Exception as e:
        print(f"Increase playback speed error: {e}")
        return False

def move_to_next_video():
    """Move to next video in playlist."""
    try:
        print("YouTube: Moving to next video...")
        pyautogui.hotkey('shift', 'n')
        time.sleep(0.5)
        return True
    except Exception as e:
        print(f"Move to next video error: {e}")
        return False

def move_to_previous_video():
    """Move to previous video in playlist."""
    try:
        print("YouTube: Moving to previous video...")
        pyautogui.hotkey('shift', 'p')
        time.sleep(0.5)
        return True
    except Exception as e:
        print(f"Move to previous video error: {e}")
        return False

def perform_media_action(text):
    """Perform YouTube media control action based on text command.
    
    Args:
        text (str): Voice command text (English or Hindi)
    
    Returns:
        bool: True if action executed successfully, False otherwise
    """
    try:
        if not text:
            return False
        
        text = text.lower().strip()
        
        # Volume controls
        if "volume up" in text or "volume badhao" in text or "increase volume" in text:
            return volume_up()
        elif "volume down" in text or "volume ghatao" in text or "decrease volume" in text:
            return volume_down()
        
        # Seeking controls
        elif "seek forward 10" in text or "10 second aage" in text or "forward 10" in text:
            return seek_forward_10s()
        elif "seek backward 10" in text or "10 second peeche" in text or "backward 10" in text:
            return seek_backward_10s()
        elif "seek forward" in text or "aage badhao" in text or "forward 5" in text:
            return seek_forward()
        elif "seek backward" in text or "peeche karo" in text or "backward 5" in text:
            return seek_backward()
        elif "backward frame" in text or "frame peeche" in text:
            return seek_backward_frame()
        elif "forward frame" in text or "frame aage" in text:
            return seek_forward_frame()
        elif "beginning" in text or "start" in text or "shuruat" in text:
            return seek_to_beginning()
        elif "end" in text or "ant par" in text:
            return seek_to_end()
        
        # Chapter navigation
        elif "previous chapter" in text or "pichla chapter" in text:
            return seek_to_previous_chapter()
        elif "next chapter" in text or "agla chapter" in text:
            return seek_to_next_chapter()
        
        # Playback speed
        elif "decrease speed" in text or "slow" in text or "speed kam" in text:
            return decrease_playback_speed()
        elif "increase speed" in text or "fast" in text or "speed badhao" in text:
            return increase_playback_speed()
        
        # Video navigation
        elif "next video" in text or "agla video" in text:
            return move_to_next_video()
        elif "previous video" in text or "pichla video" in text:
            return move_to_previous_video()
        
        # No matching action
        print(f"YouTube control: No action found for '{text}'")
        return False
        
    except Exception as e:
        print(f"Media action error: {e}")
        return False

