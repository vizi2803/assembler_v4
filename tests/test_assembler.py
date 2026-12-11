"""Тесты для ассемблера УВМ (Вариант 4, Этап 1)."""

import unittest
from pathlib import Path
from src.assembler import assemble_csv, format_intermediate

TEST_CSV = Path(__file__).parent / "spec_test.csv"


class TestAssemblerStage1(unittest.TestCase):
    """Набор тестов трансляции CSV в промежуточное представление."""

    def test_spec_commands(self) -> None:
        """Проверяет трансляцию всех тестовых команд из спецификации."""
        expected = [
            {"A": 27, "B": 82},
            {"A": 24, "B": 3},
            {"A": 10, "B": 187},
            {"A": 0, "B": 342},
        ]
        result = assemble_csv(TEST_CSV)
        self.assertEqual(result, expected)

    def test_formatted_output(self) -> None:
        """Проверяет формат текстового вывода в режиме тестирования."""
        instructions = assemble_csv(TEST_CSV)
        output = format_intermediate(instructions)
        expected_str = (
            "(A=27, B=82)\n"
            "(A=24, B=3)\n"
            "(A=10, B=187)\n"
            "(A=0, B=342)"
        )
        self.assertEqual(output, expected_str)


if __name__ == "__main__":
    unittest.main()
