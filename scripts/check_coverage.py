import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHAPTER_DIR = ROOT / "latex" / "chapters"
MAIN_TEX = ROOT / "latex" / "main.tex"

REQUIRED_CHAPTERS = [f"ch{i:02d}.tex" for i in range(1, 18)] + [
    f"appendix{letter}.tex" for letter in "ABCDEFGH"
]
REQUIRED_LABELS = [f"ch:{i:02d}" for i in range(1, 16)] + [
    "ch:qbank-concepts",
    "ch:qbank-calc",
    "app:formula",
    "app:quickreview",
    "app:coverage",
    "app:names",
    "app:terms",
    "app:ppt",
    "app:ppt-full",
    "app:newppt",
]


def main() -> int:
    errors: list[str] = []

    for name in REQUIRED_CHAPTERS:
        path = CHAPTER_DIR / name
        if not path.is_file():
            errors.append(f"missing chapter: {path}")
        elif path.stat().st_size == 0:
            errors.append(f"empty chapter: {path}")

    main_text = MAIN_TEX.read_text(encoding="utf-8")
    for rel in re.findall(r"\\input\{([^}]+)\}", main_text):
        target = ROOT / "latex" / (rel if rel.endswith(".tex") else f"{rel}.tex")
        if not target.is_file():
            errors.append(f"main.tex input target missing: {target}")

    all_chapter_text = ""
    qbank_text = ""
    for path in sorted(CHAPTER_DIR.glob("*.tex")):
        text = path.read_text(encoding="utf-8")
        all_chapter_text += text + "\n"
        if path.name in ("ch16.tex", "ch17.tex"):
            qbank_text += text + "\n"

    missing_ids = [f"T{i:02d}" for i in range(1, 33) if f"T{i:02d}" not in qbank_text]
    if missing_ids:
        errors.append("question ids missing in ch16/ch17: " + ", ".join(missing_ids))

    missing_labels = [
        label for label in REQUIRED_LABELS if f"\\label{{{label}}}" not in all_chapter_text
    ]
    if missing_labels:
        errors.append("required labels missing: " + ", ".join(missing_labels))

    for path in sorted(CHAPTER_DIR.glob("*.tex")) + [ROOT / "latex" / "frontmatter.tex", MAIN_TEX]:
        text = path.read_text(encoding="utf-8")
        for marker in ("TODO", "待补充", "占位符"):
            if marker in text:
                errors.append(f"placeholder marker '{marker}' in {path}")

    total_bytes = sum(p.stat().st_size for p in CHAPTER_DIR.glob("*.tex"))
    print(f"chapters_ok={len(REQUIRED_CHAPTERS)}")
    print(f"question_ids_covered={32 - len(missing_ids)}/32")
    print(f"chapter_tex_bytes={total_bytes}")
    if errors:
        for error in errors:
            print("ERROR:", error)
        return 1
    print("COVERAGE_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
