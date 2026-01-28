import requests
from TextToSpeech.Fast_DF_TTS import speak

# Multiple IP detection APIs (fallback if one fails)
IP_APIS = [
    'https://api64.ipify.org?format=json',      # Primary
    'https://api.my-ip.io/ip.json',             # Fallback 1
    'https://ipapi.co/json/',                   # Fallback 2
    'https://jsonip.com/',                      # Fallback 3
]

def find_my_ip(use_tts=False):
    """Find user's public IP address with multiple API fallbacks."""
    try:
        # Try each API in order
        for api_url in IP_APIS:
            try:
                print(f"[INFO] Trying IP detection from: {api_url.split('/')[2]}")
                
                # Make request with timeout
                response = requests.get(api_url, timeout=5)
                
                # Check status code
                if response.status_code != 200:
                    print(f"⚠ API returned status {response.status_code}, trying next...")
                    continue
                
                # Parse JSON
                data = response.json()
                
                # Extract IP based on API format
                ip_address = None
                if "ip" in data:
                    ip_address = data["ip"]
                elif "IP" in data:
                    ip_address = data["IP"]
                elif "query" in data:  # ipapi.co format
                    ip_address = data.get("ip") or data.get("query")
                
                # Validate IP format
                if ip_address:
                    # Basic IP validation (check if it looks like an IP)
                    if isinstance(ip_address, str) and len(ip_address) > 6:
                        print(f"✓ IP detected: {ip_address}")
                        
                        if use_tts:
                            try:
                                # Read IP in a user-friendly way
                                ip_parts = ip_address.split('.')
                                speak(f"Your IP address is {'.'.join(ip_parts)}")
                            except:
                                pass
                        
                        return ip_address
                
            except requests.exceptions.Timeout:
                print(f"⏱ Timeout from {api_url.split('/')[2]}, trying next...")
                continue
            except requests.exceptions.ConnectionError:
                print(f"🌐 Connection error from {api_url.split('/')[2]}, trying next...")
                continue
            except ValueError:
                print(f"⚠ JSON parse error from {api_url.split('/')[2]}, trying next...")
                continue
            except Exception as e:
                print(f"⚠ Error from {api_url.split('/')[2]}: {e}, trying next...")
                continue
        
        # All APIs failed
        print("✗ Could not detect IP address - all APIs failed")
        try:
            speak("Could not detect your IP address. Please check your internet connection.")
        except:
            pass
        return None
        
    except Exception as e:
        print(f"✗ Unexpected error in find_my_ip: {e}")
        try:
            speak("An error occurred while detecting your IP address.")
        except:
            pass
        return None

def get_my_ip():
    """User-friendly wrapper that speaks the IP."""
    try:
        speak("Finding your IP address...")
        ip = find_my_ip(use_tts=True)
        
        if ip:
            print(f"✓ Your IP: {ip}")
            return ip
        else:
            return None
            
    except Exception as e:
        print(f"✗ Error getting IP: {e}")
        try:
            speak("Could not retrieve your IP address.")
        except:
            pass
        return None

