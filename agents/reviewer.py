from groq import Groq
import os

class Reviewer:
    def __init__(self, client: Groq):
        self.client = client

    def review(self, improvements: str) -> str:
        prompt = f"Evaluate the following improvement suggestions and give a 0-100 score with justification:\n\n{improvements}"
        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a reviewer who gives constructive feedback."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
