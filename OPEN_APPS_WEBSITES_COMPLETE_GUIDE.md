# Complete Guide: Opening Websites & Apps via Voice Commands

## Overview
This guide shows you **exactly how to open Microsoft Edge, websites, and apps** by explaining the complete code flow.

---

## Part 1: HOW TO OPEN MICROSOFT EDGE

### Voice Command
```
"open edge"
```

OR

```
"open microsoft edge"
```

### Code Flow Explanation

**Step 1: Voice Input**
```
You speak: "open edge"
        ↓
Speech-to-text converts to: "open edge"
        ↓
Saved in: input.txt
```

**Step 2: Command Detection (co_brain.py)**
```
The system reads input.txt
It looks for commands starting with "open"

if output_text.startswith("open"):
    └─ Detects: "open edge"
    └─ Calls: Auto_main_brain("open edge")
```

**Step 3: Command Routing (Automation_Brain.py)**
```python
def Auto_main_brain(text):
    if text.startswith("open"):
        Open_Brain(text)
        └─ Calls: Open_Brain("open edge")
```

**Step 4: App Opening (Automation_Brain.py)**
```python
def Open_Brain(text):
    # Input: "open edge"
    
    if "website" in text or "open website" in text:
        # It's a website
    else:
        # It's an app
        text = text.replace("open","").replace("app","").strip()
        # text becomes: "edge"
        
        speak(f"Opening {text}")  # Speaks: "Opening edge"
        open_App(text)            # Calls: open_App("edge")
```

**Step 5: App Launch (open_App.py)**
```python
def open_App(text):
    # Input: "edge"
    
    # Method 1: Direct subprocess
    subprocess.Popen(text, shell=True)
    time.sleep(1)
    return True
    
    # If fails, Method 2: Windows search
    # If fails, Method 3: Common app paths
    #   - chrome: "chrome.exe"
    #   - firefox: "firefox.exe"
    #   - edge: "msedge.exe" (may need to add)
```

**Step 6: Result**
```
✓ Microsoft Edge opens
```

---

## Complete Code Walkthrough

### File 1: `co_brain.py` (Command Listener)

```python
# Line 30-50: Main command detection
def check_inputs():
    output_text = ""
    while True:
        try:
            # Read voice input from input.txt
            with open("input.txt","r") as file:
                input_text = file.read().lower()
            
            # If text changed, process it
            if input_text != output_text:
                output_text = input_text
                process_single_command(output_text)
        except:
            continue

def process_single_command(output_text):
    """Main command router"""
    
    # ... other commands ...
    
    # Falls through to Auto_main_brain for unmatched commands
    else:
        Auto_main_brain(output_text)
```

**Key Point**: If your command doesn't match specific keywords (like "tell me", "set alarm", "jarvis", etc.), it gets passed to `Auto_main_brain()`.

---

### File 2: `Automation_Brain.py` (Command Router)

```python
# Line 65-82: Open_Brain function
def Open_Brain(text):
    """Route to open apps or websites"""
    try:
        # Example input: "open edge" or "open youtube website"
        
        if "website" in text or "open website" in text:
            # It's a website request
            text = text.replace("open","").replace("website","").strip()
            speak(f"Navigating to {text}")
            openweb(text)  # Opens website
        else:
            # It's an app request
            text = text.replace("open","").replace("app","").strip()
            speak(f"Opening {text}")
            open_App(text)  # Opens application
    except Exception as e:
        speak("Could not open that application.")

# Line 100-116: Auto_main_brain function
def Auto_main_brain(text):
    """Process automation commands"""
    try:
        if text.startswith("open"):
            Open_Brain(text)
            
        elif "close" in text:
            close()  # Alt+F4
            
        # ... other commands ...
```

**Key Point**: 
- If command has "website" → opens website
- Otherwise → opens app

---

### File 3: `open_App.py` (App Launcher)

```python
# Lines 1-60: Application opening
def open_App(text):
    """Launch applications"""
    
    # Clean the input
    text = text.replace("open ", "").replace("launch ", "").strip()
    
    # Method 1: Direct launch
    try:
        subprocess.Popen(text, shell=True)
        time.sleep(1)
        return True
    except:
        pass
    
    # Method 2: Windows search (Win key)
    try:
        gui.press("win")           # Press Windows key
        time.sleep(0.3)
        gui.typewrite(text)        # Type app name
        time.sleep(0.3)
        gui.press("enter")         # Press Enter
        time.sleep(1)
        return True
    except:
        pass
    
    # Method 3: Known app paths
    app_paths = {
        "chrome": "chrome.exe",
        "edge": "msedge.exe",      # ← Microsoft Edge
        "firefox": "firefox.exe",
        "notepad": "notepad.exe",
        # ... more apps ...
    }
    
    for app_name, app_exe in app_paths.items():
        if app_name in text.lower():
            try:
                subprocess.Popen(app_exe, shell=True)
                time.sleep(1)
                return True
            except:
                pass
    
    return False
```

**Key Methods**:
1. **Direct**: `subprocess.Popen("edge", shell=True)`
2. **Windows Search**: Win key + type + Enter
3. **Hardcoded Paths**: Known app executable names

---

### File 4: `Web_Open.py` (Website Launcher)

```python
# Lines 1-80: Website opening
def openweb(webname):
    """Open websites by name"""
    
    # Clean input
    webname = webname.lower().strip()
    webname = webname.replace("open ", "").replace("visit ", "").strip()
    
    # Try exact match first
    if webname in websites:  # Check Web_Data.py
        url = websites[webname]
        webbrowser.open(url)  # Open in default browser
        return True
    
    # Try partial match
    words = webname.split()
    for word in words:
        if word in websites:
            url = websites[word]
            webbrowser.open(url)
            return True
    
    # Fallback: Open as URL if it looks like one
    if "." in webname and " " not in webname:
        if not webname.startswith("http"):
            webname = "https://" + webname
        webbrowser.open(webname)
        return True
    
    # Not found
    return False
```

**Key Point**: Looks up website in `Web_Data.py` dictionary.

---

### File 5: `Web_Data.py` (Website Dictionary)

```python
# Lines 1-178: Website URLs
websites = {
    "youtube": "www.youtube.com",
    "facebook": "www.facebook.com",
    "instagram": "www.instagram.com",
    "linkedin": "www.linkedin.com",
    # ... 100+ websites ...
}
```

**Key Point**: All supported websites are defined here!

---

## Part 2: VOICE COMMANDS - COMPLETE REFERENCE

### Opening Applications

| Voice Command | Action | Code Path |
|---|---|---|
| `"open edge"` | Opens Microsoft Edge | open_App.py → msedge.exe |
| `"open chrome"` | Opens Google Chrome | open_App.py → chrome.exe |
| `"open firefox"` | Opens Firefox | open_App.py → firefox.exe |
| `"open notepad"` | Opens Notepad | open_App.py → notepad.exe |
| `"open calculator"` | Opens Calculator | open_App.py → calc.exe |
| `"open paint"` | Opens Paint | open_App.py → mspaint.exe |
| `"open word"` | Opens Microsoft Word | open_App.py → winword.exe |
| `"open excel"` | Opens Microsoft Excel | open_App.py → excel.exe |

---

### Opening Websites

#### Method 1: Using Exact Names (Recommended)

| Voice Command | Website | Code Path |
|---|---|---|
| `"open youtube"` | youtube.com | Web_Data.py lookup |
| `"open facebook"` | facebook.com | Web_Data.py lookup |
| `"open instagram"` | instagram.com | Web_Data.py lookup |
| `"open linkedin"` | linkedin.com | Web_Data.py lookup |
| `"open github"` | github.com | Web_Data.py lookup |
| `"open wikipedia"` | wikipedia.org | Web_Data.py lookup |
| `"open reddit"` | reddit.com | Web_Data.py lookup |
| `"open amazon"` | amazon.com | Web_Data.py lookup |
| `"open netflix"` | netflix.com | Web_Data.py lookup |
| `"open spotify"` | spotify.com | Web_Data.py lookup |
| `"open twitter"` | twitter.com | Web_Data.py lookup |
| `"open google"` | google.com | Web_Data.py lookup |
| `"open google drive"` | drive.google.com | Web_Data.py lookup |
| `"open google docs"` | docs.google.com | Web_Data.py lookup |
| `"open google meet"` | meet.google.com | Web_Data.py lookup |
| `"open chatgpt"` | chat.openai.com | Web_Data.py lookup |

#### Method 2: With "Website" Keyword

```
"open youtube website"
"open google website"
"open linkedin website"
"open instagram website"
```

#### Method 3: Custom URLs (Fallback)

```
"open github.com"  → https://github.com
"open reddit.com"  → https://reddit.com
"open example.com" → https://example.com
```

---

## Part 3: Complete Execution Examples

### Example 1: Open Microsoft Edge

```
1. Voice Input
   └─ User says: "open edge"

2. Speech Recognition
   └─ Converts to: "open edge"
   └─ Saved in: input.txt

3. co_brain.py reads input.txt
   └─ Detects: startswith("open")
   └─ Calls: Auto_main_brain("open edge")

4. Automation_Brain.py routes command
   └─ In Auto_main_brain():
      if text.startswith("open"):
          Open_Brain("open edge")

5. Open_Brain processes command
   └─ "website" not in text
   └─ Extracts: "edge"
   └─ Speaks: "Opening edge"
   └─ Calls: open_App("edge")

6. open_App.py launches application
   └─ Method 1: subprocess.Popen("edge", shell=True)
   └─ Executes: msedge.exe
   └─ Wait 1 second

7. Result
   ✓ Microsoft Edge opens
```

### Example 2: Open YouTube Website

```
1. Voice Input
   └─ User says: "open youtube"

2. Speech Recognition
   └─ Converts to: "open youtube"
   └─ Saved in: input.txt

3. co_brain.py reads input.txt
   └─ Detects: startswith("open")
   └─ Calls: Auto_main_brain("open youtube")

4. Automation_Brain.py routes command
   └─ In Auto_main_brain():
      if text.startswith("open"):
          Open_Brain("open youtube")

5. Open_Brain processes command
   └─ "website" not explicitly in text
   └─ "youtube" not in app_paths
   └─ Falls through to open_App("youtube")
   └─ open_App() fails to find executable
   └─ Website NOT opened via this route!

   ISSUE: "open youtube" tries to open as app!

6. CORRECT approach:
   └─ Say: "open youtube website"
   └─ "website" keyword detected
   └─ Calls: openweb("youtube")
   └─ Looks up in Web_Data.py
   └─ Finds: "www.youtube.com"
   └─ Opens in default browser

7. Result
   ✓ YouTube opens in browser
```

---

## Part 4: IMPORTANT - Which Command For What?

### Opening APPLICATIONS (Desktop Programs)
```
"open edge"
"open chrome"
"open firefox"
"open notepad"
"open calculator"
"open word"
"open excel"
```

### Opening WEBSITES (Web)
```
"open youtube website"
"open facebook website"
"open google website"
"open instagram website"
```

OR (if in Web_Data.py dictionary):
```
"open youtube"
"open facebook"
"open instagram"
"open linkedin"
```

### Opening WEBSITES without "website" keyword
```
Only works if exact name is in Web_Data.py!

Works:     "open youtube"      (in dictionary)
Fails:     "open espn"         (need to check dictionary)
Fails:     "open bbc"          (need to check dictionary)
```

---

## Part 5: How to Add Microsoft Edge Support

Edge should already work with:
```
"open edge"
```

But to be sure it's in the system, add to `open_App.py`:

```python
app_paths = {
    "chrome": "chrome.exe",
    "edge": "msedge.exe",          # ← Add this line
    "firefox": "firefox.exe",
    "google chrome": "chrome.exe",
    # ... rest of apps ...
}
```

---

## Part 6: Complete Website List (Web_Data.py)

### Social Media
```
"open youtube"
"open facebook"
"open twitter"
"open instagram"
"open linkedin"
"open reddit"
"open pinterest"
"open snapchat"
"open tiktok"
```

### Productivity
```
"open google drive"
"open google docs"
"open google meet"
"open microsoft teams"
"open slack"
"open trello"
"open asana"
"open notion"
"open figma"
```

### Cloud Storage
```
"open dropbox"
"open onedrive"
"open google drive"
"open icloud"
```

### Streaming
```
"open netflix"
"open spotify"
"open youtube"
"open hulu"
"open disney plus"
"open hbo max"
```

### News/Information
```
"open bbc"
"open cnn"
"open nytimes"
"open reuters"
"open bloomberg"
"open forbes"
```

### Development
```
"open github"
"open gitlab"
"open stack overflow"
"open codepen"
```

**See full list in Web_Data.py lines 1-178**

---

## SUMMARY - What To Say

### To Open Microsoft Edge:
```
"open edge"
```

### To Open Any Website:
```
"open [website name] website"
```

OR (if in Web_Data.py):
```
"open [website name]"
```

### Examples That Work NOW:
```
"open edge"
"open chrome"
"open youtube website"
"open facebook website"
"open google website"
"open instagram website"
"open linkedin website"
```

---

## Debugging - If Nothing Happens

1. **Check input.txt is being written**
   - Verify voice command is captured
   - Check co_brain.py reads it

2. **Check command detection**
   - Command must start with "open"
   - Or match specific keywords

3. **Check app/website name**
   - For apps: Must be recognized or in PATH
   - For websites: Must be in Web_Data.py or valid URL

4. **Check code flow**
   - Print statements show: "Opening [app]" or "Navigating to [website]"
   - Look for these in console

