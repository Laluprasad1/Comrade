import requests
from TextToSpeech.Fast_DF_TTS import speak

def get_random_joke():
    """Fetch a random joke from icanhazdadjoke.com API."""
    try:
        headers = {
            'Accept': 'application/json'
        }
        
        # Add timeout to prevent hanging
        response = requests.get("https://icanhazdadjoke.com/", headers=headers, timeout=5)
        
        # Check if request was successful
        if response.status_code != 200:
            print(f"✗ API error: Status code {response.status_code}")
            return None
        
        # Parse JSON response
        data = response.json()
        
        # Verify joke key exists
        if "joke" not in data:
            print("✗ Unexpected API response format")
            return None
        
        joke = data["joke"]
        print(f"✓ Joke fetched: {joke}")
        return joke
        
    except requests.exceptions.Timeout:
        print("✗ API request timed out")
        try:
            speak("The joke service is taking too long. Please try again.")
        except:
            pass
        return None
        
    except requests.exceptions.ConnectionError:
        print("✗ Connection error: Could not reach the API")
        try:
            speak("I could not connect to the joke service. Please check your internet.")
        except:
            pass
        return None
        
    except ValueError:
        print("✗ JSON parsing error")
        try:
            speak("Could not parse the joke data.")
        except:
            pass
        return None
        
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        try:
            speak("Could not retrieve a joke at this time.")
        except:
            pass
        return None

def tell_joke():
    """Fetch and speak a random joke."""
    try:
        speak("Let me think of a funny joke for you...")
        joke = get_random_joke()
        
        if joke:
            speak(joke)
            return True
        else:
            speak("I could not retrieve a joke. Please try again later.")
            return False
            
    except Exception as e:
        print(f"Error telling joke: {e}")
        return False
