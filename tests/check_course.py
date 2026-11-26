from pathlib import Path
import ast
import re
import subprocess
import sys
import tempfile
import os

ROOT = Path(__file__).resolve().parents[1]

EXCLUDED = {".venv", "venv", ".git", "__pycache__", "node_modules"}


def is_excluded(path):
    return any(
        part in EXCLUDED
        for part in path.relative_to(ROOT).parts
    )


def main():
    scripts = [
        path for path in ROOT.rglob("*.py")
        if not is_excluded(path)
    ]

    for path in scripts:
        ast.parse(
            path.read_text(encoding="utf-8"),
            filename=str(path)
        )

    links = 0

    for path in ROOT.rglob("*.md"):
        if is_excluded(path):
            continue

        for target in re.findall(
            r'\[[^\]\n]+\]\(([^)]+)\)',
            path.read_text(encoding="utf-8")
        ):
            if target.startswith(("http:", "https:", "#")):
                continue

            assert (
                path.parent / target.split("#")[0]
            ).exists(), (path, target)

            links += 1

    solutions = sorted(
        ROOT.glob("*/code/exercises/solutions/*.py")
    )

    demos = sorted(ROOT.glob("*/code/*.py"))

    ran = 0

    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ)
        env.pop("GOOGLE_API_KEY", None)
        env.pop("GEMINI_API_KEY", None)

        for p in solutions + demos:
            source = p.read_text(encoding="utf-8")

            if (
                p in demos
                and ("google.adk" in source or "mcp.server" in source)
                and "--adk" not in sys.argv
            ):
                continue

            print(f"Checking: {p.relative_to(ROOT)}")

            result = subprocess.run(
                [sys.executable, str(p)],
                cwd=tmp,
                env=env,
                capture_output=True,
                text=True,
                timeout=60
            )

            if result.returncode != 0:
                print(result.stdout)
                print(result.stderr)
                raise SystemExit(
                    f"FAIL: {p.relative_to(ROOT)}"
                )

            ran += 1

    print(
        f"PASS: {len(scripts)} Python syntax checks; "
        f"{links} local links; "
        f"{ran} script smoke runs."
    )


if __name__ == "__main__":
    main()