import pyautogui
import time

def scroll_up(amount=5):
    """Scroll up using Page Up or arrow keys."""
    try:
        # Use Page Up for larger scrolls (more reliable)
        for _ in range(amount):
            pyautogui.press('pageup')
            time.sleep(0.2)
        return True
    except Exception as e:
        print(f"Scroll up error: {e}")
        return False

def scroll_down(amount=5):
    """Scroll down using Page Down or arrow keys."""
    try:
        # Use Page Down for larger scrolls (more reliable)
        for _ in range(amount):
            pyautogui.press('pagedown')
            time.sleep(0.2)
        return True
    except Exception as e:
        print(f"Scroll down error: {e}")
        return False

def scroll_to_top():
    """Scroll to the top of the page."""
    try:
        pyautogui.press('home')
        time.sleep(0.5)
        return True
    except Exception as e:
        print(f"Scroll to top error: {e}")
        return False

def scroll_to_bottom():
    """Scroll to the bottom of the page."""
    try:
        pyautogui.press('end')
        time.sleep(0.5)
        return True
    except Exception as e:
        print(f"Scroll to bottom error: {e}")
        return False

def perform_scroll_action(text):
    """Perform scroll actions based on voice commands."""
    try:
        text = text.lower()
        
        # Scroll up
        if "scroll up" in text or "upar" in text or "up" in text:
            scroll_up()
            return True
        
        # Scroll down
        elif "scroll down" in text or "neeche" in text or "down" in text:
            scroll_down()
            return True
        
        # Scroll to top
        elif "scroll to top" in text or "shuruat" in text or "top" in text or "beginning" in text:
            scroll_to_top()
            return True
        
        # Scroll to bottom
        elif "scroll to bottom" in text or "ant" in text or "end" in text or "bottom" in text:
            scroll_to_bottom()
            return True
        
        # No match
        return False
        
    except Exception as e:
        print(f"Scroll action error: {e}")
        return False

