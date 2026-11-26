import json
from pathlib import Path

def roundtrip(path):
    path.write_text(json.dumps({'topic':'tools'}), encoding='utf-8')
    return json.loads(path.read_text(encoding='utf-8'))

if __name__ == '__main__':
    print(roundtrip(Path('study.json')))
