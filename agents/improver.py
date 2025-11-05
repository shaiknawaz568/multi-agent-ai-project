from groq import Groq
import os

class ContentImprover:
    def __init__(self, client: Groq):
        self.client = client

    def improve(self, summary: str) -> str:
        prompt = f"Suggest improvements for the following project summary:\n\n{summary}"
        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a content improvement assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
