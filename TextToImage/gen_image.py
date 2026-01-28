import requests
from PIL import Image
from io import BytesIO
import os
import time


def generate_image(prompt, output_filename="generated_image.png", show_image=True, timeout=60):
    """Generate image from text prompt using AI API.
    
    Args:
        prompt (str): Text description of image to generate
        output_filename (str): Path to save generated image
        show_image (bool): Whether to display image after generation
        timeout (int): Request timeout in seconds
    
    Returns:
        str: Path to saved image file, or None if generation failed
    """
    try:
        # Input validation
        if not prompt or not prompt.strip():
            print("Error: Empty prompt provided")
            return None
        
        prompt = prompt.strip()
        
        # Validate filename
        if not output_filename.endswith(('.png', '.jpg', '.jpeg')):
            output_filename += '.png'
        
        print(f"Generating image: '{prompt[:60]}{'...' if len(prompt) > 60 else ''}'")
        
        # API request
        url = 'https://api.airforce/v1/imagine2'
        params = {'prompt': prompt}
        
        response = requests.get(url, params=params, timeout=timeout)
        
        # Check response status
        if response.status_code != 200:
            print(f"Error: API returned status {response.status_code}")
            if response.status_code == 400:
                print("Invalid prompt or request format")
            elif response.status_code == 429:
                print("Rate limit exceeded. Try again later.")
            elif response.status_code == 500:
                print("Server error. Try again later.")
            return None
        
        # Validate response content
        if not response.content or len(response.content) < 100:
            print("Error: Invalid or empty response from API")
            return None
        
        # Check if response is actually an image
        content_type = response.headers.get('Content-Type', '')
        if not content_type.startswith('image/'):
            print(f"Warning: Unexpected content type: {content_type}")
        
        # Try to open as image
        try:
            image = Image.open(BytesIO(response.content))
        except Exception as e:
            print(f"Error: Response is not a valid image: {e}")
            return None
        
        # Get absolute path for saving
        output_path = os.path.abspath(output_filename)
        
        # Save image
        try:
            image.save(output_path)
            print(f"✓ Image saved: {output_path}")
        except Exception as e:
            print(f"Error saving image: {e}")
            return None
        
        # Show image if requested
        if show_image:
            try:
                image.show()
            except Exception as e:
                print(f"Warning: Could not display image: {e}")
                # Not a critical error, continue
        
        return output_path
        
    except requests.Timeout:
        print(f"Error: Request timed out after {timeout} seconds")
        return None
    except requests.ConnectionError:
        print("Error: Network connection failed")
        return None
    except requests.RequestException as e:
        print(f"Error: Network request failed: {e}")
        return None
    except Exception as e:
        print(f"Error: Image generation failed: {e}")
        import traceback
        traceback.print_exc()
        return None


def generate_and_save(prompt, filename="generated_image.png"):
    """Generate image and save without displaying.
    
    Args:
        prompt (str): Text description of image
        filename (str): Output filename
    
    Returns:
        bool: True if successful, False otherwise
    """
    result = generate_image(prompt, output_filename=filename, show_image=False)
    return result is not None


def generate_and_show(prompt):
    """Generate image, save, and display.
    
    Args:
        prompt (str): Text description of image
    
    Returns:
        str: Path to saved image, or None if failed
    """
    return generate_image(prompt, show_image=True)
