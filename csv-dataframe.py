import pandas as pd


def clean_csv_data(input_file="data.csv", output_file="cleaned_data.csv"):
    df = pd.read_csv(input_file)

    df["Name"] = df["Name"].fillna("Unknown")
    df["Age"] = df["Age"].fillna(28)
    df["Salary"] = df["Salary"].fillna(55000)

    df["Age"] = df["Age"].astype(float)
    df["Salary"] = df["Salary"].astype(int)

    df.to_csv(output_file, index=False)

    return df


def main():
    # Create sample data
    sample = pd.DataFrame({
        "Name": ["Alice", "Bob", None],
        "Age": [25, None, 30],
        "Salary": [50000, 60000, None]
    })

    # Save it so read_csv() can read it
    sample.to_csv("data.csv", index=False)

    df = pd.read_csv("data.csv")

    print("Original data:")
    print(df)

    print("\nMissing values:")
    print(df.isna().sum())

    cleaned = clean_csv_data("data.csv", "cleaned_data.csv")

    print("\nCleaned data:")
    print(cleaned)

    print("\nData saved to: cleaned_data.csv")


if __name__ == "__main__":
    main()