"""Check active Python syntax and public documentation links without ML dependencies."""
from pathlib import Path
from urllib.parse import unquote
import ast
import re

ROOT = Path(__file__).resolve().parents[1]


def check():
    errors = []
    modules = 0
    for folder in ["src", "scripts", "tests"]:
        for path in (ROOT / folder).rglob("*.py"):
            try:
                ast.parse(path.read_text(encoding="utf-8-sig"), filename=str(path))
                modules += 1
            except SyntaxError as exc:
                errors.append(f"{path.relative_to(ROOT)}: {exc}")
    documents = [ROOT / "README.md", *sorted((ROOT / "docs").rglob("*.md")), ROOT / "data/README.md", ROOT / "results/README.md"]
    links = 0
    for path in documents:
        text = path.read_text(encoding="utf-8-sig")
        for target in re.findall(r"!?\[[^\]]*\]\(([^\n)]+)\)", text):
            target = target.strip().split("#", 1)[0]
            if not target or target.startswith(("http:", "https:", "mailto:", "data:")):
                continue
            links += 1
            resolved = (path.parent / unquote(target)).resolve()
            if not resolved.is_relative_to(ROOT) or not resolved.exists():
                errors.append(f"Broken local link: {path.relative_to(ROOT)} -> {target}")
    for old in ["pfc1-segmentacao-mmu", "reconhecedor-iris", "Relatórios-de-Avanço"]:
        if (ROOT / old).exists():
            errors.append(f"Obsolete top-level directory: {old}")
    return {"python_modules": modules, "documents": len(documents), "local_links": links, "errors": errors}


if __name__ == "__main__":
    result = check()
    print(f"Checked {result['python_modules']} Python files, {result['documents']} documents and {result['local_links']} local links.")
    for error in result["errors"]:
        print(error)
    raise SystemExit(bool(result["errors"]))
