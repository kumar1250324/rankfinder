# Student Rank Project

This project extracts student scores and ranks from a PDF file containing columns:
`S.No. | Roll Number | Application ID | Total Score (Out of 300) | Result`.

## Setup

```bash
pip install -r requirements.txt
```

## Usage

To extract and rank all students:

```bash
python src/main.py data/students_scores.pdf
```

To get rank for a specific roll number:

```bash
python src/main.py data/students_scores.pdf --roll 123456
```

