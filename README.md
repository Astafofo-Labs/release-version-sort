# release-version-sort

Order stable release numbers and flag malformed version labels.

## Quick start

Python 3.12 with the standard library. Review the source before use.
From the project root, in a Unix-like shell, run

```sh
python3 src/main.py < examples/sample.json
```

## How it works

Input is a list of strings. Accept only three dot-separated nonnegative ASCII decimal integers, each up to 9 digits, no leading zeros except 0. Return valid as unique versions in descending numeric order. Return invalid in input order including repetitions. Prerelease labels are unsupported.

## Example input

```json
[
  "1.2.10",
  "1.10.0",
  "v1.0.0",
  "1.2.9"
]
```

## Expected output

```json
{
  "valid": [
    "1.10.0",
    "1.2.10",
    "1.2.9"
  ],
  "invalid": [
    "v1.0.0"
  ]
}
```

## Tests

```sh
python3 -m unittest discover -s tests -v
```

The suite checks 10 cases, including malformed JSON.
Malformed JSON should exit with status 2 and leave standard output empty.

## Scope

Use the input structure above. The tool reads one document into memory.
The examples use synthetic data. Inputs outside the documented schema are unsupported.

The CLI is in `src/main.py`. The calculation is in `src/tool.py`.
AI-assisted implementation generated through ASTAFOFO Forge.
