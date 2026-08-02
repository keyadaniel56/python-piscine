import pandas as pd


def main():
    # First DataFrame: ID, Name, and Score
    df1 = pd.DataFrame({
        "ID": [1, 2, 3],
        "Name": ["Alice", "Bob", "Charlie"],
        "Score": [85, 90, 78]
    })

    # Second DataFrame: ID, Subject, and Grade
    df2 = pd.DataFrame({
        "ID": [2, 3, 4],
        "Subject": ["Math", "Science", "History"],
        "Grade": ["A", "B", "C"]
    })

    # Inner Join: only matching rows (common IDs)
    inner = pd.merge(df1, df2, on="ID", how="inner")
    print("Inner Join:")
    print(inner)
    print()

    # Left Join: all rows from the left DataFrame + matches
    left = pd.merge(df1, df2, on="ID", how="left")
    print("Left Join:")
    print(left)
    print()

    # Outer Join: all rows from both DataFrames
    outer = pd.merge(df1, df2, on="ID", how="outer")
    print("Outer Join:")
    print(outer)


if __name__ == "__main__":
    main()