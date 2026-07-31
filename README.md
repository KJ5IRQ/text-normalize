# text-normalize

Normalize text files: NFC Unicode normalization and trailing-whitespace cleanup.

Reads from a file path or stdin, prints the normalized result to stdout.

## Usage

```bash
# Normalize a file
text-normalize path/to/file.txt

# Normalize stdin
echo "Café" | text-normalize -

# Exit codes:
#   0 — already normalized
#   1 — normalized (output written)
#   2 — error
```

## Install

Requires Python 3.11 or later.

```bash
pip install .
```
