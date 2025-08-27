import pdfplumber
import pandas as pd

def extract_and_rank(pdf_path, roll_number):
    # Extract tables
    tables = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_tables = page.extract_tables()
            for table in page_tables:
                tables.append(table)

    if not tables:
        raise ValueError("No tables found in PDF.")

    # Convert first table to DataFrame
    df = pd.DataFrame(tables[0][1:], columns=tables[0][0])
    df.columns = [col.strip() for col in df.columns]

    # Clean score column
    score_col = "Total Score (Out of 300)"
    df[score_col] = pd.to_numeric(df[score_col], errors="coerce")

    # Rank students
    df["Rank"] = df[score_col].rank(method="dense", ascending=False).astype(int)

    # If searching by roll number
    if roll_number:
        result = df.loc[df["Roll Number"] == roll_number, ["Roll Number", score_col, "Rank"]]
        if result.empty:
            print(f"Roll Number {roll_number} not found.")
        else:
            print(result)
    else:
        print(df)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Extract student rank from PDF")
    parser.add_argument("pdf_path", help="Path to the PDF file")
    parser.add_argument("--roll", help="Roll number to search for", default=None)
    args = parser.parse_args()

    extract_and_rank(args.pdf_path, args.roll)
