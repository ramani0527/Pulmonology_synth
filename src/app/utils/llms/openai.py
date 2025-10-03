

import openai
import os 

class OpenAIClient:
    def __init__(self, model: str = "gpt-4o-mini", api_key: str = os.getenv("api_key")):
        """
        Wrapper around OpenAI ChatCompletion client.
        """
        
        self.model = model
        self.api_key = api_key or openai.api_key  # Use passed key or env
        openai.api_key = self.api_key

    async def chat(self, prompt: str) -> str:
        resp = await openai.ChatCompletion.acreate(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=512,
        )
        return resp.choices[0].message["content"]
