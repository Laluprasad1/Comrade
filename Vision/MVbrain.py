import requests
import json
import base64
import cv2
import os
import time


def capture_image_and_save(image_path="captured_image.png", camera_source=0, timeout_ms=3000):
    """Capture image from laptop camera or IP camera and save to file.
    
    Args:
        image_path (str): Path to save captured image
        camera_source (int or str): Camera index (0 for laptop) or IP camera URL
        timeout_ms (int): Connection timeout in milliseconds
    
    Returns:
        bool: True if image captured successfully, False otherwise
    """
    cap = None
    try:
        # Determine camera type
        if isinstance(camera_source, int):
            print(f"Connecting to laptop camera (index {camera_source})...")
            cap = cv2.VideoCapture(camera_source)
            
            # Wait for laptop camera to initialize
            timeout_sec = timeout_ms / 1000
            start_time = time.time()
            while not cap.isOpened():
                if time.time() - start_time > timeout_sec:
                    print(f"Error: Camera initialization timed out after {timeout_sec} seconds")
                    return False
                time.sleep(0.1)
            
            # Give laptop camera time to warm up
            time.sleep(0.5)
            
        else:
            print(f"Connecting to IP camera: {camera_source}")
            os.environ['OPENCV_FFMPEG_CAPTURE_OPTIONS'] = f'timeout;{timeout_ms * 1000}'
            cap = cv2.VideoCapture(camera_source, cv2.CAP_FFMPEG)
            cap.set(cv2.CAP_PROP_OPEN_TIMEOUT_MSEC, timeout_ms)
            cap.set(cv2.CAP_PROP_READ_TIMEOUT_MSEC, timeout_ms)

        if not cap.isOpened():
            print(f"Error: Could not connect to camera")
            return False

        # Capture a single frame
        print("Capturing frame...")
        ret, frame = cap.read()

        if not ret or frame is None:
            print("Error: Could not read frame from camera")
            return False
        
        # Validate frame
        if frame.size == 0:
            print("Error: Empty frame captured")
            return False
        
        # Save the image in PNG format
        success = cv2.imwrite(image_path, frame)
        
        if success:
            print(f"✓ Image saved: {image_path}")
            return True
        else:
            print("Error: Failed to save image")
            return False
            
    except Exception as e:
        print(f"Camera capture error: {e}")
        return False
        
    finally:
        if cap is not None:
            try:
                cap.release()
            except:
                pass
        try:
            cv2.destroyAllWindows()
        except:
            pass


def encode_image_to_base64(image_path):
    """Encode an image file to Base64 string.
    
    Args:
        image_path (str): Path to image file
    
    Returns:
        str: Base64 encoded image string, or None if encoding failed
    """
    try:
        if not os.path.exists(image_path):
            print(f"Error: Image file not found: {image_path}")
            return None
        
        # Check file size (avoid huge files)
        file_size = os.path.getsize(image_path)
        if file_size > 10 * 1024 * 1024:  # 10 MB limit
            print(f"Error: Image file too large: {file_size / 1024 / 1024:.2f} MB")
            return None
        
        with open(image_path, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode('utf-8')
        
        print(f"✓ Image encoded: {len(encoded_string)} bytes")
        return encoded_string
        
    except Exception as e:
        print(f"Image encoding error: {e}")
        return None


def mobile_vision_brain(encoded_image, prompt="What do you see in this image?", timeout=30):
    """Send encoded image to AI vision API for analysis.
    
    Args:
        encoded_image (str): Base64 encoded image
        prompt (str): Question/prompt for the AI
        timeout (int): API request timeout in seconds
    
    Returns:
        str: AI response describing the image, or None if request failed
    """
    try:
        if not encoded_image:
            print("Error: No encoded image provided")
            return None
        
        print(f"Analyzing image with AI (prompt: '{prompt[:50]}...')")
        
        url = "https://api.deepinfra.com/v1/openai/chat/completions"

        headers = {
            "accept": "text/event-stream",
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36",
            "x-deepinfra-source": "model-embed",
            "content-type": "application/json"
        }

        payload = {
            "model": "llava-hf/llava-1.5-7b-hf",
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{encoded_image}"
                            }
                        },
                        {
                            "type": "text",
                            "text": prompt
                        }
                    ]
                }
            ]
        }

        # Make the POST request with timeout
        response = requests.post(url, headers=headers, json=payload, timeout=timeout)

        # Check if the request was successful
        if response.status_code == 200:
            try:
                data = response.json()
                answer = data['choices'][0]['message']['content']
                print(f"✓ AI response: {answer[:100]}...")
                return answer
            except (KeyError, IndexError, json.JSONDecodeError) as e:
                print(f"Error parsing API response: {e}")
                return None
        else:
            print(f"Error: API request failed with status code {response.status_code}")
            
            # Provide specific error messages
            if response.status_code == 400:
                print("Invalid request format or image")
            elif response.status_code == 401:
                print("Authentication failed")
            elif response.status_code == 429:
                print("Rate limit exceeded")
            elif response.status_code == 500:
                print("Server error")
            
            return None
            
    except requests.Timeout:
        print(f"Error: API request timed out after {timeout} seconds")
        return None
    except requests.ConnectionError:
        print("Error: Network connection failed")
        return None
    except requests.RequestException as e:
        print(f"Error: API request failed: {e}")
        return None
    except Exception as e:
        print(f"Vision processing error: {e}")
        return None


def analyze_camera_view(prompt="What do you see in this image?", 
                        camera_source=0,
                        cleanup=True):
    """Capture image from camera and analyze with AI vision.
    
    Args:
        prompt (str): Question for the AI about the image
        camera_source (int or str): Camera index (0 for laptop) or IP camera URL
        cleanup (bool): Whether to delete captured image after analysis
    
    Returns:
        str: AI description of the image, or error message if failed
    """
    image_path = "captured_image.png"
    
    try:
        # Capture image
        if not capture_image_and_save(image_path, camera_source):
            return "Failed to capture image from camera."
        
        # Encode image
        encoded_image = encode_image_to_base64(image_path)
        if not encoded_image:
            return "Failed to encode captured image."
        
        # Analyze with AI
        result = mobile_vision_brain(encoded_image, prompt)
        
        if not result:
            return "Failed to analyze image with AI."
        
        return result
        
    except Exception as e:
        print(f"Error in analyze_camera_view: {e}")
        return f"Error: {str(e)}"
        
    finally:
        # Cleanup temporary image file
        if cleanup and os.path.exists(image_path):
            try:
                os.remove(image_path)
                print(f"Cleaned up: {image_path}")
            except Exception as e:
                print(f"Warning: Could not delete {image_path}: {e}")



