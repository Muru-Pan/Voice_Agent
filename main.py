import asyncio
import os
from dotenv import load_dotenv
from services.llm import LLMClient
from services.stt import Transcriber
from services.tts import Speaker

load_dotenv()

class VoiceAgent:
    def __init__(self):
        self.llm = LLMClient()
        self.stt = Transcriber(model_size="base")
        self.tts = Speaker()

    async def run(self):
        print("\n--- AI Voice Agent Started ---")
        print("Press Ctrl+C to stop.")
        
        # Initial greeting
        await self.tts.speak("Hello! I am ready to help you. What's on your mind?")

        while True:
            try:
                # 1. Record and Transcribe
                audio = self.stt.record_audio(duration=5)
                user_text = self.stt.transcribe(audio)
                
                if not user_text:
                    continue
                    
                print(f"You: {user_text}")
                
                # 2. Get LLM Response
                response_text = self.llm.get_response(user_text)
                
                # 3. Speak the response
                await self.tts.speak(response_text)
                
            except KeyboardInterrupt:
                print("\nStopping agent...")
                break
            except Exception as e:
                print(f"Error in main loop: {e}")
                await asyncio.sleep(1)

if __name__ == "__main__":
    agent = VoiceAgent()
    asyncio.run(agent.run())
