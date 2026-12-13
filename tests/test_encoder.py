"""Tests for the machine-code encoder."""

import unittest

from uvm18.encoder import encode_program
from uvm18.parser import parse_source


class EncoderTests(unittest.TestCase):
    """Check every byte sequence from the variant 18 specification."""

    def test_matches_specification_bytes(self) -> None:
        """Match the four reference encodings on PDF pages 76-77."""
        source = (
            "LOAD_CONST,2,499\nREAD,6,138,5\n"
            "WRITE,0,170\nNEG,2,7\n"
        )
        actual = encode_program(parse_source(source))
        expected = bytes.fromhex("5E F3 01 00 D6 8A 05 11 AA 00 00 4D 07")
        self.assertEqual(actual, expected)

    def test_instruction_sizes(self) -> None:
        """Keep the instruction lengths from the official specification."""
        source = "LOAD_CONST,0,1\nREAD,0,1,0\nWRITE,0,1\nNEG,0,1\n"
        machine_code = encode_program(parse_source(source))
        self.assertEqual(len(machine_code), 13)


if __name__ == "__main__":
    unittest.main()
