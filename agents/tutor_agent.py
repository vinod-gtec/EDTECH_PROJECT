import os
import requests
from dotenv import load_dotenv
import time

load_dotenv()

class TutorAgent:
    """
    EduMCP AI Tutor using DeepSeek-R1 from OpenRouter.
    """

    def __init__(self):
        self.api_key = os.getenv("OPENROUTER_API_KEY")
        self.model = os.getenv("MODEL", "deepseek/deepseek-r1")
        self.base_url = "https://openrouter.ai/api/v1/chat/completions"

        if not self.api_key:
            print("⚠️ Warning: OPENROUTER_API_KEY missing from .env file")

    def generate_explanation(self, question, context_material):
        if not self.api_key:
            return "Error: Missing API key. Please set OPENROUTER_API_KEY in your .env file."

        prompt = f"""
You are EduMCP — an AI tutor who explains concepts clearly and interactively.
Use the provided reference when possible and encourage curiosity.

Reference Material:
{context_material}

Student’s Question:
{question}

Answer in simple educational language and add examples when helpful.
        """

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        data = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": "You are EduMCP, a motivating AI tutor."},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7,
            "max_tokens": 2000
        }

        # Retry logic
        for attempt in range(5):
            try:
                response = requests.post(self.base_url, headers=headers, json=data, timeout=30)
                if response.status_code == 429:
                    wait_time = (attempt + 1) * 5
                    print(f"Rate limit hit. Retrying in {wait_time} seconds...")
                    time.sleep(wait_time)
                    continue
                response.raise_for_status()
                res_json = response.json()
                return res_json["choices"][0]["message"]["content"].strip()
            except requests.exceptions.RequestException as e:
                print(f"Attempt {attempt + 1} failed: {e}")
                time.sleep(5)
        return "Error: Could not connect to DeepSeek after several retries."