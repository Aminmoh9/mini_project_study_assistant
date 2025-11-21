from openai import OpenAI
from config import Config


class GPTClient:
    def __init__(self):
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY)
        self.model = Config.MODEL
    
    def generate_completion(self, messages, temperature=Config.DEFAULT_TEMPERATURE, max_tokens=Config.MAX_TOKENS):
        """Generic method to generate completion"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"API Error: {e}")
            return None
    
    def generate_structured_response(self, system_prompt, user_prompt, temperature=Config.DEFAULT_TEMPERATURE):
        """Generate response with system and user prompts"""
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        return self.generate_completion(messages, temperature)