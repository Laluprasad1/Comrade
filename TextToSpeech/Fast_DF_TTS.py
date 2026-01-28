import requests  # pip install requests
from playsound import playsound  # pip install playsound==1.2.2
import os
import tempfile
from io import BytesIO
from typing import Union, Tuple, Optional
import sys
import time
import threading
import subprocess
import warnings

# Suppress pydub ffmpeg warning
warnings.filterwarnings('ignore', message='Couldn\'t find ffmpeg or avconv')

# Optional: better MP3 playback via pydub
try:
    def _pick_first_existing(paths):
        for p in paths:
            if p and os.path.isfile(p):
                return p
        return None

    # Priority 1: explicit env overrides
    ffmpeg_env = os.getenv("FFMPEG_BIN")
    ffprobe_env = os.getenv("FFPROBE_BIN")

    # Priority 2: common install locations on Windows
    candidates_ffmpeg = [
        ffmpeg_env,
        r"C:\Program Files\ffmpeg\bin\ffmpeg.exe",
        r"C:\Program Files (x86)\ffmpeg\bin\ffmpeg.exe",
        r"C:\ffmpeg\bin\ffmpeg.exe",
    ]
    candidates_ffprobe = [
        ffprobe_env,
        r"C:\Program Files\ffmpeg\bin\ffprobe.exe",
        r"C:\Program Files (x86)\ffmpeg\bin\ffprobe.exe",
        r"C:\ffmpeg\bin\ffprobe.exe",
    ]

    # Priority 3: WinGet local package (Gyan.FFmpeg) if present
    try:
        la = os.getenv("LOCALAPPDATA")
        if la:
            base = os.path.join(la, "Microsoft", "WinGet", "Packages")
            if os.path.isdir(base):
                for d in os.listdir(base):
                    if "FFmpeg" in d or "ffmpeg" in d:
                        # Check subdirectories for ffmpeg-x.x.x-full_build
                        pkg_dir = os.path.join(base, d)
                        for subdir in os.listdir(pkg_dir):
                            if "ffmpeg" in subdir.lower():
                                bin_dir = os.path.join(pkg_dir, subdir, "bin")
                                if os.path.isdir(bin_dir):
                                    candidates_ffmpeg.insert(0, os.path.join(bin_dir, "ffmpeg.exe"))
                                    candidates_ffprobe.insert(0, os.path.join(bin_dir, "ffprobe.exe"))
                        # Also check direct bin folder
                        bin_dir = os.path.join(pkg_dir, "bin")
                        if os.path.isdir(bin_dir):
                            candidates_ffmpeg.insert(0, os.path.join(bin_dir, "ffmpeg.exe"))
                            candidates_ffprobe.insert(0, os.path.join(bin_dir, "ffprobe.exe"))
    except Exception:
        pass

    ffmpeg_bin = _pick_first_existing(candidates_ffmpeg)
    ffprobe_bin = _pick_first_existing(candidates_ffprobe)

    # Set paths BEFORE importing pydub
    if ffmpeg_bin:
        os.environ["FFMPEG_BINARY"] = ffmpeg_bin
    if ffprobe_bin:
        os.environ["FFPROBE_BINARY"] = ffprobe_bin

    from pydub import AudioSegment
    from pydub.playback import play as pydub_play
    
    # Double-set after import
    if ffmpeg_bin:
        AudioSegment.converter = ffmpeg_bin
    if ffprobe_bin:
        AudioSegment.ffprobe = ffprobe_bin
    
    HAS_PYDUB = True
except Exception:
    HAS_PYDUB = False

# Optional: offline Windows TTS via SAPI5 (no network)
try:
    import pyttsx3
    HAS_PYTTSX3 = True
except Exception:
    HAS_PYTTSX3 = False

def generate_audio(message: str, voice: str = "Matthew") -> Tuple[Optional[bytes], Optional[str], int]:
    """Fetch MP3 from StreamElements API with optional authorization."""
    url = "https://api.streamelements.com/kappa/v2/speech"
    params = {"voice": voice, "text": message}
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119 Safari/537.36',
        'Accept': 'audio/mpeg'
    }
    # Optional bearer token if StreamElements requires auth
    api_key = os.getenv('SE_TTS_API_KEY')
    if api_key:
        headers['Authorization'] = f'Bearer {api_key}'
    
    try:
        resp = requests.get(url=url, params=params, headers=headers, timeout=20)
        ctype = resp.headers.get('Content-Type')
        return resp.content, ctype, resp.status_code
    except Exception:
        return None, None, 0
    
def print_animated_message(message):
    """Print message character-by-character with animation."""
    for char in message:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.050)
    print()

def _resolve_ffplay() -> Optional[str]:
    """Find ffplay.exe in PATH or common locations, including WinGet."""
    env_ffplay = os.getenv("FFPLAY_BIN")
    candidates = [
        env_ffplay,
        (os.getenv("FFMPEG_BIN") or "").replace("ffmpeg.exe", "ffplay.exe") if os.getenv("FFMPEG_BIN") else None,
        r"C:\Program Files\ffmpeg\bin\ffplay.exe",
        r"C:\Program Files (x86)\ffmpeg\bin\ffplay.exe",
        r"C:\ffmpeg\bin\ffplay.exe",
    ]
    # WinGet location
    la = os.getenv("LOCALAPPDATA")
    if la:
        base = os.path.join(la, "Microsoft", "WinGet", "Packages")
        if os.path.isdir(base):
            for d in os.listdir(base):
                if "FFmpeg" in d or "ffmpeg" in d:
                    bin_dir = os.path.join(base, d, "bin")
                    candidates.append(os.path.join(bin_dir, "ffplay.exe"))
    
    for p in candidates:
        if p and os.path.isfile(p):
            return p
    return None


def _play_with_ffplay(path: str) -> bool:
    """Try to play audio with ffplay (headless)."""
    exe = _resolve_ffplay()
    if not exe:
        return False
    try:
        subprocess.run([exe, "-nodisp", "-autoexit", "-loglevel", "error", path], check=True)
        return True
    except Exception:
        return False


def _speak_offline_pyttsx3(text: str) -> None:
    """Use Windows SAPI5 for offline TTS with proper COM initialization."""
    if not HAS_PYTTSX3:
        raise RuntimeError("pyttsx3 not available")
    
    # On Windows, COM must be initialized per thread
    try:
        import comtypes
        comtypes.CoInitialize()
    except Exception:
        pass
    
    try:
        engine = pyttsx3.init(driverName='sapi5')  # Force Windows SAPI5
        # Set a moderate speech rate (default is usually 200)
        engine.setProperty('rate', 170)
        engine.setProperty('volume', 0.9)
        engine.say(text)
        engine.runAndWait()
        # Ensure engine cleanup
        try:
            engine.stop()
            del engine
        except:
            pass
    except Exception as e:
        print(f"pyttsx3 error: {e}", file=sys.stderr)
        raise
    finally:
        try:
            import comtypes
            comtypes.CoUninitialize()
        except Exception:
            pass
def Co_speak(message: str, voice: str = "Matthew", folder: str = "", extension: str = ".mp3") -> Union[None, str]:
    """Generate and play TTS audio with fallback chain: pydub → ffplay → playsound → pyttsx3."""
    try:
        result_content, content_type, status_code = generate_audio(message, voice)
        
        # Network failure; try offline engine
        if result_content is None:
            if HAS_PYTTSX3:
                try:
                    _speak_offline_pyttsx3(message)
                    return None
                except Exception as e:
                    print(f"Warning: Offline TTS fallback failed: {e}", file=sys.stderr)
            return None

        # If not audio/mpeg, log diagnostic and try offline engine
        if not content_type or ("audio" not in content_type and not (isinstance(content_type, str) and content_type.startswith("application/octet-stream"))):
            preview = result_content[:200].decode(errors='ignore') if isinstance(result_content, (bytes, bytearray)) else str(result_content)
            print(f"Warning: TTS API returned non-audio (status {status_code}, type {content_type}). Trying offline TTS...", file=sys.stderr)
            if status_code == 401:
                print("Hint: Set environment variable 'SE_TTS_API_KEY' with your StreamElements API token.", file=sys.stderr)
            if HAS_PYTTSX3:
                try:
                    _speak_offline_pyttsx3(message)
                    return None
                except Exception as e:
                    print(f"Warning: Offline TTS fallback failed: {e}", file=sys.stderr)
            return None

        # Prefer pydub playback (in-memory) if available
        if HAS_PYDUB:
            try:
                audio = AudioSegment.from_file(BytesIO(result_content), format="mp3")
                pydub_play(audio)
                return None
            except Exception as e:
                print(f"Warning: pydub playback failed, trying ffplay then playsound: {e}", file=sys.stderr)

        # Fallback chain: write to temporary file -> ffplay -> playsound
        with tempfile.NamedTemporaryFile(delete=False, suffix=extension) as tmp:
            tmp.write(result_content)
            tmp_path = tmp.name

        try:
            # Try ffplay first for robust decoding
            if not _play_with_ffplay(tmp_path):
                playsound(tmp_path)
        except Exception as e:
            print(f"Warning: Could not play audio file: {e}", file=sys.stderr)
        finally:
            time.sleep(0.5)
            try:
                if os.path.exists(tmp_path):
                    os.remove(tmp_path)
            except Exception as e:
                print(f"Warning: Could not delete audio file: {e}", file=sys.stderr)

        return None
    except Exception as e:
        print(f"Error in Co_speak: {e}", file=sys.stderr)
        return None

def speak(text):
    """Speak text with animated console output (truly simultaneous)."""
    # Start both threads at the same time for simultaneous execution
    t1 = threading.Thread(target=Co_speak, args=(text,), daemon=False)  # NOT daemon - must complete
    t2 = threading.Thread(target=print_animated_message, args=(text,), daemon=True)
    t1.start()
    t2.start()
    # Wait for both to finish with timeout
    t1.join(timeout=30)  # Max 30 seconds for speech
    t2.join(timeout=5)   # Max 5 seconds for print


# c