"""Encode intermediate instructions into little-endian machine code."""

from uvm18.instruction_set import INSTRUCTIONS


def encode_instruction(instruction: dict[str, int | str]) -> bytes:
    """Encode one validated instruction using its declared bit fields."""
    mnemonic = str(instruction["mnemonic"])
    spec = INSTRUCTIONS[mnemonic]
    word = spec.opcode
    for field_spec in spec.fields:
        value = int(instruction[field_spec.name])
        word |= value << field_spec.shift
    return word.to_bytes(spec.size, byteorder="little", signed=False)


def encode_program(instructions: list[dict[str, int | str]]) -> bytes:
    """Encode a sequence of instructions into one byte stream."""
    return b"".join(encode_instruction(item) for item in instructions)
