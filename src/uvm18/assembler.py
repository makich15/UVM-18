"""Command-line assembler for educational VM variant 18."""

import argparse
import json
from pathlib import Path

from uvm18.encoder import encode_program
from uvm18.parser import parse_source


def build_argument_parser() -> argparse.ArgumentParser:
    """Create the assembler command-line argument parser."""
    parser = argparse.ArgumentParser(
        description="Assembler for UVM variant 18"
    )
    parser.add_argument("--input", "-i", required=True, help="CSV source file")
    parser.add_argument(
        "--output", "-o", required=True, help="Binary output file"
    )
    parser.add_argument(
        "--test", action="store_true", help="Print IR and bytes"
    )
    return parser


def format_intermediate(instructions: list[dict[str, int | str]]) -> str:
    """Return the intermediate representation as readable JSON."""
    return json.dumps(instructions, ensure_ascii=False, indent=2)


def main() -> int:
    """Run the assembler CLI and report user input errors cleanly."""
    arguments = build_argument_parser().parse_args()
    try:
        source = Path(arguments.input).read_text(encoding="utf-8")
        instructions = parse_source(source)
        machine_code = encode_program(instructions)
        output_path = Path(arguments.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(machine_code)
    except (OSError, ValueError) as error:
        print(f"Assembler error: {error}")
        return 1
    print(format_intermediate(instructions))
    print(f"Assembled commands: {len(instructions)}")
    print(f"Binary size: {len(machine_code)} bytes")
    if arguments.test:
        formatted = ", ".join(
            f"0x{byte:02X}" for byte in machine_code
        )
        print("Machine code: " + formatted)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
