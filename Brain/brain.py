# from webscout import PhindSearch as brain


# ai = brain(
#     is_conversation=True,
#     max_tokens=800,
#     timeout=30,
#     intro='J.A.R.V.I.S',
#     filepath=r"C:\Users\chatu\Desktop\J.A.R.V.I.S\chat_hystory.txt",
#     update_file=True,
#     proxies={},
#     history_offset=10250,
#     act=None,
# )

# def Main_Brain(text):
#     r = ai.chat(text)
#     return r 

from webscout import LLMChat
import os
import time

# Get absolute path to chat history file
CHAT_HISTORY_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "chat_hystory.txt"
)

# Initialize once and reuse (conversation persists)
try:
    ai = LLMChat(
        is_conversation=True,
        max_tokens=50,  # Short, concise responses
        timeout=30,
        intro='J.A.R.V.I.S - Your AI Assistant',
        filepath=CHAT_HISTORY_PATH,
        update_file=True,
        proxies={},
        history_offset=10250,
        act="CRITICAL: You are JARVIS. Maximum 15 words per response. For greetings, use 2-3 words: 'Hello!' or 'Hi there!'. NEVER say 'I'm not sure', 'Can you rephrase', or 'I don't understand'. If you don't know, say NOTHING or respond with relevant info. Be conversational and brief.",
    )
    print(f"LLM initialized successfully. History: {CHAT_HISTORY_PATH}")
except Exception as e:
    print(f"LLM initialization warning: {e}")
    ai = None

def Main_Brain(text, retry_count=2):
    """Generate conversational AI response with aggressive brevity.
    
    Args:
        text (str): User input text
        retry_count (int): Number of retry attempts on failure
    
    Returns:
        str: Brief AI response (max 80 chars, ~15 words)
    """
    global ai
    
    if not text or not text.strip():
        return "I'm listening."
    
    # Retry logic for transient failures
    for attempt in range(retry_count + 1):
        try:
            # Re-initialize if AI wasn't created
            if ai is None:
                ai = LLMChat(
                    is_conversation=True,
                    max_tokens=50,
                    timeout=30,
                    intro='J.A.R.V.I.S - Your AI Assistant',
                    filepath=CHAT_HISTORY_PATH,
                    update_file=True,
                    proxies={},
                    history_offset=10250,
                    act="CRITICAL: You are JARVIS. Maximum 15 words per response. For greetings, use 2-3 words: 'Hello!' or 'Hi there!'. NEVER say 'I'm not sure', 'Can you rephrase', or 'I don't understand'. If you don't know, say NOTHING or respond with relevant info. Be conversational and brief.",
                )
            
            # Get response from LLM
            response = ai.chat(text)
            
            # Filter out unwanted responses
            if response and response.strip():
                lower_response = response.lower()
                # Block annoying phrases
                blocked_phrases = [
                    "not sure what you meant",
                    "can you rephrase",
                    "i don't understand",
                    "could you clarify",
                    "what do you mean"
                ]
                
                # If response contains blocked phrase, return empty
                if any(phrase in lower_response for phrase in blocked_phrases):
                    return ""
            
            if not response or not response.strip():
                return ""
            
            # Aggressive truncate: max 80 chars (~15 words)
            if len(response) > 80:
                # Cut at sentence boundary if possible
                sentences = response.split('. ')
                if sentences and len(sentences[0]) > 0:
                    response = sentences[0]
                    if not response.endswith(('.', '!', '?')):
                        response += '.'
                
                # Still too long? Hard cut
                if len(response) > 80:
                    response = response[:77] + "..."
            
            return response.strip()
            
        except Exception as e:
            print(f"LLM error (attempt {attempt + 1}/{retry_count + 1}): {e}")
            
            # Last attempt failed
            if attempt == retry_count:
                # Return polite error message
                if "timeout" in str(e).lower():
                    return "Sorry, thinking too long."
                elif "connection" in str(e).lower() or "network" in str(e).lower():
                    return "Network issue. Try again."
                else:
                    return "Sorry, I'm having trouble."
            
            # Wait before retry
            time.sleep(0.5)
    
    return "Sorry, I'm having trouble."

