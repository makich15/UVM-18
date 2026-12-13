"""Parse the CSV assembly language into an intermediate representation."""

import csv
from io import StringIO

from uvm18.instruction_set import INSTRUCTIONS, MIN_OPERAND


def parse_integer(value: str, field: str, line_number: int, width: int) -> int:
    """Parse and validate a non-negative integer operand."""
    try:
        number = int(value.strip(), 0)
    except ValueError as error:
        raise ValueError(
            f"Line {line_number}: {field} must be an integer: {value!r}"
        ) from error
    maximum = (1 << width) - 1
    if number < MIN_OPERAND or number > maximum:
        raise ValueError(
            f"Line {line_number}: {field} must be in range 0..{maximum}"
        )
    return number


def parse_row(row: list[str], line_number: int) -> dict[str, int | str]:
    """Convert one CSV row into a validated instruction dictionary."""
    if not row or not row[0].strip():
        raise ValueError(f"Line {line_number}: empty instruction")
    mnemonic = row[0].strip().upper()
    if mnemonic not in INSTRUCTIONS:
        message = f"Line {line_number}: unknown instruction {mnemonic!r}"
        raise ValueError(message)
    spec = INSTRUCTIONS[mnemonic]
    if len(row) != len(spec.fields) + 1:
        expected = len(spec.fields)
        raise ValueError(
            f"Line {line_number}: {mnemonic} expects {expected} operands"
        )
    instruction: dict[str, int | str] = {"mnemonic": mnemonic, "A": spec.opcode}
    for value, field_spec in zip(row[1:], spec.fields):
        instruction[field_spec.name] = parse_integer(
            value, field_spec.name, line_number, field_spec.width
        )
    return instruction


def parse_source(source: str) -> list[dict[str, int | str]]:
    """Parse CSV source; blank lines and lines starting with # are ignored."""
    instructions = []
    reader = csv.reader(StringIO(source), skipinitialspace=True)
    for line_number, row in enumerate(reader, start=1):
        if not row or not any(cell.strip() for cell in row):
            continue
        if row[0].lstrip().startswith("#"):
            continue
        instructions.append(parse_row(row, line_number))
    if not instructions:
        raise ValueError("The source program contains no instructions")
    return instructions
