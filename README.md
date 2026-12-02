# Grounded or Not

A Python-based tool that checks whether claims in an AI-generated answer are supported by a reference document.

## What does it do?

Grounded or Not takes:
- A reference document in PDF or TXT format.
- An AI-generated answer.

It splits the answer into individual claims and checks each claim against the reference document.

Each claim receives one of three verdicts:
- **Supported** – the claim has strong overlap with information in the reference.
- **Partially supported** – the claim has some overlap with the reference.
- **Unsupported** – the claim has little or no overlap with the reference.

## Features

- Checks AI-generated answers against reference documents.
- Supports PDF and TXT reference files.
- Splits answers into individual claims.
- Uses configurable similarity thresholds.
- Includes example cases and automated tests.
- Provides a command-line interface.

## Project structure

```text
grounded-or-not/
│
├── checker.py
├── config.py
├── document_loader.py
├── cli.py
├── examples.py
├── test_checker.py
├── test_document_loader.py
├── README.md
└── policy.txt
```

## Requirements

- Python 3.11 or later
- pypdf
- pytest (for running tests)

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd grounded-or-not
```

Install the dependencies:

```bash
python -m pip install pypdf pytest
```

## How to run

Start the command-line application:

```bash
python cli.py
```

1. Enter the path to a reference PDF or TXT file.
2. Enter the AI-generated answer.
3. Type `END` on a new line when you have finished entering the answer.
4. The tool displays a verdict for each claim.

## Run the tests

Run the automated tests with:

```bash
python -m pytest -v
```

## Limitations

- The checker currently relies on keyword overlap rather than a full understanding of meaning.
- It may not recognize synonyms, paraphrases, or claims expressed using different wording.
- It does not reliably detect contradictions or understand complex context.
- Similarity thresholds are manually configured and may need adjustment for different documents.
- Scanned PDFs containing images may not produce extractable text because OCR is not currently implemented.
- DOCX files are not currently supported.
- The verdicts are heuristic estimates and should not be treated as definitive proof that a claim is true or false.

## Future improvements

- Add semantic similarity to better understand paraphrased claims.
- Improve contradiction detection.
- Add OCR support for scanned PDFs.
- Support more document formats.
- Improve claim splitting and evaluation accuracy.

## Author

Created as a take-home project to explore checking AI-generated answers against reference information.