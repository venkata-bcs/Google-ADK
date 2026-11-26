from pathlib import Path
base = Path(__file__).resolve().parent.parent / 'context'
def build_instruction():
    return '\n'.join((base / name).read_text(encoding='utf-8') for name in ('skills.md','memory.md','tools.md'))
if __name__ == '__main__':
    print(build_instruction())
