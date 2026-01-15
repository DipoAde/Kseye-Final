"""
Reads a CSV of borrowed books, identifies overdue unreturned books, and writes them to a CSV.
"""

import pandas as pd
import numpy as np
import argparse


MANDATORY_COLUMNS = ['book_id','borrower_id','due_date','returned']

def clean_data(df):
    df = df.copy()

    df["due_date"] = df["due_date"].replace(["", "NONE"], np.nan)
    df["returned"] = df["returned"].replace(["", "NONE"], np.nan)

    df["due_date"] = pd.to_datetime(df["due_date"], errors="coerce")

    valid_returned = df["returned"].astype(str).str.lower().isin(
        ["true", "false", "1", "0", "yes", "no"]
    )
    df.loc[~valid_returned, "returned"] = np.nan

    df["returned"] = df["returned"].astype(str).str.lower().isin(["true", "1", "yes"])

    return df



def filter_overdue_books(df):
    
    rows_to_drop = df[MANDATORY_COLUMNS].isnull().any(axis=1)
    for index, row in df[rows_to_drop].iterrows():
        missing_columns = [col for col in MANDATORY_COLUMNS if pd.isnull(row[col])]
        print(f"Row {index} dropped due to missing values in: {missing_columns}")
    df = df.dropna(subset=MANDATORY_COLUMNS)
    today = pd.Timestamp.today().normalize()
    df["is_overdue"] = df["due_date"] < today
    overdue_df = df[df["is_overdue"] & (~df["returned"])]
    return overdue_df


if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        description="Generate a CSV of overdue borrowed books"
    )
    parser.add_argument(
        "input",
        help="Path to input CSV file"
    )
    parser.add_argument(
        "-o", "--output",
        default="overdue_books.csv",
        help="Output CSV file (default: overdue_books.csv)"
    )

    args = parser.parse_args()

    input_path = args.input
    output_path = args.output

    try:
        df = pd.read_csv(input_path)
    except FileNotFoundError:
        print(f"Error: file not found -> {input_path}")
        exit(1)
    except pd.errors.EmptyDataError:
        print(f"Error: file is empty -> {input_path}")
        exit(1)
    except Exception as e:
        print(f"Error reading file {input_path}: {e}")
        exit(1)

    cleaned_data = clean_data(df)
    filtered_data = filter_overdue_books(cleaned_data)
    filtered_data.to_csv(output_path, index=False)






