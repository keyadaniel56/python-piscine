import glob
import os

import pandas as pd


def load_csv_files(directory="."):
    """Load all CSV files from a directory and return a list of DataFrames."""
    csv_files = glob.glob(os.path.join(directory, "*.csv"))
    # Exclude the output file and empty files
    csv_files = [
        f for f in csv_files
        if os.path.basename(f) != "merged_data.csv" and os.path.getsize(f) > 0
    ]
    df_list = []
    for file in csv_files:
        df = pd.read_csv(file)
        df_list.append(df)
    return df_list, csv_files


def merge_csvs(directory="."):
    """Merge all CSV files, remove duplicates, and sort by a column."""
    df_list, csv_files = load_csv_files(directory)

    if not df_list:
        return None, 0, 0, 0

    merged = pd.concat(df_list, ignore_index=True)
    total_before = len(merged)

    cleaned = merged.drop_duplicates()
    duplicates = total_before - len(cleaned)

    # Sort by the first column if it exists
    if len(cleaned.columns) > 0:
        cleaned = cleaned.sort_values(cleaned.columns[0]).reset_index(drop=True)

    return cleaned, len(csv_files), total_before, duplicates


def main():
    # Create sample CSV files
    sample1 = pd.DataFrame({
        "Name": ["Alice", "Bob", "Charlie", "Alice", "David"],
        "Age": [25, 30, 35, 25, 40],
        "City": ["New York", "Los Angeles", "Chicago", "New York", "Houston"]
    })
    sample2 = pd.DataFrame({
        "Name": ["Eve", "Frank", "Grace", "Bob", "Henry"],
        "Age": [28, 32, 27, 30, 45],
        "City": ["Phoenix", "Philadelphia", "San Antonio", "Los Angeles", "Dallas"]
    })
    sample3 = pd.DataFrame({
        "Name": ["Ivy", "Jack", "Alice", "Kevin", "Grace"],
        "Age": [22, 38, 25, 33, 27],
        "City": ["San Jose", "Austin", "New York", "Jacksonville", "San Antonio"]
    })

    sample1.to_csv("data1.csv", index=False)
    sample2.to_csv("data2.csv", index=False)
    sample3.to_csv("data3.csv", index=False)

    merged, num_files, total_before, duplicates = merge_csvs()

    if merged is None:
        print("No CSV files found.")
        return

    total_after = len(merged)

    print(f"Loaded {num_files} CSV files")
    print(f"Total rows before cleaning: {total_before}")
    print(f"Duplicate rows found: {duplicates}")
    print(f"Total rows after cleaning: {total_after}")
    print()
    print("Merged data preview:")
    print(merged.head(3))
    print()
    print("Data saved to: merged_data.csv")

    merged.to_csv("merged_data.csv", index=False)


if __name__ == "__main__":
    main()