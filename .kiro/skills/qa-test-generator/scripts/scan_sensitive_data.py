#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
from pathlib import Path

PATTERNS = {
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "JWT": re.compile(r"\beyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\b"),
    "bearer token": re.compile(r"(?i)bearer\s+[A-Za-z0-9._~+/-]{12,}"),
    "assigned secret": re.compile(r"(?i)(?:password|passwd|secret|token)\s*[:=]\s*[\"'][^\"']+[\"']"),
    "CPF-like value": re.compile(r"(?<!\d)\d{3}\.?\d{3}\.?\d{3}-?\d{2}(?!\d)"),
}
SUFFIXES = {".csv", ".env", ".html", ".js", ".json", ".md", ".py", ".sh", ".sql", ".ts", ".txt", ".yaml", ".yml"}


def scan(root: Path) -> list[str]:
    findings: list[str] = []
    paths = [root] if root.is_file() else root.rglob("*")
    for path in paths:
        if not path.is_file() or path.suffix.lower() not in SUFFIXES:
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        for number, line in enumerate(lines, start=1):
            for label, pattern in PATTERNS.items():
                if pattern.search(line):
                    findings.append(f"{path}:{number}: {label}")
    return findings


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".", type=Path)
    args = parser.parse_args()
    findings = scan(args.root)
    if findings:
        print("Revisão necessária:")
        print("\n".join(f"- {item}" for item in findings))
        return 1
    print("Nenhum padrão sensível detectado.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

