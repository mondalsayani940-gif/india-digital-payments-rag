import json
from pathlib import Path
from src.pipeline import answer_question

QUESTIONS = Path(__file__).with_name("test_questions.json")

def main():
    cases = json.loads(QUESTIONS.read_text(encoding="utf-8"))
    for case in cases:
        result = answer_question(case["question"])
        print("=" * 80)
        print("QUESTION:", case["question"])
        print("ANSWER:", result["answer"])
        print("SOURCES:", [(x["source"], x["page"]) for x in result["sources"]])

if __name__ == "__main__":
    main()
