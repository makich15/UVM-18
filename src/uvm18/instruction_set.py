"""Instruction metadata for educational VM variant 18."""

from dataclasses import dataclass

ZERO = 0
MIN_OPERAND = 0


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
        "LOAD_CONST", 30, 4,
        (FieldSpec("B", 5, 3), FieldSpec("C", 8, 21)),
    ),
    "READ": InstructionSpec(
        "READ", 22, 3,
        (
            FieldSpec("B", 5, 3),
            FieldSpec("C", 8, 8),
            FieldSpec("D", 16, 3),
        ),
    ),
    "WRITE": InstructionSpec(
        "WRITE", 17, 4,
        (FieldSpec("B", 5, 3), FieldSpec("C", 8, 23)),
    ),
    "NEG": InstructionSpec(
        "NEG", 13, 2,
        (FieldSpec("B", 5, 3), FieldSpec("C", 8, 3)),
    ),
}

OPCODES = {spec.opcode: spec for spec in INSTRUCTIONS.values()}
