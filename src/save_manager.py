import json
from pathlib import Path

SAVE_FILE = Path('highscores.json')

def load_highscores():
    if not SAVE_FILE.exists():
        return []
    try:
        with open(SAVE_FILE, 'r', encoding='utf-8') as f:
            return json.load(f).get('highscores', [])
    except Exception:
        return []

def save_highscore(name: str, score: int):
    data = {'highscores': load_highscores()}
    data['highscores'].append({'name': name, 'score': score})
    data['highscores'] = sorted(data['highscores'], key=lambda x: x['score'], reverse=True)[:10]
    with open(SAVE_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)