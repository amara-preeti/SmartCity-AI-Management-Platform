"""LOC counting script — measures project-owned source lines of code."""
import os
import sys
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).parent.parent

EXCLUDE_DIRS = {
    'node_modules', '.git', 'dist', 'build', '.vite', '__pycache__',
    '.pytest_cache', 'htmlcov', '.mypy_cache', 'venv', '.venv', 'env',
    'coverage', 'playwright-report', '.next', 'model_cache', 'uploads',
    'eggs', '.eggs', '.tox', '.nox',
}

LANGUAGE_EXTENSIONS = {
    '.py': 'Python',
    '.ts': 'TypeScript',
    '.tsx': 'TypeScript (React)',
    '.js': 'JavaScript',
    '.jsx': 'JavaScript (React)',
    '.css': 'CSS',
    '.html': 'HTML',
    '.sql': 'SQL',
    '.sh': 'Shell',
    '.yml': 'YAML',
    '.yaml': 'YAML',
    '.json': 'JSON',
    '.md': 'Markdown',
    '.toml': 'TOML',
    '.ini': 'INI',
}

MODULE_PATHS = {
    'frontend': 'Frontend (React/TypeScript)',
    'backend': 'Backend (Python/FastAPI)',
    'ai-services': 'AI Services (Python)',
    'mobile': 'Mobile',
    'shared': 'Shared',
    'data-platform': 'Data Platform',
    'integrations': 'Integrations',
    'infrastructure': 'Infrastructure',
    'tests': 'Tests',
    'scripts': 'Scripts',
    'docs': 'Documentation',
    '.github': 'CI/CD',
}


def count_lines(file_path: Path) -> int:
    """Count non-empty, non-whitespace-only lines in a file."""
    try:
        content = file_path.read_text(encoding='utf-8', errors='ignore')
        return sum(1 for line in content.splitlines() if line.strip())
    except Exception:
        return 0


def should_exclude(path: Path) -> bool:
    """Return True if path is in an excluded directory."""
    return any(part in EXCLUDE_DIRS for part in path.parts)


def scan_directory(base: Path):
    """Scan all source files recursively."""
    by_language: dict[str, int] = {}
    by_module: dict[str, int] = {}
    file_count = 0
    total = 0

    for file_path in base.rglob('*'):
        if not file_path.is_file():
            continue
        if should_exclude(file_path.relative_to(base)):
            continue

        ext = file_path.suffix.lower()
        if ext not in LANGUAGE_EXTENSIONS:
            continue

        lines = count_lines(file_path)
        if lines == 0:
            continue

        lang = LANGUAGE_EXTENSIONS[ext]
        by_language[lang] = by_language.get(lang, 0) + lines
        total += lines
        file_count += 1

        # Determine module
        rel = file_path.relative_to(base)
        parts = rel.parts
        module_key = parts[0] if parts else 'root'
        module_name = MODULE_PATHS.get(module_key, f'Other ({module_key})')
        by_module[module_name] = by_module.get(module_name, 0) + lines

    return total, file_count, by_language, by_module


def generate_report(output_path: Path):
    total, file_count, by_language, by_module = scan_directory(BASE_DIR)

    lines = [
        "# Lines of Code Report",
        f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "\n## Methodology",
        "- Counts non-empty, non-whitespace-only lines",
        "- Excludes: node_modules, .git, dist, build, __pycache__, venv, .venv, model_cache, uploads",
        "- Counts: .py, .ts, .tsx, .js, .jsx, .css, .html, .sql, .sh, .yml, .yaml, .md, .json, .toml, .ini",
        "- Each line must contain at least one non-whitespace character to be counted",
        "\n## Summary",
        f"| Metric | Value |",
        f"|--------|-------|",
        f"| **Total LOC** | **{total:,}** |",
        f"| Source Files | {file_count:,} |",
        f"| Languages | {len(by_language)} |",
        "\n## By Module",
        "| Module | LOC | % |",
        "|--------|-----|---|",
    ]

    for module, count in sorted(by_module.items(), key=lambda x: -x[1]):
        pct = count / max(total, 1) * 100
        lines.append(f"| {module} | {count:,} | {pct:.1f}% |")

    lines += [
        "\n## By Language",
        "| Language | LOC | % |",
        "|----------|-----|---|",
    ]
    for lang, count in sorted(by_language.items(), key=lambda x: -x[1]):
        pct = count / max(total, 1) * 100
        lines.append(f"| {lang} | {count:,} | {pct:.1f}% |")

    lines += [
        "\n## Notes",
        "- This project targets 500,000+ LOC as a long-term milestone (see development-roadmap.md)",
        f"- Current count: {total:,} LOC across {file_count:,} files",
        "- LOC will grow organically with each new feature, test, and documentation addition",
        "- Never inflate by padding, duplicates, or meaningless generated code",
    ]

    report = "\n".join(lines)
    output_path.write_text(report, encoding='utf-8')
    return total, file_count, by_language, by_module


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print("📊 Counting lines of code...")
    output = BASE_DIR / "docs" / "loc-report.md"
    total, files, by_lang, by_mod = generate_report(output)

    print(f"\n{'='*50}")
    print(f"  TOTAL LOC:  {total:,}")
    print(f"  Files:      {files:,}")
    print(f"{'='*50}")
    print(f"\nBy language:")
    for lang, count in sorted(by_lang.items(), key=lambda x: -x[1])[:10]:
        print(f"  {lang:<30} {count:>8,}")
    print(f"\nBy module:")
    for mod, count in sorted(by_mod.items(), key=lambda x: -x[1]):
        print(f"  {mod:<40} {count:>8,}")
    print(f"\n✅ Report saved to: {output}")
