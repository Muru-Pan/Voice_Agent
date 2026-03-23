import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

class LLMClient:
    def __init__(self, model="llama-3.3-70b-versatile"):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key or self.api_key == "your_groq_api_key_here":
            raise ValueError("GROQ_API_KEY not found in .env file. Please add your key.")
        
        self.client = Groq(api_key=self.api_key)
        self.model = model
        self.messages = [
            {"role": "system", "content": "You are a helpful, concise AI voice assistant. Respond briefly to keep the conversation natural."}
        ]

    def get_response(self, user_input):
        self.messages.append({"role": "user", "content": user_input})
        
        try:
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=self.messages,
                temperature=0.7,
                max_tokens=500,
            )
            
            response = completion.choices[0].message.content
            self.messages.append({"role": "assistant", "content": response})
            return response
        except Exception as e:
            return f"Error communicating with Groq: {str(e)}"

if __name__ == "__main__":
    # Test
    try:
        llm = LLMClient()
        print(llm.get_response("Hello, who are you?"))
    except Exception as e:
        print(e)
