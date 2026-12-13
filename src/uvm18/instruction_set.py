"""Instruction metadata for educational VM variant 18."""

from dataclasses import dataclass

ZERO = 0
MIN_OPERAND = 0
OPCODE_LOAD_CONST = 30
OPCODE_READ = 22
OPCODE_WRITE = 17
OPCODE_NEG = 13


@dataclass(frozen=True)
class FieldSpec:
    """Describe a named bit field in a machine instruction."""

    name: str
    shift: int
    width: int


@dataclass(frozen=True)
class InstructionSpec:
    """Describe an instruction opcode, byte size and operands."""

    mnemonic: str
    opcode: int
    size: int
    fields: tuple[FieldSpec, ...]


INSTRUCTIONS = {
    "LOAD_CONST": InstructionSpec(
        "LOAD_CONST", OPCODE_LOAD_CONST, 4,
        (FieldSpec("B", 5, 3), FieldSpec("C", 8, 21)),
    ),
    "READ": InstructionSpec(
        "READ", OPCODE_READ, 3,
        (
            FieldSpec("B", 5, 3),
            FieldSpec("C", 8, 8),
            FieldSpec("D", 16, 3),
        ),
    ),
    "WRITE": InstructionSpec(
        "WRITE", OPCODE_WRITE, 4,
        (FieldSpec("B", 5, 3), FieldSpec("C", 8, 23)),
    ),
    "NEG": InstructionSpec(
        "NEG", OPCODE_NEG, 2,
        (FieldSpec("B", 5, 3), FieldSpec("C", 8, 3)),
    ),
}

OPCODES = {spec.opcode: spec for spec in INSTRUCTIONS.values()}
