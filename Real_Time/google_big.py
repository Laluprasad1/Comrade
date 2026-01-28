from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
import re
import time

# Try to import sumy for advanced summarization, fallback to simple method
try:
    from sumy.parsers.plaintext import PlaintextParser
    from sumy.nlp.tokenizers import Tokenizer
    from sumy.summarizers.lsa import LsaSummarizer
    SUMY_AVAILABLE = True
except ImportError:
    print("Warning: sumy not available. Using simple summarization.")
    SUMY_AVAILABLE = False


def _build_chrome_options(headless=True):
    """Build Chrome options for web scraping."""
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


def search_and_extract(query, max_sentences=9, timeout=15):
    """Search Google and extract text from first result.
    
    Args:
        query (str): Search query
        max_sentences (int): Maximum sentences to extract
        timeout (int): Page load timeout in seconds
    
    Returns:
        str: Extracted text from first result, or empty string on error
    """
    driver = None
    try:
        if not query or not query.strip():
            print("Error: Empty search query")
            return ""
        
        print(f"Deep search: {query}")
        
        # Initialize driver with Selenium Manager (no hardcoded path needed)
        chrome_options = _build_chrome_options(headless=True)
        driver = webdriver.Chrome(options=chrome_options)
        driver.set_page_load_timeout(timeout)
        
        # Open Google
        driver.get("https://www.google.com")
        time.sleep(1)
        
        # Find search box
        search_box = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "q"))
        )
        
        # Type and submit query
        search_box.send_keys(query)
        search_box.send_keys(Keys.RETURN)
        
        # Wait for results
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'div.g'))
        )
        time.sleep(1)
        
        # Find first result
        try:
            first_result = driver.find_element(By.CSS_SELECTOR, 'div.g')
            first_result_link = first_result.find_element(By.CSS_SELECTOR, 'a').get_attribute('href')
        except Exception as e:
            print(f"Error finding first result: {e}")
            return ""
        
        if not first_result_link or not first_result_link.startswith('http'):
            print("Invalid result link")
            return ""
        
        print(f"Visiting: {first_result_link[:80]}...")
        
        # Visit first result
        try:
            driver.get(first_result_link)
            time.sleep(2)
        except Exception as e:
            print(f"Error loading result page: {e}")
            return ""
        
        # Extract webpage content
        webpage_content = driver.page_source
        
        # Parse with BeautifulSoup
        soup = BeautifulSoup(webpage_content, 'html.parser')
        
        # Remove script and style tags
        for script in soup(["script", "style", "nav", "footer", "header"]):
            script.decompose()
        
        # Extract text from paragraphs
        paragraphs = soup.find_all('p')
        if not paragraphs:
            # Fallback to all text if no paragraphs
            webpage_text = soup.get_text(separator=' ', strip=True)
        else:
            webpage_text = ' '.join([p.get_text(strip=True) for p in paragraphs if p.get_text(strip=True)])
        
        if not webpage_text or len(webpage_text) < 50:
            print("Insufficient text extracted from webpage")
            return ""
        
        # Extract first N sentences
        sentences = re.split(r'(?<=[.!?])\s+', webpage_text)
        # Filter out very short "sentences" (likely noise)
        sentences = [s for s in sentences if len(s) > 20]
        
        result_text = '. '.join(sentences[:max_sentences])
        
        if result_text and not result_text.endswith('.'):
            result_text += '.'
        
        print(f"Extracted {len(sentences[:max_sentences])} sentences")
        return result_text
        
    except Exception as e:
        print(f"Search and extract error: {e}")
        return ""
        
    finally:
        if driver is not None:
            try:
                driver.quit()
            except Exception as e:
                print(f"Error closing driver: {e}")


def summarize_text(text, sentences_count=5):
    """Summarize text using sumy if available, otherwise simple truncation.
    
    Args:
        text (str): Text to summarize
        sentences_count (int): Number of sentences in summary
    
    Returns:
        str: Summarized text
    """
    try:
        if not text or not text.strip():
            return ""
        
        # If text is already short, return as-is
        sentences = re.split(r'(?<=[.!?])\s+', text)
        if len(sentences) <= sentences_count:
            return text
        
        # Use sumy if available
        if SUMY_AVAILABLE:
            try:
                parser = PlaintextParser.from_string(text, Tokenizer("english"))
                summarizer = LsaSummarizer()
                summary = summarizer(parser.document, sentences_count)
                result = ' '.join([str(sentence) for sentence in summary])
                if result:
                    return result
            except Exception as e:
                print(f"Sumy summarization failed: {e}")
        
        # Fallback: simple truncation to first N sentences
        print("Using simple sentence extraction")
        return '. '.join(sentences[:sentences_count]) + '.'
        
    except Exception as e:
        print(f"Summarization error: {e}")
        # Last resort: truncate to 500 chars
        return text[:500] + "..." if len(text) > 500 else text


def deep_search(query, extract_sentences=9, summary_sentences=5):
    """Perform deep web search: search Google, extract text, summarize.
    
    Args:
        query (str): Search query
        extract_sentences (int): Sentences to extract from webpage
        summary_sentences (int): Sentences in final summary
    
    Returns:
        str: Summarized result from first Google result, or error message
    """
    try:
        if not query or not query.strip():
            return "No search query provided."
        
        # Search and extract
        extracted_text = search_and_extract(query, max_sentences=extract_sentences)
        
        if not extracted_text:
            return "Could not extract information from search results."
        
        # Summarize
        summary_result = summarize_text(extracted_text, sentences_count=summary_sentences)
        
        if not summary_result:
            return "Could not summarize extracted information."
        
        return summary_result
        
    except Exception as e:
        print(f"Deep search error: {e}")
        return f"Search failed: {str(e)[:100]}"


# Legacy function for backward compatibility
def summary(text):
    """Legacy wrapper for summarize_text."""
    return summarize_text(text)