from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]

def main():
    ideas_file = ROOT / "output/ideas.json"

    if not ideas_file.exists():
        print("Run generate_ideas.py first.")
        return

    ideas = json.loads(ideas_file.read_text())
    drafts = []

    for idea in ideas:
        drafts.append({
            "topic": idea["topic"],
            "hook": idea["hook"],
            "script": (
                f"{idea['hook']} {idea['topic']}. "
                "Our brains use patterns and past experiences "
                "to influence how we think and behave. "
                "Understanding this can help us make better decisions."
            ),
            "status": "draft"
        })

    output = ROOT / "output/scripts.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(drafts, indent=2))

    print(f"Created {len(drafts)} script drafts.")

if __name__ == "__main__":
    main()