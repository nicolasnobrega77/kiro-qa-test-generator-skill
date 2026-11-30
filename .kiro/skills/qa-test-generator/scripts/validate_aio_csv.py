#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path

COLUMNS = [
    "ID", "TITLE", "DESCRIPTION", "PRE CONDITIONS", "FOLDER", "OWNER",
    "PRIORITY", "STATUS", "TYPE", "STEP", "DATA", "EXPECTED RESULT",
]
PRIORITIES = {"CRITICAL", "HIGH", "MEDIUM", "LOW", "LOWEST"}
STATUSES = {"DRAFT", "UNDER REVIEW", "PUBLISHED", "DEPRECATED"}
TYPES = {"UNIT", "INTEGRATION", "FUNCTIONAL", "API", "PERFORMANCE", "SECURITY"}
METADATA = COLUMNS[:9]


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    cases: dict[str, list[dict[str, str]]] = defaultdict(list)
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != COLUMNS:
            return [f"Cabeçalho inválido. Esperado: {','.join(COLUMNS)}"]
        for number, row in enumerate(reader, start=2):
            case_id = row["ID"].strip()
            if not case_id:
                errors.append(f"Linha {number}: ID vazio")
                continue
            cases[case_id].append(row)
            if row["PRIORITY"] not in PRIORITIES:
                errors.append(f"Linha {number}: PRIORITY inválida")
            if row["STATUS"] not in STATUSES:
                errors.append(f"Linha {number}: STATUS inválido")
            if row["TYPE"] not in TYPES:
                errors.append(f"Linha {number}: TYPE inválido")
            if not row["STEP"].strip() or not row["EXPECTED RESULT"].strip():
                errors.append(f"Linha {number}: STEP e EXPECTED RESULT são obrigatórios")
            if "Camada da pirâmide:" not in row["DESCRIPTION"]:
                errors.append(f"Linha {number}: camada ausente na DESCRIPTION")

    for case_id, rows in cases.items():
        baseline = {field: rows[0][field] for field in METADATA}
        for index, row in enumerate(rows[1:], start=2):
            for field, value in baseline.items():
                if row[field] != value:
                    errors.append(f"{case_id}, step {index}: metadado {field} divergente")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Valida CSV de casos de teste.")
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()
    errors = validate(args.csv_file)
    if errors:
        print("CSV reprovado:")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print(f"CSV aprovado: {args.csv_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

