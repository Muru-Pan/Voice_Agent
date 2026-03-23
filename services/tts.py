import asyncio
import edge_tts
import pygame
import os
import tempfile

class Speaker:
    def __init__(self, voice="en-US-AriaNeural"):
        self.voice = voice
        pygame.mixer.init()

    async def speak(self, text):
        print(f"Assistant: {text}")
        communicate = edge_tts.Communicate(text, self.voice)
        
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp_file:
            tmp_path = tmp_file.name
            
        await communicate.save(tmp_path)
        
        # Play the audio
        pygame.mixer.music.load(tmp_path)
        pygame.mixer.music.play()
        
        while pygame.mixer.music.get_busy():
            await asyncio.sleep(0.1)
            
        pygame.mixer.music.unload()
        try:
            os.remove(tmp_path)
        except:
            pass

    def speak_sync(self, text):
        asyncio.run(self.speak(text))

if __name__ == "__main__":
    # Test
    speaker = Speaker()
    speaker.speak_sync("Hello! I am your AI voice assistant. How can I help you today?")
