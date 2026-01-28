import requests
from bs4 import BeautifulSoup
import time

# Try to import NLTK, but don't fail if unavailable
try:
    from nltk.tokenize import sent_tokenize
    from nltk.corpus import stopwords
    from nltk import download
    import nltk
    
    # Check if resources are available, download only if needed
    try:
        nltk.data.find('tokenizers/punkt')
    except LookupError:
        print("Downloading NLTK punkt...")
        download('punkt', quiet=True)
    
    try:
        nltk.data.find('corpora/stopwords')
    except LookupError:
        print("Downloading NLTK stopwords...")
        download('stopwords', quiet=True)
    
    NLTK_AVAILABLE = True
except ImportError:
    print("Warning: NLTK not available. Summarization will use simple truncation.")
    NLTK_AVAILABLE = False

def get_search_results(query, max_results=2, timeout=10):
    """Search Google and extract results with error handling.
    
    Args:
        query (str): Search query
        max_results (int): Maximum number of results to return
        timeout (int): Request timeout in seconds
    
    Returns:
        list: List of dicts with 'title', 'snippet', 'link' keys, or empty list on error
    """
    try:
        if not query or not query.strip():
            print("Error: Empty search query")
            return []
        
        query = query.strip().replace(' ', '+')
        url = f"https://www.google.com/search?q={query}"

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        
        print(f"Searching Google for: {query.replace('+', ' ')}")
        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')
        results = []

        # Try to find search result containers (Google's class names can change)
        result_divs = soup.find_all('div', class_='tF2Cxc')
        
        if not result_divs:
            # Fallback: try alternative class names
            result_divs = soup.find_all('div', class_='g')
        
        for g in result_divs[:max_results]:
            try:
                # Find title
                title_elem = g.find('h3')
                if not title_elem:
                    continue
                title = title_elem.text.strip()
                
                # Find snippet
                snippet_elem = g.find('div', class_='VwiC3b')
                if not snippet_elem:
                    # Fallback: look for any div with text
                    snippet_elem = g.find('div', {'data-sncf': '1'})
                if not snippet_elem:
                    snippet_elem = g.find('span', class_='aCOpRe')
                
                snippet = snippet_elem.text.strip() if snippet_elem else ""
                
                # Find link
                link_elem = g.find('a')
                if not link_elem or 'href' not in link_elem.attrs:
                    continue
                link = link_elem['href']
                
                # Only add if we have meaningful content
                if title and len(snippet) > 30:
                    results.append({
                        "title": title,
                        "snippet": snippet,
                        "link": link
                    })
            except Exception as e:
                print(f"Warning: Failed to parse result: {e}")
                continue
        
        if not results:
            print("No results found. Google's HTML structure may have changed.")
        
        return results
        
    except requests.Timeout:
        print(f"Error: Search timed out after {timeout} seconds")
        return []
    except requests.RequestException as e:
        print(f"Error: Network request failed: {e}")
        return []
    except Exception as e:
        print(f"Error: Search failed: {e}")
        return []

def summarize_text(text, max_sentences=2):
    """Summarize text using NLTK if available, otherwise simple truncation.
    
    Args:
        text (str): Text to summarize
        max_sentences (int): Maximum sentences in summary
    
    Returns:
        str: Summarized text
    """
    try:
        if not text or not text.strip():
            return ""
        
        # If NLTK unavailable, use simple truncation
        if not NLTK_AVAILABLE:
            words = text.split()
            if len(words) <= 50:
                return text
            return ' '.join(words[:50]) + "..."
        
        # NLTK-based summarization
        sentences = sent_tokenize(text)
        
        # If text is already short, return as-is
        if len(sentences) <= max_sentences:
            return text
        
        stop_words = set(stopwords.words("english"))

        # Rank sentences based on the number of significant words they contain
        ranked_sentences = {}
        for i, sentence in enumerate(sentences):
            words = sentence.split()
            rank = sum(1 for word in words if word.lower() not in stop_words)
            ranked_sentences[i] = rank

        # Extract the top N ranked sentences as the summary
        top_sentences = sorted(ranked_sentences, key=ranked_sentences.get, reverse=True)[:max_sentences]
        summary = " ".join([sentences[i] for i in sorted(top_sentences)])

        return summary
        
    except Exception as e:
        print(f"Warning: Summarization failed: {e}")
        # Fallback to simple truncation
        words = text.split()
        if len(words) <= 50:
            return text
        return ' '.join(words[:50]) + "..."

def search_and_summarize(query, max_results=2, max_sentences=2):
    """Search Google and return summarized results.
    
    Args:
        query (str): Search query
        max_results (int): Maximum number of results
        max_sentences (int): Maximum sentences per summary
    
    Returns:
        list: List of dicts with 'title', 'link', 'snippet', 'summary' keys
    """
    try:
        search_results = get_search_results(query, max_results=max_results)
        
        if not search_results:
            return []
        
        # Add summaries
        for result in search_results:
            result['summary'] = summarize_text(result['snippet'], max_sentences=max_sentences)
        
        return search_results
        
    except Exception as e:
        print(f"Error in search_and_summarize: {e}")
        return []

def main():
    """Interactive command-line interface."""
    try:
        query = input("Enter your search query: ").strip()
        
        if not query:
            print("Error: No query provided")
            return
        
        search_results = search_and_summarize(query, max_results=2, max_sentences=2)
        
        if not search_results:
            print("\nNo results found or search failed.")
            return
        
        print("\n" + "="*70)
        print("SEARCH RESULTS")
        print("="*70 + "\n")
        
        for idx, result in enumerate(search_results):
            print(f"Result {idx + 1}:")
            print(f"  Title:   {result['title']}")
            print(f"  URL:     {result['link']}")
            print(f"  Snippet: {result['snippet'][:100]}...")
            print(f"  Summary: {result['summary']}")
            print()
        
        print("="*70)
        
    except KeyboardInterrupt:
        print("\n\nSearch cancelled by user.")
    except Exception as e:
        print(f"\nError: {e}")

if __name__ == "__main__":
    main()
