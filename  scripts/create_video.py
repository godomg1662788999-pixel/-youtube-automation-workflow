from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]

def main():
    source = ROOT / "output/scripts.json"

    if not source.exists():
        print("Run the script generator first.")
        return

    scripts = json.loads(source.read_text())

    for index, item in enumerate(scripts, start=1):
        storyboard = {
            "title": item["topic"],
            "duration": 40,
            "scenes": [
                {"time": "0-5s", "text": item["hook"]},
                {"time": "5-15s", "text": item["topic"]},
                {"time": "15-30s", "text": item["script"]},
                {"time": "30-40s", "text": "Follow for more psychology facts."}
            ],
            "status": "storyboard_only"
        }

        output = ROOT / f"output/video_{index}.json"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(storyboard, indent=2))

    print(f"Created {len(scripts)} video storyboards.")

if __name__ == "__main__":
    main()