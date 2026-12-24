scripts/generate_ideas.py
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

TOPICS = [
    "Why people overthink simple conversations",
    "How first impressions influence decisions",
    "Why familiar things feel comfortable",
    "How habits shape everyday behaviour",
    "Why people remember embarrassing moments",
    "How music affects concentration",
    "Why curiosity makes people learn",
    "How social pressure influences choices",
    "Why people procrastinate",
    "How the brain recognises patterns"
]

HOOKS = [
    "Your brain does something surprising when...",
    "Have you ever wondered why...",
    "There is a psychological reason behind...",
    "One interesting fact about human behaviour..."
]

def main():
    config = json.loads(
        (ROOT / "config/channel.json").read_text()
    )

    ideas = []
    for topic in random.sample(TOPICS, 5):
        ideas.append({
            "topic": topic,
            "hook": random.choice(HOOKS),
            "status": "idea"
        })

    output = ROOT / "output/ideas.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(ideas, indent=2))

    print(f"Created 5 ideas for {config['channel_name']}")

if __name__ == "__main__":
    main()