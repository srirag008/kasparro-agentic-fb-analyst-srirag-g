import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables (like your API key)
load_dotenv()

class LLMClient:
    def __init__(self):
        # We try to get the API Key from the environment
        self.api_key = os.getenv("OPENAI_API_KEY")
        
        # If it's missing, we warn the user immediately
        if not self.api_key:
            print("❌ CRITICAL ERROR: OPENAI_API_KEY is missing from .env file!")
            raise ValueError("Missing API Key")
        
        # Connect to OpenAI
        self.client = OpenAI(api_key=self.api_key)
        
        # Settings for consistency
        self.model = "gpt-4o" 
        self.temperature = 0.0 # ZERO is crucial for the assignment (Determinism)

    def get_completion(self, prompt, system_message="You are a helpful AI analyst."):
        """
        Sends a message to the LLM and gets the text back.
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": prompt}
                ],
                temperature=self.temperature
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"❌ Error calling LLM: {e}"

# Test block - runs only if you run this file directly
if __name__ == "__main__":
    try:
        print("🤖 Attempting to connect to OpenAI...")
        llm = LLMClient()
        response = llm.get_completion("Reply with 'System Online' if you can read this.")
        print(f"✅ Success! Response: {response}")
    except Exception as e:
        print(f"❌ Connection Failed: {e}")