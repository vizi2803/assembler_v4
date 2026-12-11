"""Модуль ассемблера для Учебной Виртуальной Машины (Вариант №4)."""

import argparse
import csv
import sys
from pathlib import Path
from typing import Dict, List

OPCODE_LOAD_CONST = 27
OPCODE_READ_MEM = 24
OPCODE_WRITE_MEM = 10
OPCODE_MAX = 0

MIN_CONST = 0
MAX_CONST = 2047
MIN_OFFSET = 0
MAX_OFFSET = 2047

MIN_ROW_COLUMNS = 2
HEADER_LINE_NUM = 1

COMMANDS: Dict[str, Dict[str, int]] = {
    "load": {"opcode": OPCODE_LOAD_CONST, "min": MIN_CONST, "max": MAX_CONST},
    "read": {"opcode": OPCODE_READ_MEM, "min": MIN_OFFSET, "max": MAX_OFFSET},
    "write": {"opcode": OPCODE_WRITE_MEM, "min": MIN_OFFSET, "max": MAX_OFFSET},
    "max": {"opcode": OPCODE_MAX, "min": MIN_OFFSET, "max": MAX_OFFSET},
}


def validate_operand(mnemonic: str, value: int, line_num: int) -> None:
    """Проверяет, что значение операнда укладывается в 11 бит (0..2047)."""
    spec = COMMANDS[mnemonic]
    if value < spec["min"] or value > spec["max"]:
        raise ValueError(
            f"Строка {line_num}: значение {value} вне диапазона "
            f"[{spec['min']}, {spec['max']}] для команды '{mnemonic}'."
        )


def parse_row(row: List[str], line_num: int) -> Dict[str, int]:
    """Преобразует одну строку CSV во внутреннее представление команды."""
    mnemonic = row[0].strip().lower()
    if mnemonic not in COMMANDS:
        raise ValueError(
            f"Строка {line_num}: неизвестная команда '{mnemonic}'."
        )
    if len(row) < MIN_ROW_COLUMNS or not row[1].strip():
        raise ValueError(
            f"Строка {line_num}: отсутствует операнд для '{mnemonic}'."
        )
    operand = int(row[1].strip())
    validate_operand(mnemonic, operand, line_num)
    return {"A": COMMANDS[mnemonic]["opcode"], "B": operand}


def assemble_csv(source_path: Path) -> List[Dict[str, int]]:
    """Читает CSV-файл программы и возвращает список словарей команд."""
    instructions: List[Dict[str, int]] = []
    with source_path.open(mode="r", encoding="utf-8", newline="") as file:
        reader = csv.reader(file)
        for line_num, row in enumerate(reader, start=1):
            if not row or not row[0].strip():
                continue
            if (line_num == HEADER_LINE_NUM 
            and row[0].strip().lower() == "command"):
                continue
            instructions.append(parse_row(row, line_num))
    return instructions


def format_intermediate(instructions: List[Dict[str, int]]) -> str:
    """Форматирует промежуточное представление для вывода в режиме теста."""
    lines = [f"(A={cmd['A']}, B={cmd['B']})" for cmd in instructions]
    return "\n".join(lines)


def parse_args(argv: List[str]) -> argparse.Namespace:
    """Разбирает аргументы командной строки CLI-приложения."""
    parser = argparse.ArgumentParser(
        description="Ассемблер УВМ (Вариант 4, Этап 1)."
    )
    parser.add_argument(
        "source", type=Path, help="Путь к исходному CSV-файлу программы."
    )
    parser.add_argument(
        "output", type=Path, help="Путь к двоичному файлу-результату."
    )
    parser.add_argument(
        "-t", "--test", action="store_true", help="Включить режим тестирования."
    )
    return parser.parse_args(argv)


def main(argv: List[str] | None = None) -> int:
    """Точка входа CLI-приложения ассемблера."""
    args = parse_args(sys.argv[1:] if argv is None else argv)
    instructions = assemble_csv(args.source)
    if args.test:
        print(format_intermediate(instructions))
    return 0


if __name__ == "__main__":
    sys.exit(main())
