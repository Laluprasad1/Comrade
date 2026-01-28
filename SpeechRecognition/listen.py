from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import os
import time
import atexit

# Global driver variable
driver = None
website = "https://allorizenproject1.netlify.app/"
# Use os.path.join for cross-platform compatibility
Recog_File = os.path.join(os.getcwd(), "input.txt")

# Pause/Resume flag
listen_paused = False

def _build_options(headless: bool = True) -> Options:
    """Build Chrome options with speech recognition support.
    
    Args:
        headless (bool): Whether to run in headless mode
    
    Returns:
        Options: Configured Chrome options
    """
    chrome_options = Options()
    chrome_options.add_argument("--use-fake-ui-for-media-stream")
    if headless:
        chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("--disable-software-rasterizer")
    chrome_options.add_argument("--no-first-run")
    chrome_options.add_argument("--no-default-browser-check")
    chrome_options.add_argument("--disable-features=VizDisplayCompositor")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    # Suppress console logs
    chrome_options.add_argument("--log-level=3")
    chrome_options.add_experimental_option('excludeSwitches', ['enable-logging'])
    return chrome_options


def initialize_driver():
    """Initialize Chrome driver with proper configuration using Selenium Manager.
    
    Attempts headless mode first, falls back to non-headless if renderer fails.
    
    Returns:
        WebDriver or None: Initialized Chrome driver, or None if initialization fails
    """
    global driver
    if driver is not None:
        return driver

    # Attempt headless first, then retry without headless if renderer fails
    for headless in (True, False):
        try:
            print(f"Initializing Chrome (headless={headless})...")
            options = _build_options(headless=headless)
            driver = webdriver.Chrome(options=options)
            driver.set_page_load_timeout(15)
            driver.get(website)
            print(f"✓ Speech recognition ready (headless={headless})")
            return driver
        except Exception as e:
            print(f"✗ Chrome initialization failed (headless={headless}): {str(e)[:100]}")
            try:
                if driver is not None:
                    driver.quit()
            except Exception:
                pass
            driver = None

    print("⚠ Continuing without speech recognition (Chrome unavailable)")
    return None


def cleanup_driver():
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
atexit.register(cleanup_driver)


def listen(max_iterations: int = None):
    """Listen for speech input and write to input.txt file.
    
    Args:
        max_iterations (int, optional): Max listening loops before timeout. None = infinite.
    
    Returns:
        bool: True if listening completed normally, False if failed to initialize
    """
    global driver
    
    try:
        # Initialize driver if not already done
        if driver is None:
            driver = initialize_driver()
        
        # If driver initialization failed, skip speech recognition
        if driver is None:
            print("⚠ Speech recognition not available. Use text input or check Chrome installation.")
            return False
        
        # Wait for start button
        start_button = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.ID, 'startButton'))
        )
        start_button.click()
        print("🎤 Listening...")
        
        output_text = ""
        is_second_click = False
        iteration_count = 0
        
        while True:
            # Check if paused - if so, stop listening temporarily
            if listen_paused:
                print("⏸ Listening paused")
                # Keep checking pause status without processing audio
                time.sleep(0.5)
                continue
            
            # Check max iterations
            if max_iterations is not None:
                iteration_count += 1
                if iteration_count > max_iterations:
                    print(f"Reached max iterations ({max_iterations}). Stopping listen loop.")
                    break
            
            # Get current output
            try:
                output_element = WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.ID, 'output'))
                )
                current_text = output_element.text.strip()
            except Exception as e:
                print(f"Error getting output element: {e}")
                time.sleep(1)
                continue
            
            # Track button state
            if "Start Listening" in start_button.text and is_second_click:
                if output_text:
                    is_second_click = False
            elif "Listening..." in start_button.text:
                is_second_click = True
            
            # Write to file if text changed (only if not paused)
            if current_text != output_text and current_text and not listen_paused:
                output_text = current_text
                try:
                    with open(Recog_File, "w", encoding="utf-8") as file:
                        file.write(output_text.lower())
                    print(f"User: {output_text}")
                except Exception as e:
                    print(f"Error writing to file: {e}")
            
            # Small delay to prevent CPU spinning
            time.sleep(0.1)
            
    except KeyboardInterrupt:
        print("\n⚠ Process interrupted by user (Ctrl+C)")
        return True
    except Exception as e:
        print(f"❌ An error occurred in listen(): {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        # Note: Driver cleanup happens via atexit, not here
        # This allows driver to persist between listen() calls
        pass
    
    return True