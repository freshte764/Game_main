import json
from pathlib import Path

QUESTION_FILE: Path = Path(__file__).with_name("question.json")

def load_questions_from_json():
    with open(QUESTION_FILE,encoding='utf-8') as f:
        questions = json.load(f)
    return questions