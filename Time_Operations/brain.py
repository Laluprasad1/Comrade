import re
import os


def parse_input(input_text):
    """Parse schedule input to extract time and description.
    
    Args:
        input_text (str): Raw input like "tell me to call john at 07:30 PM"
    
    Returns:
        tuple: (formatted_output, formatted_time) or ("No valid time found", None)
    """
    try:
        if not input_text or not input_text.strip():
            return "No input provided", None
        
        # Regular expression to extract time in format like "07:30 PM" or "8:00pm"
        time_regex = r'(\d{1,2}:\d{2}\s?(?:AM|PM|am|pm))'
        
        # Find all matches of time in the input text
        times = re.findall(time_regex, input_text)
        
        if not times:
            return "No valid time found in input", None
        
        # Assuming the first time found is the intended time
        time_match = times[0]
        
        # Normalize the time format to "hh:mmAM/PM"
        formatted_time = time_match.strip().replace(" ", "").upper()
        
        # Clean up the description text
        updated_input_text = input_text.replace(time_match, "")
        # Remove common filler words
        for word in ["at", "tell me", "Tell me", "to", "remind me", "Remind me"]:
            updated_input_text = updated_input_text.replace(word, "")
        updated_input_text = updated_input_text.strip()
        
        # Combine formatted time with command
        formatted_output = f"{formatted_time} = Sir, this is your {updated_input_text} time"
        
        return formatted_output, formatted_time
        
    except Exception as e:
        print(f"Error parsing input: {e}")
        return "Error parsing input", None


def save_to_file(output_text, time, filename):
    """Save or update schedule entry in file.
    
    Args:
        output_text (str): Formatted schedule entry
        time (str): Time key (e.g., "07:30PM")
        filename (str): Path to schedule file
    
    Returns:
        bool: True if saved successfully, False otherwise
    """
    try:
        # Ensure directory exists
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        
        # Read existing lines
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                lines = file.readlines()
        except FileNotFoundError:
            lines = []
        
        # Check if time already exists and update or append
        time_found = False
        updated_lines = []
        
        for line in lines:
            if line.startswith(time):
                updated_lines.append(output_text + '\n')
                time_found = True
            else:
                updated_lines.append(line)
        
        # Add new entry if time not found
        if not time_found:
            updated_lines.append(output_text + '\n')
        
        # Write back to file
        with open(filename, 'w', encoding='utf-8') as file:
            file.writelines(updated_lines)
        
        return True
        
    except Exception as e:
        print(f"Error saving to file: {e}")
        return False


def input_manage(input_text):
    """Manage schedule input: parse and save to schedule file.
    
    Args:
        input_text (str): Raw schedule input from user
    
    Returns:
        bool: True if schedule saved successfully, False otherwise
    """
    try:
        output, time = parse_input(input_text)
        
        if output == "No valid time found in input" or time is None:
            print(f"Schedule error: {output}")
            return False
        
        # Use relative path from current working directory
        schedule_file = os.path.join(os.getcwd(), "schedule.txt")
        
        success = save_to_file(output, time, schedule_file)
        
        if success:
            print(f"✓ Schedule saved: {output}")
            return True
        else:
            print("✗ Failed to save schedule")
            return False
            
    except Exception as e:
        print(f"Error managing schedule: {e}")
        return False


def parse_input_Alarm(input_text):
    """Parse alarm input to extract time.
    
    Args:
        input_text (str): Raw input like "set alarm at 07:30 AM"
    
    Returns:
        str: Formatted time like "07:30AM" or "No valid time found in input"
    """
    try:
        if not input_text or not input_text.strip():
            return "No input provided"
        
        # Regular expression to extract time in format like "07:30 PM" or "8:00pm"
        time_regex = r'(\d{1,2}:\d{2}\s?(?:AM|PM|am|pm))'
        
        # Find all matches of time in the input text
        times = re.findall(time_regex, input_text)
        
        if not times:
            return "No valid time found in input"
        
        # Assuming the first time found is the intended time
        time_match = times[0]
        
        # Normalize the time format to "hh:mmAM/PM"
        formatted_time = time_match.strip().replace(" ", "").upper()
        
        return formatted_time
        
    except Exception as e:
        print(f"Error parsing alarm: {e}")
        return "Error parsing alarm"


def save_to_Alarmfile(time, filename):
    """Save alarm time to file (overwrites existing alarm).
    
    Args:
        time (str): Formatted alarm time
        filename (str): Path to alarm file
    
    Returns:
        bool: True if saved successfully, False otherwise
    """
    try:
        # Ensure directory exists
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        
        # Write alarm time (overwrites file)
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(str(time) + '\n')
        
        return True
        
    except Exception as e:
        print(f"Error saving alarm: {e}")
        return False


def input_manage_Alam(input_text):
    """Manage alarm input: parse and save to alarm file.
    
    Args:
        input_text (str): Raw alarm input from user
    
    Returns:
        bool: True if alarm saved successfully, False otherwise
    """
    try:
        time = parse_input_Alarm(input_text)
        
        if time in ["No valid time found in input", "No input provided", "Error parsing alarm"]:
            print(f"Alarm error: {time}")
            return False
        
        # Use relative path from current working directory
        # Note: Keep "Alam_data.txt" for backward compatibility
        alarm_file = os.path.join(os.getcwd(), "Alam_data.txt")
        
        success = save_to_Alarmfile(time, alarm_file)
        
        if success:
            print(f"✓ Alarm set for: {time}")
            return True
        else:
            print("✗ Failed to set alarm")
            return False
            
    except Exception as e:
        print(f"Error managing alarm: {e}")
        return False

