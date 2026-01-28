from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import re
import time
import atexit

# Global driver variable (lazy initialization)
driver = None


def _build_chrome_options(headless=True):
    """Build Chrome options for Google search."""
    chrome_options = Options()
    if headless:
        chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--log-level=3")
    chrome_options.add_experimental_option('excludeSwitches', ['enable-logging'])
    return chrome_options


def _initialize_driver():
    """Initialize Chrome driver with Selenium Manager (lazy initialization)."""
    global driver
    
    if driver is not None:
        return driver
    
    try:
        print("Initializing Chrome for quick search...")
        chrome_options = _build_chrome_options(headless=True)
        driver = webdriver.Chrome(options=chrome_options)
        driver.set_page_load_timeout(15)
        driver.get("https://www.google.com")
        time.sleep(1)
        print("✓ Quick search ready")
        return driver
    except Exception as e:
        print(f"✗ Chrome initialization failed: {e}")
        return None


def _cleanup_driver():
    """Cleanup Chrome driver on exit."""
    global driver
    if driver is not None:
        try:
            print("Closing Chrome driver...")
            driver.quit()
            driver = None
        except Exception as e:
            print(f"Error closing driver: {e}")


# Register cleanup on exit
atexit.register(_cleanup_driver)


def search_brain(query, max_sentences=10):
    """Search Google and extract text from first result snippet (no page visit).
    
    Args:
        query (str): Search query
        max_sentences (int): Maximum sentences to extract from snippet
    
    Returns:
        str: Extracted text from first Google result, or error message
    """
    global driver
    
    try:
        # Input validation
        if not query or not query.strip():
            return "No search query provided."
        
        query = query.strip()
        
        # Initialize driver if needed
        if driver is None:
            driver = _initialize_driver()
        
        if driver is None:
            return "Search unavailable (Chrome not initialized)."
        
        # Find search box
        try:
            search_box = driver.find_element(By.NAME, "q")
        except Exception as e:
            print(f"Error finding search box: {e}")
            # Try to reload Google
            try:
                driver.get("https://www.google.com")
                time.sleep(1)
                search_box = driver.find_element(By.NAME, "q")
            except Exception as e2:
                print(f"Failed to reload Google: {e2}")
                return "Search box not found."
        
        # Clear and type query
        search_box.clear()
        search_box.send_keys(query)
        search_box.send_keys(Keys.RETURN)
        
        # Wait for results
        driver.implicitly_wait(5)
        time.sleep(1)
        
        # Find first result
        try:
            first_result = driver.find_element(By.CSS_SELECTOR, 'div.g')
        except Exception as e:
            print(f"No search results found: {e}")
            return f"No results found for '{query}'."
        
        # Extract text from first result
        first_result_text = first_result.text.strip()
        
        if not first_result_text:
            return "No text found in search results."
        
        # Split into sentences
        sentences = re.split(r'(?<=[.!?])\s+', first_result_text)
        
        # Filter out sentences with links and dates
        filtered_sentences = []
        for sentence in sentences:
            # Skip if contains URL
            if re.search(r'https?://\S+', sentence):
                continue
            # Skip if contains date pattern (e.g., "23 Jan 2026")
            if re.search(r'\d{1,2}\s+[A-Za-z]+\s+\d{4}', sentence):
                continue
            # Skip very short sentences (likely noise)
            if len(sentence.strip()) < 10:
                continue
            filtered_sentences.append(sentence.strip())
        
        if not filtered_sentences:
            # Fallback: return first few sentences without filtering
            filtered_sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
        
        # Join sentences
        result_text = '. '.join(filtered_sentences[:max_sentences])
        
        # Clean up known artifacts
        result_text = result_text.replace("Featured snippet from the web", "")
        result_text = result_text.replace("...", "")
        result_text = result_text.strip()
        
        # Ensure proper ending
        if result_text and not result_text.endswith(('.', '!', '?')):
            result_text += '.'
        
        if not result_text:
            return "Could not extract meaningful information."
        
        print(f"Quick search result: {len(filtered_sentences[:max_sentences])} sentences")
        return result_text
        
    except Exception as e:
        print(f"Search error: {e}")
        import traceback
        traceback.print_exc()
        return f"Search failed: {str(e)[:100]}"


def quick_search(query):
    """Alias for search_brain() for clearer naming."""
    return search_brain(query)