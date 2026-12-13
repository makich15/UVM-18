"""Tests for the CSV parser and its validation rules."""

import unittest

from uvm18.parser import parse_source


class ParserTests(unittest.TestCase):
    """Verify instruction parsing and operand validation."""

    def test_parses_all_instruction_forms(self) -> None:
        """Parse the four instructions from the published specification."""
        source = "LOAD_CONST,2,499\nREAD,6,138,5\nWRITE,0,170\nNEG,2,7\n"
        result = parse_source(source)
        self.assertEqual(len(result), 4)
        self.assertEqual(result[0]["A"], 30)
        self.assertEqual(result[1]["D"], 5)

    def test_rejects_unknown_instruction(self) -> None:
        """Reject a mnemonic that is absent from the instruction set."""
        with self.assertRaisesRegex(ValueError, "unknown instruction"):
            parse_source("JUMP,1")

    def test_rejects_wrong_operand_count(self) -> None:
        """Reject missing operands with a line-aware message."""
        with self.assertRaisesRegex(ValueError, "expects 2 operands"):
            parse_source("LOAD_CONST,1")

    def test_rejects_operand_overflow(self) -> None:
        """Reject values that do not fit their declared bit field."""
        with self.assertRaisesRegex(ValueError, "must be in range"):
            parse_source("NEG,8,1")

    def test_ignores_blank_and_comment_lines(self) -> None:
        """Allow comments and whitespace in assembly source files."""
        result = parse_source("# header\n\nLOAD_CONST,1,42\n")
        self.assertEqual(len(result), 1)


if __name__ == "__main__":
    unittest.main()
