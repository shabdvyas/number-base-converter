# Number Base Converter

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Convert numbers between binary, octal, decimal and hexadecimal.

## Features
- Supports binary, octal, decimal and hexadecimal (with or without 0b/0o/0x prefixes)
- One-shot CLI mode: `python3 number_base_converter.py 255 dec hex`
- Interactive mode with clear error messages
- `--demo` flag with common conversions

## How to Run
```bash
python3 number_base_converter.py --demo
python3 number_base_converter.py 255 dec hex
python3 number_base_converter.py
```

## Example output
```
Number Base Converter - demo
  255 (dec) = 0xff (hex)
  255 (dec) = 0b11111111 (bin)
  11111111 (bin) = 255 (dec)
  ff (hex) = 255 (dec)
  777 (oct) = 511 (dec)
```

## Author
Shabd Vyas
