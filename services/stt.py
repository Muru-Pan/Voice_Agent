import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
from faster_whisper import WhisperModel
import os
import tempfile
import time

class Transcriber:
    def __init__(self, model_size="base", device="cpu", compute_type="int8"):
        print(f"Loading Whisper model '{model_size}'...")
        self.model = WhisperModel(model_size, device=device, compute_type=compute_type)
        self.fs = 16000  # Sample rate
        self.channels = 1 # Mono

    def record_audio(self, duration=5, silence_threshold=0.01, silence_duration=1.5):
        """
        Record audio from the microphone. 
        For simplicity, we'll record for a fixed duration or until a basic silence check.
        """
        print("Listening...")
        recording = sd.rec(int(duration * self.fs), samplerate=self.fs, channels=self.channels)
        sd.wait()  # Wait until recording is finished
        return recording

    def transcribe(self, audio_data):
        # Save to temporary wav file for faster-whisper
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
            tmp_path = tmp_file.name
        
        # Convert to float32 and save
        wav.write(tmp_path, self.fs, audio_data)
        
        segments, info = self.model.transcribe(tmp_path, beam_size=5)
        
        text = ""
        for segment in segments:
            text += segment.text
            
        os.remove(tmp_path)
        return text.strip()

if __name__ == "__main__":
    # Test
    transcriber = Transcriber()
    audio = transcriber.record_audio(duration=3)
    text = transcriber.transcribe(audio)
    print(f"You said: {text}")
