import pywhatkit as kit
import datetime
from TextToSpeech.Fast_DF_TTS import speak
import os
import time

# Contact dictionary - easily extensible
contacts = {
    "lalu": "+917013716541",
    "myself": "+917013716541",  # Alias for testing
    # Add more contacts here:
    # "mom": "+919876543210",
    # "dad": "+919876543211",
}

def clear_file():
    """Clear the input.txt file."""
    try:
        input_file = os.path.join(os.getcwd(), "input.txt")
        with open(input_file, "w", encoding="utf-8") as file:
            file.truncate(0)
    except Exception as e:
        print(f"Error clearing file: {e}")


def wait_for_input(prompt_text, timeout_attempts=5, wait_interval=1):
    """Wait for user input from input.txt file.
    
    Args:
        prompt_text (str): Text to speak to user
        timeout_attempts (int): Max attempts to wait for input
        wait_interval (int): Seconds between checks
    
    Returns:
        str: User input text, or None if timeout
    """
    if prompt_text:
        speak(prompt_text)
    
    last_input = ""
    attempts = 0
    input_file = os.path.join(os.getcwd(), "input.txt")
    
    while attempts < timeout_attempts:
        try:
            with open(input_file, "r", encoding="utf-8") as file:
                user_input = file.read().strip().lower()
            
            if user_input and user_input != last_input:
                return user_input
            
            last_input = user_input
            attempts += 1
            time.sleep(wait_interval)
            
        except FileNotFoundError:
            print(f"Input file not found: {input_file}")
            return None
        except Exception as e:
            print(f"Error reading input: {e}")
            attempts += 1
            time.sleep(wait_interval)
    
    return None


def send_msg_wa():
    """Send WhatsApp message with interactive voice prompts.
    
    Returns:
        bool: True if message sent successfully, False otherwise
    """
    try:
        print("Starting WhatsApp message flow...")
        
        # Get recipient
        recipient_input = wait_for_input("Who do you want to send a message to?", timeout_attempts=5)
        
        if not recipient_input:
            speak("No recipient specified. Cancelling.")
            clear_file()
            return False
        
        # Find matching contact
        contact_number = None
        contact_name = None
        
        for name, number in contacts.items():
            if name in recipient_input:
                contact_number = number
                contact_name = name
                print(f"Found contact: {contact_name} -> {contact_number}")
                break
        
        if not contact_number:
            speak("Contact not found. Please try again.")
            print(f"Contact not found in: {recipient_input}")
            clear_file()
            return False
        
        # Get message
        clear_file()  # Clear recipient input before asking for message
        time.sleep(0.5)
        
        message_input = wait_for_input(f"Sending message to {contact_name}. What's the message?", timeout_attempts=8)
        
        if not message_input:
            speak("No message specified. Cancelling.")
            clear_file()
            return False
        
        # Clean up message text (remove common command artifacts)
        message_text = message_input
        for phrase in ["send message", "message is", "say", "tell them"]:
            message_text = message_text.replace(phrase, "")
        message_text = message_text.strip()
        
        if not message_text or len(message_text) < 2:
            speak("Message too short. Cancelling.")
            clear_file()
            return False
        
        print(f"Sending message: '{message_text}' to {contact_name} ({contact_number})")
        speak("Sending your message now")
        
        # Calculate send time (2 minutes from now for safety)
        now = datetime.datetime.now()
        send_hour = now.hour
        send_minute = now.minute + 2
        
        # Handle minute overflow
        if send_minute >= 60:
            send_minute -= 60
            send_hour += 1
            if send_hour >= 24:
                send_hour -= 24
        
        # Send WhatsApp message
        try:
            kit.sendwhatmsg(contact_number, message_text, send_hour, send_minute, wait_time=15, tab_close=True)
            print(f"✓ WhatsApp message sent to {contact_name}")
            speak("Message sent successfully!")
            clear_file()
            return True
            
        except Exception as e:
            print(f"WhatsApp send error: {e}")
            speak("Failed to send message. Please check your internet connection and try again.")
            clear_file()
            return False
    
    except Exception as e:
        print(f"Error in send_msg_wa: {e}")
        speak("An error occurred. Please try again.")
        clear_file()
        return False
                                 

