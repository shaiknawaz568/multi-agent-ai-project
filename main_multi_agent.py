from dotenv import load_dotenv
from groq import Groq
import os
from agents.analyzer import RepoAnalyzer
from agents.improver import ContentImprover
from agents.reviewer import Reviewer

load_dotenv()
client = Groq(api_key=os.getenv("OPENAI_API_KEY"))

print("🤖 Multi-Agent Chat System is running...\n")

# Input project description
project = input("Describe your project or README text:\n")

# Create agents
analyzer = RepoAnalyzer(client)
improver = ContentImprover(client)
reviewer = Reviewer(client)

# Conversation memory
conversation = [{"role": "user", "content": project}]
rounds = 0

while True:
    rounds += 1
    print(f"\n🔁 --- Round {rounds} ---")

    # 1️⃣ Analyzer speaks
    summary = analyzer.analyze(conversation[-1]["content"])
    print("\n📊 Analyzer:", summary)
    conversation.append({"role": "assistant", "content": summary})

    # 2️⃣ Improver responds
    improvements = improver.improve(summary)
    print("\n💡 Improver:", improvements)
    conversation.append({"role": "assistant", "content": improvements})

    # 3️⃣ Reviewer reviews
    review = reviewer.review(improvements)
    print("\n📝 Reviewer:", review)
    conversation.append({"role": "assistant", "content": review})

    # Simple stop rule: if reviewer says “good” or score ≥ 90 %
    if "good" in review.lower() or "90" in review:
        print("\n✅ Consensus reached. Conversation ended.")
        break

    # Otherwise let them continue
    if rounds >= 3:   # safety limit
        print("\n⚠️ Stopping after 3 rounds to avoid infinite loop.")
        break
