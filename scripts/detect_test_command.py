#!/usr/bin/env python3
import json
import os
import sys
from pathlib import Path


def detect_go_command(targets):
    go_dirs = []
    for t in targets:
        p = Path(t)
        if p.is_file():
            go_dirs.append(str(p.parent))
        elif p.is_dir():
            go_dirs.append(str(p))
    go_dirs = [d for d in dict.fromkeys(go_dirs) if Path(d).exists()]
    if go_dirs:
        return {"language": "go", "command": f"go test {go_dirs[0]}", "reason": "detected go target directory"}
    return {"language": "go", "command": "go test ./...", "reason": "fallback to module-wide go test"}


def detect_python_command(project_root, targets):
    root = Path(project_root)
    pytest_markers = ["pytest.ini", "pyproject.toml", "tox.ini", "setup.cfg"]
    has_pytest = any((root / m).exists() for m in pytest_markers)

    existing_targets = [str(Path(t)) for t in targets if Path(t).exists()]
    if has_pytest:
        if existing_targets:
            return {"language": "python", "command": f"pytest {existing_targets[0]}", "reason": "pytest config detected"}
        return {"language": "python", "command": "pytest", "reason": "pytest config detected"}

    if existing_targets:
        return {"language": "python", "command": f"python -m pytest {existing_targets[0]}", "reason": "no explicit pytest config, try python -m pytest"}

    return {"language": "python", "command": "python -m unittest discover", "reason": "fallback to unittest discover"}


def main():
    if len(sys.argv) < 3:
        print(json.dumps({
            "ok": False,
            "error": "usage: detect_test_command.py <language> <project_root> [targets...]"
        }, ensure_ascii=False))
        sys.exit(1)

    language = sys.argv[1].lower()
    project_root = sys.argv[2]
    targets = sys.argv[3:]

    os.chdir(project_root)

    if language == "go":
        result = detect_go_command(targets)
    elif language == "python":
        result = detect_python_command(project_root, targets)
    else:
        print(json.dumps({"ok": False, "error": f"unsupported language: {language}"}, ensure_ascii=False))
        sys.exit(2)

    result["ok"] = True
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
