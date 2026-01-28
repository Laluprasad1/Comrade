import numpy as np
import time
from TextToSpeech.Fast_DF_TTS import speak

try:
    import sounddevice as sd
except ImportError:
    sd = None

def get_mic_health(seconds=5, initial_threshold=500):
    if sd is None:
        speak("Sounddevice is not installed. Microphone health check will be skipped.")
        return None
    
    try:
        RATE = 44100
        CHANNELS = 1
        
        # Record audio using sounddevice
        print(f"Recording for {seconds} seconds...")
        recording = sd.rec(int(RATE * seconds), samplerate=RATE, channels=CHANNELS, dtype=np.int16)
        sd.wait()
        
        # Analyze the recording
        data = recording.flatten()
        volume = np.linalg.norm(data)
        
        # Frequency analysis (FFT)
        fft_spectrum = np.abs(np.fft.fft(data))
        
        # Calculate statistics
        mean_vol = np.mean(np.abs(data))
        max_vol = np.max(np.abs(data))
        
        # Detect clipping (when the sound is too loud for the mic)
        clipping = np.sum(np.abs(data) >= 32767)
        
        # Calculate SNR (Signal-to-Noise Ratio)
        signal_power = np.mean(data ** 2)
        snr = 10 * np.log10(max(signal_power, 1e-10))
        
        # Microphone health assessment
        health_status = "Good"
        if clipping > 0:
            health_status = "Warning: Clipping detected"
        elif mean_vol < 100:
            health_status = "Warning: Low input level"
        
        result = f"Microphone Health: {health_status} | Mean Level: {mean_vol:.0f} | Max Level: {max_vol} | SNR: {snr:.1f}dB"
        print(result)
        speak(result)
        return result
        
    except Exception as e:
        error_msg = f"Error checking microphone: {str(e)}"
        print(error_msg)
        speak(error_msg)
        return None

def mike_health():
    """Function to check microphone health"""
    get_mic_health(seconds=5)
