import requests
from TextToSpeech.Fast_DF_TTS import speak

# Fallback advice if API fails
FALLBACK_ADVICE = [
    "Take a deep breath and focus on what you can control.",
    "Remember to take breaks and recharge your batteries.",
    "Be kind to yourself today.",
    "Small steps lead to big changes.",
    "It's okay to ask for help when you need it.",
    "Your effort today will pay off tomorrow.",
    "Focus on progress, not perfection.",
]

def get_random_advice():
    """Fetch random advice from adviceslip.com API."""
    try:
        # Make request with timeout
        response = requests.get("https://api.adviceslip.com/advice", timeout=5)
        
        # Check if request was successful
        if response.status_code != 200:
            print(f"✗ API error: Status code {response.status_code}")
            return None
        
        # Parse JSON response
        data = response.json()
        
        # Validate response structure
        if "slip" not in data:
            print("✗ Unexpected API response: 'slip' key not found")
            return None
        
        if "advice" not in data["slip"]:
            print("✗ Unexpected API response: 'advice' key not found")
            return None
        
        advice = data["slip"]["advice"]
        
        # Validate advice is not empty
        if not advice or not isinstance(advice, str):
            print("✗ Invalid advice format")
            return None
        
        print(f"✓ Advice fetched: {advice}")
        return advice
        
    except requests.exceptions.Timeout:
        print("✗ API request timed out")
        return None
        
    except requests.exceptions.ConnectionError:
        print("✗ Connection error: Could not reach the API")
        return None
        
    except ValueError:
        print("✗ JSON parsing error")
        return None
        
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return None

def tell_advice():
    """Fetch and speak random advice to the user."""
    try:
        speak("Let me share some advice with you...")
        
        # Try to fetch from API
        advice = get_random_advice()
        
        # Use fallback if API fails
        if advice is None:
            import random
            advice = random.choice(FALLBACK_ADVICE)
            print(f"✓ Using fallback advice: {advice}")
            speak("Here is some advice: " + advice)
            return True
        
        speak(advice)
        return True
        
    except Exception as e:
        print(f"✗ Error telling advice: {e}")
        try:
            speak("Could not retrieve advice at this time.")
        except:
            pass
        return False
