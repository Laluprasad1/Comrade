import os
from TextToSpeech.Fast_DF_TTS import speak

# File type mappings - single source of truth
FILE_EXTENSIONS = {
    "python": ".py",
    "java": ".java",
    "text": ".txt",
    "html": ".html",
    "css": ".css",
    "javascript": ".js",
    "json": ".json",
    "xml": ".xml",
    "csv": ".csv",
    "markdown": ".md",
    "yaml": ".yaml",
    "image": ".jpg",
    "video": ".mp4",
    "audio": ".mp3",
    "pdf": ".pdf",
    "word": ".docx",
    "excel": ".xlsx",
    "powerpoint": ".pptx",
    "zip": ".zip",
    "tar": ".tar",
}

def get_file_extension(text):
    """Extract file extension from text using lookup dictionary."""
    text_lower = text.lower()
    
    # Search for file type keywords
    for file_type, extension in FILE_EXTENSIONS.items():
        if f"{file_type} file" in text_lower:
            print(f"✓ Detected file type: {file_type} ({extension})")
            return extension
    
    print("⚠ No recognized file type found, using default .txt")
    return ".txt"

def extract_filename(text):
    """Extract filename from text after removing keywords."""
    text_lower = text.lower()
    
    # Clean up the text by removing keywords
    keywords = [
        "create", "file", "named", "with name", "called", "as",
        "python", "java", "text", "html", "css", "javascript",
        "json", "xml", "csv", "markdown", "yaml", "image", "video",
        "audio", "pdf", "word", "excel", "powerpoint", "zip", "tar"
    ]
    
    cleaned_text = text_lower
    for keyword in keywords:
        cleaned_text = cleaned_text.replace(f"{keyword} file", "")
        cleaned_text = cleaned_text.replace(keyword, "")
    
    # Remove extra spaces and strip
    filename = " ".join(cleaned_text.split()).strip()
    
    return filename

def is_valid_filename(filename):
    """Check if filename is valid on Windows."""
    if not filename:
        return False
    
    # Invalid characters on Windows
    invalid_chars = '<>:"|?*'
    for char in invalid_chars:
        if char in filename:
            return False
    
    # Check reserved names (Windows)
    reserved_names = ['CON', 'PRN', 'AUX', 'NUL', 'COM1', 'COM2', 'LPT1', 'LPT2']
    if filename.upper() in reserved_names:
        return False
    
    return True

def create_file(text):
    """Create a file with specified type and optional name."""
    try:
        # Step 1: Get file extension
        extension = get_file_extension(text)
        
        # Step 2: Extract filename
        filename = extract_filename(text)
        
        # Step 3: Validate or use default
        if filename and is_valid_filename(filename):
            full_path = f"{filename}{extension}"
        else:
            if filename:
                print(f"⚠ Invalid filename: {filename}, using default")
                try:
                    speak(f"Invalid filename: {filename}. Using default name instead.")
                except:
                    pass
            full_path = f"new_file{extension}"
        
        # Step 4: Check if file already exists
        if os.path.exists(full_path):
            print(f"⚠ File already exists: {full_path}")
            try:
                speak(f"File {full_path} already exists.")
            except:
                pass
            return False
        
        # Step 5: Create the file
        with open(full_path, "w") as f:
            pass  # Create empty file
        
        print(f"✓ File created successfully: {full_path}")
        try:
            speak(f"File created successfully: {full_path}")
        except:
            pass
        return True
        
    except PermissionError:
        print(f"✗ Permission denied: Cannot create file")
        try:
            speak("Permission denied. Cannot create file in this location.")
        except:
            pass
        return False
        
    except FileNotFoundError:
        print(f"✗ Invalid path: Directory not found")
        try:
            speak("Invalid path. The directory does not exist.")
        except:
            pass
        return False
        
    except Exception as e:
        print(f"✗ Error creating file: {e}")
        try:
            speak(f"Could not create file. Error: {str(e)[:50]}")
        except:
            pass
        return False

