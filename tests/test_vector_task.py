"""End-to-end tests for the five-stage vector task."""

import csv
import tempfile
import unittest
from pathlib import Path

from uvm18.encoder import encode_program
from uvm18.interpreter import VirtualMachine
from uvm18.parser import parse_source

EXAMPLE_DIR = Path(__file__).resolve().parents[1] / "examples"
SOURCE_BASE = 512
DESTINATION_BASE = 522
VECTOR_LENGTH = 10


class VectorTaskTests(unittest.TestCase):
    """Validate the task vector and all three demonstration data sets."""

    def execute_example(self, filename: str) -> VirtualMachine:
        """Assemble and run one named vector program."""
        source = (EXAMPLE_DIR / filename).read_text(encoding="utf-8")
        code = encode_program(parse_source(source))
        machine = VirtualMachine(code)
        machine.run()
        return machine

    def check_vector(self, filename: str, expected: list[int]) -> None:
        """Check source preservation and the negated destination vector."""
        machine = self.execute_example(filename)
        source = [machine.memory[SOURCE_BASE + i] for i in range(VECTOR_LENGTH)]
        result = [
            machine.memory[DESTINATION_BASE + i] for i in range(VECTOR_LENGTH)
        ]
        self.assertEqual(source, expected)
        self.assertEqual(result, [-value for value in expected])

    def test_main_task_vector(self) -> None:
        """Negate ten values and write the result into a new vector."""
        expected = [9, 1, 0, 2, 5, 11, 42, 99, 255, 1024]
        self.check_vector("vector_task.csv", expected)

    def test_three_demonstration_programs(self) -> None:
        """Run three programs using different input data."""
        cases = {
            "vector_example_1.csv": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
            "vector_example_2.csv": [0, 10, 20, 30, 40, 50, 60, 70, 80, 90],
            "vector_example_3.csv": [3, 7, 12, 18, 25, 33, 42, 52, 63, 75],
        }
        for filename, values in cases.items():
            with self.subTest(filename=filename):
                self.check_vector(filename, values)

    def test_dump_contains_result_vector(self) -> None:
        """Write and inspect a CSV dump for the task output range."""
        machine = self.execute_example("vector_task.csv")
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "memory.csv"
            machine.write_dump(target, DESTINATION_BASE, DESTINATION_BASE + 9)
            with target.open(encoding="utf-8", newline="") as source:
                rows = list(csv.DictReader(source))
        values = [int(row["value"]) for row in rows]
        expected = [-9, -1, 0, -2, -5, -11, -42, -99, -255, -1024]
        self.assertEqual(values, expected)


if __name__ == "__main__":
    unittest.main()
