"""
Script to add random due dates to Jira CSV export
Run this script in the same folder as your jira(1).csv file
"""

import pandas as pd
from datetime import datetime, timedelta
import random

def add_random_due_dates(input_file, output_file=None):
    """Add random due dates to Jira CSV export"""

    # Read the CSV
    print(f"Reading {input_file}...")
    df = pd.read_csv(input_file)

    print(f"Found {len(df)} rows")
    print(f"Columns: {', '.join(df.columns)}")

    # Find the due date column (case-insensitive)
    due_date_col = None
    for col in df.columns:
        if col.lower().strip() in ['due date', 'duedate', 'due']:
            due_date_col = col
            break

    if not due_date_col:
        print("ERROR: Could not find 'Due date' column")
        print(f"Available columns: {', '.join(df.columns)}")
        return

    print(f"\nFound due date column: '{due_date_col}'")
    print(f"Column type: {df[due_date_col].dtype}")

    # Convert column to object type to allow string dates
    df[due_date_col] = df[due_date_col].astype('object')

    # Count empty due dates
    empty_count = df[due_date_col].isna().sum()
    print(f"Empty due dates: {empty_count}")

    if empty_count == 0:
        print("All rows already have due dates!")
        return

    # Generate random due dates (between today and 6 months from now)
    today = datetime.now()

    for idx, row in df.iterrows():
        if pd.isna(row[due_date_col]) or row[due_date_col] == '':
            # Generate random date between today and 180 days from now
            random_days = random.randint(0, 180)
            random_date = today + timedelta(days=random_days)
            df.loc[idx, due_date_col] = random_date.strftime('%Y-%m-%d')

    # Save the file
    if output_file is None:
        output_file = input_file.replace('.csv', '_with_dates.csv')

    df.to_csv(output_file, index=False)
    print(f"\n✅ Updated file saved as: {output_file}")
    print(f"   - Total rows: {len(df)}")
    print(f"   - Due dates added: {empty_count}")

if __name__ == "__main__":
    import sys

    # Check if file path is provided
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    else:
        # Default to looking for jira(1).csv
        input_file = "jira(1).csv"

    try:
        add_random_due_dates(input_file)
    except FileNotFoundError:
        print(f"ERROR: File not found: {input_file}")
        print("\nUsage:")
        print("  python add_dates_to_jira.py")
        print("  python add_dates_to_jira.py path/to/your/file.csv")
    except Exception as e:
        print(f"ERROR: {str(e)}")
