from groq import Groq
import os

class RepoAnalyzer:
    def __init__(self, client: Groq):
        self.client = client

    def analyze(self, text: str) -> str:
        prompt = f"Analyze this text and summarize its key points:\n\n{text}"
        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a repository analysis expert."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
