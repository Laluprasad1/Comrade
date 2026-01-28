import os

# Try to import winotify, provide fallback if unavailable
try:
    from winotify import Notification, audio
    WINOTIFY_AVAILABLE = True
except ImportError:
    print("Warning: winotify not available. Notifications disabled.")
    WINOTIFY_AVAILABLE = False


def Alert(text, title=None, icon_filename="logo.png", duration="long", add_actions=True):
    """Show Windows notification with text and optional icon.
    
    Args:
        text (str): Notification text/title
        title (str, optional): Separate title (if None, text is used as title)
        icon_filename (str): Icon filename to look for in current directory
        duration (str): "short" or "long"
        add_actions (bool): Whether to add action buttons
    
    Returns:
        bool: True if notification shown successfully, False otherwise
    """
    try:
        if not WINOTIFY_AVAILABLE:
            print(f"Notification (winotify unavailable): {text}")
            return False
        
        if not text or not text.strip():
            print("Error: Empty notification text")
            return False
        
        # Use text as title if no separate title provided
        notification_title = title if title else text
        
        # Try to find icon in current directory, fallback to no icon
        icon_path = None
        possible_icon_paths = [
            os.path.join(os.getcwd(), icon_filename),
            os.path.join(os.path.dirname(os.path.abspath(__file__)), icon_filename),
        ]
        
        for path in possible_icon_paths:
            if os.path.exists(path):
                icon_path = path
                break
        
        if not icon_path:
            print(f"Warning: Icon not found: {icon_filename}. Using default icon.")
        
        # Create notification
        toast = Notification(
            app_id="🟢 J.A.R.V.I.S.",
            title=notification_title,
            duration=duration,
            icon=icon_path  # Will use default if None
        )

        # Set audio
        try:
            toast.set_audio(audio.Default, loop=False)
        except Exception as e:
            print(f"Warning: Could not set notification audio: {e}")
        
        # Add action buttons if requested
        if add_actions:
            try:
                toast.add_actions(label="Dismiss", launch="")
            except Exception as e:
                print(f"Warning: Could not add notification actions: {e}")
        
        # Show notification
        toast.show()
        print(f"✓ Notification shown: {notification_title[:50]}")
        return True
        
    except Exception as e:
        print(f"Notification error: {e}")
        # Fallback: print to console
        print(f"ALERT: {text}")
        return False


def Alert_with_message(title, message, icon_filename="logo.png"):
    """Show notification with separate title and message body.
    
    Args:
        title (str): Notification title
        message (str): Notification message
        icon_filename (str): Icon filename
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        if not WINOTIFY_AVAILABLE:
            print(f"Notification: {title} - {message}")
            return False
        
        # Try to find icon
        icon_path = None
        possible_icon_paths = [
            os.path.join(os.getcwd(), icon_filename),
            os.path.join(os.path.dirname(os.path.abspath(__file__)), icon_filename),
        ]
        
        for path in possible_icon_paths:
            if os.path.exists(path):
                icon_path = path
                break
        
        # Create notification with separate title and message
        toast = Notification(
            app_id="🟢 J.A.R.V.I.S.",
            title=title,
            msg=message,  # Separate message body
            duration="long",
            icon=icon_path
        )
        
        toast.set_audio(audio.Default, loop=False)
        toast.show()
        
        print(f"✓ Notification shown: {title}")
        return True
        
    except Exception as e:
        print(f"Notification error: {e}")
        print(f"ALERT: {title} - {message}")
        return False

