"""Tests for unified memory and basic interpreter instructions."""

import tempfile
import unittest
from pathlib import Path

from uvm18.encoder import encode_program
from uvm18.interpreter import VirtualMachine
from uvm18.parser import parse_source


class InterpreterBasicTests(unittest.TestCase):
    """Verify loading constants and reading/writing memory cells."""

    def make_machine(self, source: str) -> VirtualMachine:
        """Assemble a source snippet and return a ready-to-run VM."""
        code = encode_program(parse_source(source))
        return VirtualMachine(code)

    def test_copy_array_program(self) -> None:
        """Copy data from one memory range to another using registers."""
        source = (
            "LOAD_CONST,0,11\nWRITE,0,512\n"
            "LOAD_CONST,0,22\nWRITE,0,513\n"
            "LOAD_CONST,0,33\nWRITE,0,514\n"
            "LOAD_CONST,1,512\nREAD,1,0,2\nWRITE,2,520\n"
            "READ,1,1,2\nWRITE,2,521\nREAD,1,2,2\nWRITE,2,522\n"
        )
        machine = self.make_machine(source)
        machine.run()
        self.assertEqual(
            [machine.memory[index] for index in range(520, 523)],
            [11, 22, 33],
        )

    def test_dump_is_csv(self) -> None:
        """Write an inclusive address range with a CSV header."""
        machine = self.make_machine("LOAD_CONST,0,7\nWRITE,0,600\n")
        machine.run()
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "memory.csv"
            machine.write_dump(target, 600, 600)
            self.assertEqual(target.read_text(encoding="utf-8").splitlines(),
                             ["address,value", "600,7"])


if __name__ == "__main__":
    unittest.main()
