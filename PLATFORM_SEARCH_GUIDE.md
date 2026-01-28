# Platform Search Guide - Google, Instagram, LinkedIn

## Overview
This guide explains how to search on **Google**, **Instagram**, and **LinkedIn** using J.A.R.V.I.S voice commands and automation.

---

## 1. GOOGLE SEARCH

### 1.1 Current Implementation

#### Method A: Using PyWhatKit (Fastest)
**File**: `Automation/Automation_Brain.py` (Lines 20-24)

```python
def search_google(text):
    """Search Google using PyWhatKit."""
    try:
        pywhatkit.search(text)  # Opens Google in default browser
    except Exception as e:
        print(f"Google search error: {e}")
```

**Voice Commands**:
```
"search python programming"
"google artificial intelligence"
"search machine learning"
"search web development"
```

**How It Works**:
1. Takes search query as input
2. Opens browser automatically
3. Goes to Google.com
4. Enters search query in search box
5. Presses Enter

---

#### Method B: Using PyAutoGUI (Manual Control)
**File**: `Automation/Automation_Brain.py` (Lines 29-32)

```python
def search(text):
    """Manual search using keyboard automation."""
    gui.press("/")           # Open search box
    time.sleep(0.3)
    gui.typewrite(text, interval=0.05)  # Type query
```

**Voice Commands**:
```
"search for python"
"look up machine learning"
"find web development"
```

**How It Works**:
1. Presses `/` to open search box (if on Google)
2. Waits 0.3 seconds
3. Types the search query character by character
4. User presses Enter manually

---

#### Method C: Using Selenium Web Scraping (Advanced)
**File**: `Real_Time/google_small.py`

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

def search_and_filter(query):
    """Advanced Google search with Selenium."""
    # Initialize browser
    driver = webdriver.Chrome()
    driver.get("https://www.google.com")
    
    # Find search box
    search_box = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "q"))
    )
    
    # Type query
    search_box.send_keys(query)
    search_box.send_keys(Keys.RETURN)
    
    # Wait for results
    time.sleep(2)
    
    # Extract results
    results = driver.find_elements(By.CSS_SELECTOR, "div.g")
    
    driver.quit()
    return results
```

**Voice Commands**:
```
"deep search python documentation"
"advanced search machine learning papers"
"search and analyze python web frameworks"
```

**Advantages**:
- Can extract and parse results
- No ads
- Can filter specific sites
- Can navigate results programmatically

---

### 1.2 Integration in co_brain.py

**Location**: `co_brain.py` (Lines 156-165)

```python
elif "search in google" in output_text or "google search" in output_text:
    try:
        text = output_text.replace("search in google","").replace("google search","").strip()
        speak(f"Searching {text} on Google")
        search_google(text)
    except Exception as e:
        print(f"Search error: {e}")
    finally:
        clear_file()
```

**Complete Voice Flow**:
```
User: "search in google python programming"
  ↓
Recognized: "search in google python programming"
  ↓
Processed: "python programming" (keywords removed)
  ↓
Spoken: "Searching python programming on Google"
  ↓
Browser opens: Google.com
  ↓
Search box filled: "python programming"
  ↓
Results displayed
```

---

### 1.3 Google Search URL Method

**Manual URL-based search** (if PyWhatKit fails):

```python
def search_google_url(query):
    """Search Google by constructing URL."""
    import webbrowser
    
    # Encode query for URL
    query = query.replace(" ", "+")
    
    # Create Google search URL
    url = f"https://www.google.com/search?q={query}"
    
    # Open in browser
    webbrowser.open(url)
```

**Voice Command Example**:
```
Command: "search python list comprehension"
URL: https://www.google.com/search?q=python+list+comprehension
```

**Test Cases**:
```
Input: "search web development tutorial"
URL: https://www.google.com/search?q=web+development+tutorial

Input: "google machine learning algorithms"
URL: https://www.google.com/search?q=machine+learning+algorithms

Input: "search data science python"
URL: https://www.google.com/search?q=data+science+python
```

---

## 2. INSTAGRAM SEARCH

### 2.1 Current Implementation

#### Step 1: Open Instagram
**File**: `Automation/Web_Open.py` + `Automation/Web_Data.py`

```python
# From Web_Data.py
websites = {
    "instagram": "www.instagram.com",
    ...
}

# From Web_Open.py
def openweb(webname):
    """Open website by name."""
    if webname == "instagram":
        webbrowser.open("https://www.instagram.com")
        time.sleep(1)
        return True
```

**Voice Command**:
```
"open instagram"
"go to instagram"
"visit instagram"
```

---

#### Step 2: Search on Instagram (Using PyAutoGUI)

```python
def search_instagram(query):
    """Search on Instagram search box."""
    import pyautogui
    import time
    
    # Open Instagram first
    webbrowser.open("https://www.instagram.com")
    time.sleep(3)  # Wait for page load
    
    # Click on search icon (location may vary)
    pyautogui.click(x=500, y=300)  # Adjust coordinates
    time.sleep(0.5)
    
    # Type search query
    pyautogui.typewrite(query, interval=0.05)
    
    # Press Enter
    pyautogui.press('enter')
    
    print(f"Searching Instagram for: {query}")
```

**Voice Command Flow**:
```
User: "search instagram for fashion"
  ↓
Browser opens Instagram
  ↓
Search box clicked
  ↓
Query typed: "fashion"
  ↓
Results displayed
```

---

#### Step 3: Advanced Instagram Search (Using Selenium)

**Note**: Instagram has strict anti-bot policies. Selenium-based automation may require:
- Account login (requires credentials storage)
- Delay between actions
- User-agent headers to avoid detection

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def search_instagram_selenium(username, password, search_query):
    """Search Instagram using Selenium (requires login)."""
    
    driver = webdriver.Chrome()
    driver.get("https://www.instagram.com")
    time.sleep(2)
    
    # Click login button
    login_btn = driver.find_element(By.XPATH, "//a[contains(text(), 'Log In')]")
    login_btn.click()
    time.sleep(2)
    
    # Enter username
    username_input = driver.find_element(By.NAME, "username")
    username_input.send_keys(username)
    
    # Enter password
    password_input = driver.find_element(By.NAME, "password")
    password_input.send_keys(password)
    
    # Click login
    login_input.find_element(By.XPATH, "//button[contains(text(), 'Log In')]").click()
    time.sleep(3)
    
    # Click search icon
    search_icon = driver.find_element(By.XPATH, "//a[contains(@href, '/explore')]")
    search_icon.click()
    time.sleep(1)
    
    # Find search input
    search_input = driver.find_element(By.PLACEHOLDER_TEXT, "Search")
    search_input.send_keys(search_query)
    search_input.send_keys(Keys.RETURN)
    
    time.sleep(2)
    driver.quit()
```

**Voice Command Flow** (with login):
```
User: "search instagram for #photography"
  ↓
System opens Instagram login
  ↓
Logs in (credentials from config)
  ↓
Clicks search icon
  ↓
Enters query: "#photography"
  ↓
Results displayed
```

---

### 2.2 Instagram Search Keywords

**Hashtag Search**:
```
"search instagram for #fashion"
"instagram hashtag #travel"
"find #photography on instagram"
```

**User Search**:
```
"search instagram for elon musk"
"find user on instagram elon"
"instagram search user cristiano"
```

**Location Search**:
```
"search instagram new york"
"find instagram locations paris"
"instagram search place london"
```

---

## 3. LINKEDIN SEARCH

### 3.1 Current Implementation

#### Step 1: Open LinkedIn
**File**: `Automation/Web_Data.py`

```python
websites = {
    "linkedin": "www.linkedin.com",
    "linkedin jobs": "www.linkedin.com/jobs",
}
```

**Voice Commands**:
```
"open linkedin"
"go to linkedin"
"visit linkedin"
"open linkedin jobs"
```

---

#### Step 2: LinkedIn Search Methods

#### Method A: URL-based Search

```python
def search_linkedin(query, search_type="people"):
    """Search LinkedIn using URL method."""
    import webbrowser
    
    # Encode query
    query = query.replace(" ", "%20")
    
    # Different LinkedIn search types
    if search_type == "people":
        url = f"https://www.linkedin.com/search/results/people/?keywords={query}"
    elif search_type == "jobs":
        url = f"https://www.linkedin.com/jobs/search/?keywords={query}"
    elif search_type == "companies":
        url = f"https://www.linkedin.com/search/results/companies/?keywords={query}"
    else:
        url = f"https://www.linkedin.com/search/results/?keywords={query}"
    
    webbrowser.open(url)
```

**Voice Command Examples**:
```
"search linkedin for python developer"
"linkedin search jobs data scientist"
"find companies on linkedin google"
"search linkedin for elon musk"
```

**Test Cases**:
```
Input: "search linkedin for python developer"
URL: https://www.linkedin.com/search/results/people/?keywords=python%20developer

Input: "linkedin search jobs data scientist"
URL: https://www.linkedin.com/jobs/search/?keywords=data%20scientist

Input: "find companies on linkedin microsoft"
URL: https://www.linkedin.com/search/results/companies/?keywords=microsoft
```

---

#### Method B: PyAutoGUI Search

```python
def search_linkedin_auto(query, search_type="people"):
    """Search LinkedIn using PyAutoGUI."""
    import pyautogui
    import webbrowser
    import time
    
    # Open LinkedIn
    if search_type == "jobs":
        webbrowser.open("https://www.linkedin.com/jobs")
    else:
        webbrowser.open("https://www.linkedin.com")
    
    time.sleep(3)  # Wait for page load
    
    # Find search box (usually at top)
    # Click search area
    pyautogui.click(x=800, y=100)  # Adjust coordinates
    time.sleep(0.5)
    
    # Clear existing text
    pyautogui.hotkey('ctrl', 'a')
    time.sleep(0.2)
    
    # Type search query
    pyautogui.typewrite(query, interval=0.05)
    
    # Press Enter
    pyautogui.press('enter')
    
    print(f"Searching LinkedIn for: {query}")
```

**Voice Flow**:
```
User: "search linkedin for python jobs"
  ↓
LinkedIn jobs page opens
  ↓
Search box clicked
  ↓
Query typed: "python jobs"
  ↓
Results filtered
```

---

#### Method C: Selenium Search (Advanced)

```python
def search_linkedin_selenium(email, password, query, search_type="people"):
    """Search LinkedIn using Selenium (requires login)."""
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.common.keys import Keys
    import time
    
    driver = webdriver.Chrome()
    driver.get("https://www.linkedin.com/login")
    time.sleep(2)
    
    # Login
    email_input = driver.find_element(By.ID, "username")
    email_input.send_keys(email)
    
    password_input = driver.find_element(By.ID, "password")
    password_input.send_keys(password)
    
    login_btn = driver.find_element(By.XPATH, "//button[@type='submit']")
    login_btn.click()
    time.sleep(3)
    
    # Find search box
    search_box = driver.find_element(By.CLASS_NAME, "search-global-typeahead__input")
    search_box.send_keys(query)
    search_box.send_keys(Keys.RETURN)
    
    time.sleep(2)
    
    # Extract results
    results = driver.find_elements(By.CLASS_NAME, "search-result")
    
    driver.quit()
    return results
```

---

### 3.2 LinkedIn Search Types

**1. People Search**
```
"search linkedin for data scientist"
"find python developer on linkedin"
"linkedin search elon musk"
```

**2. Jobs Search**
```
"linkedin search jobs machine learning"
"find jobs on linkedin python developer"
"linkedin jobs data analyst"
```

**3. Companies Search**
```
"search linkedin companies google"
"find companies on linkedin microsoft"
"linkedin search company facebook"
```

**4. Content/Posts Search**
```
"linkedin search posts python"
"find articles on linkedin machine learning"
"linkedin search #artificialintelligence"
```

---

## 4. UNIFIED SEARCH IMPLEMENTATION

### 4.1 Combined Platform Search Function

```python
def search_platform(platform, query):
    """Unified search function for multiple platforms."""
    import webbrowser
    import time
    
    platform = platform.lower().strip()
    query = query.strip()
    
    if not query:
        print("Please provide a search query")
        return False
    
    try:
        if platform == "google":
            # Google search
            import pywhatkit
            pywhatkit.search(query)
            return True
        
        elif platform == "instagram":
            # Instagram search
            webbrowser.open("https://www.instagram.com")
            time.sleep(3)
            # Manual search required
            print(f"Instagram opened. Search for: {query}")
            return True
        
        elif platform == "linkedin":
            # LinkedIn search (people)
            query_encoded = query.replace(" ", "%20")
            url = f"https://www.linkedin.com/search/results/people/?keywords={query_encoded}"
            webbrowser.open(url)
            return True
        
        elif platform == "linkedin jobs":
            # LinkedIn jobs search
            query_encoded = query.replace(" ", "%20")
            url = f"https://www.linkedin.com/jobs/search/?keywords={query_encoded}"
            webbrowser.open(url)
            return True
        
        else:
            print(f"Platform '{platform}' not supported")
            return False
    
    except Exception as e:
        print(f"Search error: {e}")
        return False
```

**Voice Commands**:
```
"search google for machine learning"
"search instagram for #photography"
"search linkedin for python developer"
"search linkedin jobs for data scientist"
```

---

### 4.2 Integration in co_brain.py

```python
elif "search" in output_text:
    try:
        # Determine platform
        if "google" in output_text:
            query = output_text.replace("search", "").replace("google", "").replace("in", "").strip()
            speak(f"Searching Google for {query}")
            search_google(query)
        
        elif "instagram" in output_text:
            query = output_text.replace("search", "").replace("instagram", "").replace("for", "").strip()
            speak(f"Searching Instagram for {query}")
            # Manual search needed
            openweb("instagram")
        
        elif "linkedin" in output_text:
            if "jobs" in output_text:
                query = output_text.replace("search", "").replace("linkedin", "").replace("jobs", "").replace("for", "").strip()
                speak(f"Searching LinkedIn jobs for {query}")
            else:
                query = output_text.replace("search", "").replace("linkedin", "").replace("for", "").strip()
                speak(f"Searching LinkedIn for {query}")
            
            search_platform("linkedin", query)
        
        else:
            speak("Which platform? Google, Instagram, or LinkedIn?")
    
    except Exception as e:
        print(f"Platform search error: {e}")
        try:
            speak("Search failed. Please try again.")
        except:
            pass
    finally:
        clear_file()
```

---

## 5. COMPARISON TABLE

| Feature | Google | Instagram | LinkedIn |
|---------|--------|-----------|----------|
| **Open** | `openweb("google")` | `openweb("instagram")` | `openweb("linkedin")` |
| **Search Method** | PyWhatKit | Manual/PyAutoGUI | URL/PyAutoGUI |
| **Login Required** | No | Yes* | Yes* |
| **Search Types** | General | Hashtag, Users, Location | People, Jobs, Companies |
| **URL Pattern** | `?q=` | `/search/?q=` | `/search/results/` |
| **Anti-Bot** | Low | High | Medium |
| **Results** | Instant | Instant | Instant |
| **Selenium Support** | Yes | Difficult | Yes |
| **Fastest Method** | PyWhatKit | URL | URL |

**\*Can work without login for basic search**

---

## 6. VOICE COMMAND EXAMPLES

### Google
```
"search google machine learning"
"google python tutorial"
"search web development frameworks"
"google how to learn programming"
```

### Instagram
```
"search instagram for #travel"
"instagram search #photography"
"find user on instagram elon"
"instagram search fashion"
```

### LinkedIn
```
"search linkedin for python developer"
"linkedin search jobs data scientist"
"find companies on linkedin google"
"linkedin search elon musk"
```

---

## 7. TROUBLESHOOTING

### Issue 1: PyWhatKit Not Finding Google
**Solution**: Use URL method instead
```python
webbrowser.open("https://www.google.com/search?q=query")
```

### Issue 2: Instagram Won't Load Search
**Solution**: Wait longer for page load
```python
time.sleep(5)  # Increase from 3
```

### Issue 3: LinkedIn Login Fails
**Solution**: Store credentials securely
```python
# Create config file
import json
config = {"email": "xxx@gmail.com", "password": "xxx"}
# Load from config instead of hardcoding
```

### Issue 4: PyAutoGUI Clicks Wrong Location
**Solution**: Find correct element coordinates
```python
# Use developer tools to inspect element
# Get exact pixel position
pyautogui.locateOnScreen('search_icon.png')
```

---

## 8. PERFORMANCE NOTES

- **Fastest**: Google URL method (instant)
- **Moderate**: Instagram manual search (3-5 seconds)
- **Slowest**: LinkedIn Selenium login (10-15 seconds)

---

## 9. SECURITY CONSIDERATIONS

1. **Never hardcode passwords** - Use environment variables or config files
2. **Instagram detection** - Use proper delays to avoid bot detection
3. **LinkedIn detection** - Use real user-agent strings
4. **API Rate Limits** - Don't spam searches rapidly

