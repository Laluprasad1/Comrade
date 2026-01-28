import pyautogui
import time

def open_new_tab():
    """Open a new browser tab."""
    try:
        pyautogui.hotkey('ctrl', 't')
        time.sleep(0.5)
        return True
    except Exception as e:
        print(f"Open new tab error: {e}")
        return False

def close_tab():
    """Close current browser tab."""
    try:
        pyautogui.hotkey('ctrl', 'w')
        time.sleep(0.3)
        return True
    except Exception as e:
        print(f"Close tab error: {e}")
        return False

def close_specific_tab(tab_number):
    """Close a specific tab by number using keyboard shortcut.
    
    Args:
        tab_number (int): Tab number to close (1-8)
    
    Returns:
        bool: True if successful
    """
    try:
        if not isinstance(tab_number, int) or tab_number < 1 or tab_number > 8:
            print(f"✗ Invalid tab number. Please use 1-8. Got: {tab_number}")
            return False
        
        # Use Ctrl+1 through Ctrl+8 to switch to that tab, then Ctrl+W to close
        pyautogui.hotkey('ctrl', str(tab_number))
        time.sleep(0.2)
        pyautogui.hotkey('ctrl', 'w')
        time.sleep(0.3)
        print(f"✓ Closed tab {tab_number}")
        return True
    except Exception as e:
        print(f"✗ Error closing tab {tab_number}: {e}")
        return False

def open_browser_menu():
    """Open browser menu."""
    try:
        pyautogui.hotkey('alt', 'f')
        time.sleep(0.5)
        return True
    except Exception as e:
        print(f"Open browser menu error: {e}")
        return False

def zoom_in():
    """Zoom in the page."""
    try:
        pyautogui.hotkey('ctrl', 'plus')
        time.sleep(0.3)
        return True
    except Exception as e:
        print(f"Zoom in error: {e}")
        return False

def zoom_out():
    """Zoom out the page."""
    try:
        pyautogui.hotkey('ctrl', 'minus')
        time.sleep(0.3)
        return True
    except Exception as e:
        print(f"Zoom out error: {e}")
        return False

def reset_zoom():
    """Reset page zoom to default."""
    try:
        pyautogui.hotkey('ctrl', '0')
        time.sleep(0.3)
        return True
    except Exception as e:
        print(f"Reset zoom error: {e}")
        return False

def refresh_page():
    """Refresh current page."""
    try:
        pyautogui.hotkey('ctrl', 'r')
        time.sleep(1)
        return True
    except Exception as e:
        print(f"Refresh page error: {e}")
        return False

def hard_refresh():
    """Hard refresh (clear cache)."""
    try:
        pyautogui.hotkey('ctrl', 'shift', 'r')
        time.sleep(1)
        return True
    except Exception as e:
        print(f"Hard refresh error: {e}")
        return False

def switch_to_next_tab():
    """Switch to next browser tab."""
    try:
        pyautogui.hotkey('ctrl', 'tab')
        time.sleep(0.3)
        return True
    except Exception as e:
        print(f"Next tab error: {e}")
        return False

def switch_to_previous_tab():
    """Switch to previous browser tab."""
    try:
        pyautogui.hotkey('ctrl', 'shift', 'tab')
        time.sleep(0.3)
        return True
    except Exception as e:
        print(f"Previous tab error: {e}")
        return False

def open_history():
    """Open browser history."""
    try:
        pyautogui.hotkey('ctrl', 'h')
        time.sleep(0.5)
        return True
    except Exception as e:
        print(f"Open history error: {e}")
        return False

def open_bookmarks():
    """Open bookmarks."""
    try:
        pyautogui.hotkey('ctrl', 'b')
        time.sleep(0.5)
        return True
    except Exception as e:
        print(f"Open bookmarks error: {e}")
        return False

def go_back():
    """Go back to previous page."""
    try:
        pyautogui.hotkey('alt', 'left')
        time.sleep(0.5)
        return True
    except Exception as e:
        print(f"Go back error: {e}")
        return False

def go_forward():
    """Go forward to next page."""
    try:
        pyautogui.hotkey('alt', 'right')
        time.sleep(0.5)
        return True
    except Exception as e:
        print(f"Go forward error: {e}")
        return False

def open_dev_tools():
    """Open developer tools."""
    try:
        pyautogui.hotkey('ctrl', 'shift', 'i')
        time.sleep(0.5)
        return True
    except Exception as e:
        print(f"Open dev tools error: {e}")
        return False

def toggle_full_screen():
    """Toggle full screen mode."""
    try:
        pyautogui.press('f11')
        time.sleep(0.5)
        return True
    except Exception as e:
        print(f"Toggle full screen error: {e}")
        return False

def open_private_window():
    """Open private/incognito window."""
    try:
        pyautogui.hotkey('ctrl', 'shift', 'n')
        time.sleep(1)
        return True
    except Exception as e:
        print(f"Open private window error: {e}")
        return False

def find_on_page():
    """Open find dialog on page."""
    try:
        pyautogui.hotkey('ctrl', 'f')
        time.sleep(0.3)
        return True
    except Exception as e:
        print(f"Find on page error: {e}")
        return False

def perform_browser_action(text):
    """Perform browser actions based on voice command.
    
    VOICE COMMANDS:
    ===============
    TAB MANAGEMENT:
      - "new tab" / "tab kholo" / "open tab"
      - "close tab" / "tab band karo" / "close this tab"
      - "close tab 1-8" (specific tab number)
      - "close only tab X" / "just close tab X"
      - "next tab" / "switch tab"
      - "previous tab"
    
    PAGE ACTIONS:
      - "refresh" / "reload" / "refresh karo"
      - "hard refresh" / "clear cache"
      - "go back" / "peeche jao" / "back"
      - "go forward" / "aage jao" / "forward"
    
    ZOOM & DISPLAY:
      - "zoom in" / "zoom in karo" / "enlarge"
      - "zoom out" / "zoom out karo" / "shrink"
      - "reset zoom" / "normal zoom"
      - "full screen" / "fullscreen"
    
    BROWSER TOOLS:
      - "dev tool" / "developer tool" / "inspect"
      - "find" / "search on page" / "find on page"
      - "history" / "history kholo"
      - "bookmark" / "bookmarks kholo"
      - "private" / "incognito" / "private window kholo"
      - "browser menu" / "menu kholo"
    """
    try:
        text = text.lower()
        
        # ===== TAB MANAGEMENT =====
        # New tab
        if "new tab" in text or "tab kholo" in text or "open tab" in text:
            open_new_tab()
            return True
        
        # Close specific tab (by number)
        elif "close tab" in text or "tab band karo" in text or "close this tab" in text:
            # Check if a number is specified
            import re
            numbers = re.findall(r'\b([1-8])\b', text)
            if numbers:
                tab_num = int(numbers[0])
                close_specific_tab(tab_num)
            else:
                # Close current tab if no number specified
                close_tab()
            return True
        
        # Close only specific tab (e.g., "close only tab 3")
        elif "close only" in text or "just close" in text or "close just" in text:
            import re
            numbers = re.findall(r'\b([1-8])\b', text)
            if numbers:
                tab_num = int(numbers[0])
                close_specific_tab(tab_num)
                return True
            else:
                print("✗ Please specify which tab to close (1-8)")
                return False
        
        # Next tab
        elif "next tab" in text or "next tab par jao" in text or "switch tab" in text:
            switch_to_next_tab()
            return True
        
        # Previous tab
        elif "previous tab" in text or "previous tab par jao" in text:
            switch_to_previous_tab()
            return True
        
        # ===== PAGE NAVIGATION =====
        # Refresh page
        elif "refresh" in text or "reload" in text or "refresh karo" in text:
            refresh_page()
            return True
        
        # Hard refresh
        elif "hard refresh" in text or "clear cache" in text:
            hard_refresh()
            return True
        
        # Go back
        elif "go back" in text or "peeche jao" in text or "back" in text:
            go_back()
            return True
        
        # Go forward
        elif "go forward" in text or "aage jao" in text or "forward" in text:
            go_forward()
            return True
        
        # ===== ZOOM & DISPLAY =====
        # Zoom in
        elif "zoom in" in text or "zoom in karo" in text or "enlarge" in text:
            zoom_in()
            return True
        
        # Zoom out
        elif "zoom out" in text or "zoom out karo" in text or "shrink" in text:
            zoom_out()
            return True
        
        # Reset zoom
        elif "reset zoom" in text or "normal zoom" in text:
            reset_zoom()
            return True
        
        # Full screen
        elif "full screen" in text or "fullscreen" in text:
            toggle_full_screen()
            return True
        
        # ===== BROWSER TOOLS & FEATURES =====
        # Developer tools
        elif "dev tool" in text or "developer tool" in text or "inspect" in text:
            open_dev_tools()
            return True
        
        # Find on page
        elif "find" in text or "search on page" in text or "find on page" in text:
            find_on_page()
            return True
        
        # History
        elif "history" in text or "history kholo" in text:
            open_history()
            return True
        
        # Bookmarks
        elif "bookmark" in text or "bookmarks kholo" in text:
            open_bookmarks()
            return True
        
        # Private/Incognito window
        elif "private" in text or "incognito" in text or "private window kholo" in text:
            open_private_window()
            return True
        
        # Browser menu
        elif "browser menu" in text or "menu kholo" in text:
            open_browser_menu()
            return True
        
        # No match
        return False
        
    except Exception as e:
        print(f"Browser action error: {e}")
        return False
