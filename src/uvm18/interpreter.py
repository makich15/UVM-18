"""Interpreter for the educational VM variant 18."""

import argparse
import csv
from pathlib import Path

from uvm18.instruction_set import (
    OPCODE_LOAD_CONST,
    OPCODE_NEG,
    OPCODE_READ,
    OPCODE_WRITE,
    OPCODES,
)

MEMORY_DEFAULT = 0
REGISTER_COUNT = 8
MIN_ADDRESS = 0


def decode_instruction(
    memory: dict[int, int], pc: int
) -> tuple[dict[str, int], int]:
    """Decode one instruction from unified byte-addressable memory."""
    first_byte = memory.get(pc)
    if first_byte is None:
        raise ValueError(f"No instruction byte at address {pc}")
    opcode = first_byte & 0x1F
    if opcode not in OPCODES:
        raise ValueError(f"Unknown opcode {opcode} at address {pc}")
    spec = OPCODES[opcode]
    try:
        raw = bytes(memory[pc + offset] for offset in range(spec.size))
    except KeyError as error:
        raise ValueError(f"Truncated instruction at address {pc}") from error
    word = int.from_bytes(raw, byteorder="little", signed=False)
    fields = {"A": opcode}
    for field in spec.fields:
        mask = (1 << field.width) - 1
        fields[field.name] = (word >> field.shift) & mask
    return fields, spec.size


class VirtualMachine:
    """Execute bytecode with shared code/data memory and eight registers."""

    def __init__(self, program: bytes) -> None:
        """Load program bytes into the unified memory address space."""
        self.memory = {index: value for index, value in enumerate(program)}
        self.program_size = len(program)
        self.registers = [MEMORY_DEFAULT] * REGISTER_COUNT
        self.pc = MIN_ADDRESS
        self.executed = MIN_ADDRESS

    def execute_basic(self, instruction: dict[str, int]) -> None:
        """Execute the basic and unary arithmetic instructions."""
        opcode = instruction["A"]
        if opcode == OPCODE_LOAD_CONST:
            self.registers[instruction["B"]] = instruction["C"]
        elif opcode == OPCODE_READ:
            address = self.registers[instruction["B"]] + instruction["C"]
            self.registers[instruction["D"]] = self.memory.get(
                address, MEMORY_DEFAULT
            )
        elif opcode == OPCODE_WRITE:
            self.memory[instruction["C"]] = self.registers[instruction["B"]]
        elif opcode == OPCODE_NEG:
            self.registers[instruction["B"]] = -self.registers[instruction["C"]]
        else:
            raise ValueError(f"Unsupported opcode: {opcode}")

    def run(self) -> int:
        """Execute instructions and return the number of commands run."""
        while self.pc < self.program_size:
            instruction, size = decode_instruction(self.memory, self.pc)
            self.execute_basic(instruction)
            self.pc += size
            self.executed += 1
        return self.executed

    def write_dump(self, path: str | Path, start: int, end: int) -> None:
        """Write inclusive memory range to a two-column CSV dump."""
        if start < MIN_ADDRESS or end < start:
            raise ValueError("Invalid memory dump range")
        output_path = Path(path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("w", encoding="utf-8", newline="") as output:
            writer = csv.writer(output)
            writer.writerow(["address", "value"])
            for address in range(start, end + 1):
                value = self.memory.get(address, MEMORY_DEFAULT)
                writer.writerow([address, value])


def build_argument_parser() -> argparse.ArgumentParser:
    """Create the interpreter command-line argument parser."""
    parser = argparse.ArgumentParser(
        description="Interpreter for UVM variant 18"
    )
    parser.add_argument(
        "--input", "-i", required=True, help="Machine code file"
    )
    parser.add_argument(
        "--dump", "-d", required=True, help="CSV memory dump path"
    )
    parser.add_argument(
        "--start", type=int, required=True, help="First dump address"
    )
    parser.add_argument(
        "--end", type=int, required=True, help="Last dump address"
    )
    return parser


def main() -> int:
    """Run the VM and save the requested memory range."""
    arguments = build_argument_parser().parse_args()
    try:
        program = Path(arguments.input).read_bytes()
        machine = VirtualMachine(program)
        count = machine.run()
        machine.write_dump(arguments.dump, arguments.start, arguments.end)
    except (OSError, ValueError) as error:
        print(f"Interpreter error: {error}")
        return 1
    print(f"Executed commands: {count}")
    print(f"Memory dump: {arguments.dump}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
