"""Number Base Converter - convert between binary, octal, decimal and hexadecimal.
Usage:
    python3 number_base_converter.py --demo
    python3 number_base_converter.py 255 dec hex
    python3 number_base_converter.py          # interactive mode
"""
import sys

BASES = {"bin": 2, "binary": 2, "oct": 8, "octal": 8, "dec": 10, "decimal": 10, "hex": 16, "hexadecimal": 16}
PREFIX = {2: "0b", 8: "0o", 10: "", 16: "0x"}

def parse_number(text, base_name):
    base = BASES[base_name.lower()]
    text = text.strip().lower()
    for p in ("0b", "0o", "0x"):
        if text.startswith(p):
            text = text[2:]
    return int(text, base)

def format_number(value, base_name):
    base = BASES[base_name.lower()]
    if base == 2:
        return bin(value)
    if base == 8:
        return oct(value)
    if base == 10:
        return str(value)
    return hex(value)

def convert(text, from_base, to_base):
    return format_number(parse_number(text, from_base), to_base)

def demo():
    print("Number Base Converter - demo")
    for text, f, t in [("255", "dec", "hex"), ("255", "dec", "bin"), ("11111111", "bin", "dec"), ("ff", "hex", "dec"), ("777", "oct", "dec")]:
        print(f"  {text} ({f}) = {convert(text, f, t)} ({t})")

def interactive():
    print("Number Base Converter (bin / oct / dec / hex). Type 'q' to quit.")
    while True:
        try:
            raw = input("\nEnter number and its base, e.g. '255 dec' (or q): ").strip()
            if raw.lower() in ("q", "quit", "exit"):
                break
            text, from_base = raw.split()
            to_base = input("Convert to (bin/oct/dec/hex): ").strip()
            print(f"{text} ({from_base}) = {convert(text, from_base, to_base)} ({to_base})")
        except Exception as e:
            print(f"Error: {e}. Try e.g. '255 dec' then 'hex'.")
        except KeyboardInterrupt:
            break

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--demo" in argv:
        demo(); return 0
    if len(argv) == 3:
        try:
            print(convert(argv[0], argv[1], argv[2])); return 0
        except Exception as e:
            print(f"Error: {e}"); return 1
    if len(argv) == 1 and argv[0] in ("-h", "--help"):
        print(__doc__); return 0
    interactive(); return 0

if __name__ == "__main__":
    raise SystemExit(main())
