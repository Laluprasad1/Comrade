import os
import time
import threading
from TextToSpeech.Fast_DF_TTS import speak

# Try to import Alert, fallback to print if not available
try:
    from Alert import Alert
    ALERT_AVAILABLE = True
except ImportError:
    print("Warning: Alert module not available, using print fallback")
    ALERT_AVAILABLE = False
    def Alert(text):
        print(f"ALERT: {text}")


def load_schedule(file_path):
    """Load schedule from file into dictionary.
    
    Args:
        file_path (str): Path to schedule file
    
    Returns:
        dict: Dictionary mapping time (e.g., "07:30PM") to activity description
    """
    schedule = {}
    try:
        if not os.path.exists(file_path):
            print(f"Schedule file not found: {file_path}")
            return schedule
        
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if '=' in line:
                    try:
                        line_time, activity = line.split('=', 1)
                        schedule[line_time.strip()] = activity.strip()
                    except ValueError as e:
                        print(f"Invalid schedule line: {line}")
        
        if schedule:
            print(f"Loaded {len(schedule)} schedule entries")
        
    except Exception as e:
        print(f"Error loading schedule: {e}")
    
    return schedule


def check_schedule(file_path, check_interval=60):
    """Continuously check schedule file and trigger alerts at scheduled times.
    
    Args:
        file_path (str): Path to schedule file
        check_interval (int): Seconds between checks (default: 60)
    """
    last_modified = 0
    schedule = {}
    alerted_times = set()  # Track times we've already alerted for
    
    print(f"Starting schedule monitor: {file_path}")
    
    while True:
        try:
            current_time = time.strftime("%I:%M%p")
            
            # Check if file exists
            if not os.path.exists(file_path):
                if not schedule:  # Only print once
                    print(f"Schedule file not found: {file_path}")
                    schedule = {}
                time.sleep(check_interval)
                continue
            
            # Check file modification time
            modified = os.path.getmtime(file_path)
            if modified != last_modified:
                last_modified = modified
                schedule = load_schedule(file_path)
                alerted_times.clear()  # Reset alerted times when file changes
            
            # Check if current time matches any schedule
            if current_time in schedule and current_time not in alerted_times:
                text = schedule[current_time]
                print(f"Schedule alert triggered: {current_time} - {text}")
                
                # Mark as alerted to prevent repeats within same minute
                alerted_times.add(current_time)
                
                # Create and start alert threads
                threads = []
                
                if ALERT_AVAILABLE:
                    t1 = threading.Thread(target=Alert, args=(text,), daemon=False)
                    threads.append(t1)
                
                t2 = threading.Thread(target=speak, args=(text,), daemon=False)
                threads.append(t2)
                
                # Start all threads
                for t in threads:
                    t.start()
                
                # Wait for all threads to complete
                for t in threads:
                    t.join(timeout=30)  # 30 sec max
        
        except KeyboardInterrupt:
            print("\nSchedule monitor stopped by user")
            break
        except Exception as e:
            print(f"Schedule check error: {e}")
        
        time.sleep(check_interval)


def load_AlamTime(file_path):
    """Load alarm time from file.
    
    Args:
        file_path (str): Path to alarm file
    
    Returns:
        str: Alarm time string (e.g., "07:30AM") or empty string if not found
    """
    try:
        if not os.path.exists(file_path):
            return ""
        
        with open(file_path, 'r', encoding='utf-8') as file:
            alarm_time = file.read().strip()
        
        if alarm_time:
            print(f"Loaded alarm: {alarm_time}")
        
        return alarm_time
        
    except Exception as e:
        print(f"Error loading alarm: {e}")
        return ""


def check_Alam(alarm_file_path, check_interval=30):
    """Continuously check alarm file and trigger alert at alarm time.
    
    Args:
        alarm_file_path (str): Path to alarm file
        check_interval (int): Seconds between checks (default: 30)
    """
    last_modified = 0
    alarm_time = ""
    last_alerted_time = ""  # Track last alerted time to avoid repeats
    
    print(f"Starting alarm monitor: {alarm_file_path}")
    
    while True:
        try:
            current_time = time.strftime("%I:%M%p")
            
            # Check if file exists
            if not os.path.exists(alarm_file_path):
                if alarm_time:  # Only print if we previously had an alarm
                    print(f"Alarm file not found: {alarm_file_path}")
                    alarm_time = ""
                time.sleep(check_interval)
                continue
            
            # Check file modification time
            modified = os.path.getmtime(alarm_file_path)
            if modified != last_modified:
                last_modified = modified
                alarm_time = load_AlamTime(alarm_file_path)
            
            # Check if current time matches alarm
            if alarm_time and current_time in alarm_time and current_time != last_alerted_time:
                text = "This is your alarm!"
                print(f"Alarm triggered: {current_time}")
                
                # Mark as alerted
                last_alerted_time = current_time
                
                # Create and start alert threads
                threads = []
                
                if ALERT_AVAILABLE:
                    t1 = threading.Thread(target=Alert, args=(text,), daemon=False)
                    threads.append(t1)
                
                t2 = threading.Thread(target=speak, args=(text,), daemon=False)
                threads.append(t2)
                
                # Start all threads
                for t in threads:
                    t.start()
                
                # Wait for all threads to complete
                for t in threads:
                    t.join(timeout=30)  # 30 sec max
        
        except KeyboardInterrupt:
            print("\nAlarm monitor stopped by user")
            break
        except Exception as e:
            print(f"Alarm check error: {e}")
        
        time.sleep(check_interval)


def start_schedule_monitor(schedule_file="schedule.txt", check_interval=60):
    """Start schedule monitoring in background thread.
    
    Args:
        schedule_file (str): Filename of schedule file (default: "schedule.txt")
        check_interval (int): Seconds between checks
    
    Returns:
        threading.Thread: Started thread object
    """
    schedule_path = os.path.join(os.getcwd(), schedule_file)
    thread = threading.Thread(
        target=check_schedule,
        args=(schedule_path, check_interval),
        daemon=True,
        name="ScheduleMonitor"
    )
    thread.start()
    return thread


def start_alarm_monitor(alarm_file="Alam_data.txt", check_interval=30):
    """Start alarm monitoring in background thread.
    
    Args:
        alarm_file (str): Filename of alarm file (default: "Alam_data.txt")
        check_interval (int): Seconds between checks
    
    Returns:
        threading.Thread: Started thread object
    """
    alarm_path = os.path.join(os.getcwd(), alarm_file)
    thread = threading.Thread(
        target=check_Alam,
        args=(alarm_path, check_interval),
        daemon=True,
        name="AlarmMonitor"
    )
    thread.start()
    return thread




