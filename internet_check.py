import requests


def is_Online(url="https://www.google.com", timeout=5):
    """Check if internet connection is available by sending HTTP request.
    
    Args:
        url (str): URL to check connectivity (default: Google)
        timeout (int): Request timeout in seconds
    
    Returns:
        bool: True if online (status 2xx), False if offline or error
    """
    try:
        response = requests.get(url, timeout=timeout)
        return response.status_code >= 200 and response.status_code < 300
    except requests.ConnectionError:
        return False
    except requests.Timeout:
        return False
    except requests.RequestException:
        return False
    except Exception:
        return False


def check_internet(verbose=False):
    """Check internet connectivity with optional verbose output.
    
    Args:
        verbose (bool): Whether to print status messages
    
    Returns:
        bool: True if online, False if offline
    """
    try:
        # Try Google first
        online = is_Online("https://www.google.com", timeout=5)
        
        if not online:
            # Fallback: try Cloudflare DNS
            online = is_Online("https://1.1.1.1", timeout=3)
        
        if verbose:
            if online:
                print("✓ Internet connection: Online")
            else:
                print("✗ Internet connection: Offline")
        
        return online
        
    except Exception as e:
        if verbose:
            print(f"✗ Internet check error: {e}")
        return False
    



    