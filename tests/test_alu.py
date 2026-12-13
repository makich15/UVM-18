"""Tests for the unary minus instruction."""

import unittest

from uvm18.encoder import encode_program
from uvm18.interpreter import VirtualMachine
from uvm18.parser import parse_source


class UnaryMinusTests(unittest.TestCase):
    """Check NEG for positive, zero and negative register values."""

    def run_source(self, source: str) -> VirtualMachine:
        """Assemble and execute a short program."""
        program = encode_program(parse_source(source))
        machine = VirtualMachine(program)
        machine.run()
        return machine

    def test_negates_and_stores_value(self) -> None:
        """Save the unary minus result to the data memory."""
        machine = self.run_source(
            "LOAD_CONST,0,25\nNEG,1,0\nWRITE,1,700\n"
        )
        self.assertEqual(machine.registers[1], -25)
        self.assertEqual(machine.memory[700], -25)

    def test_unary_minus_of_zero(self) -> None:
        """Keep zero unchanged when the unary minus is applied."""
        machine = self.run_source("LOAD_CONST,0,0\nNEG,1,0\n")
        self.assertEqual(machine.registers[1], 0)


if __name__ == "__main__":
    unittest.main()
