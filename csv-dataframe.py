import pandas as pd


def clean_csv_data(input_file="data.csv", output_file="cleaned_data.csv"):
    # Read the CSV file
    df = pd.read_csv(input_file)

    # Fill missing values
    df["Name"] = df["Name"].fillna("Unknown")
    df["Age"] = df["Age"].fillna(28)
    df["Salary"] = df["Salary"].fillna(55000)

    # Convert to correct data types
    df["Age"] = df["Age"].astype(float)
    df["Salary"] = df["Salary"].astype(int)

    # Save cleaned data
    df.to_csv(output_file, index=False)

    return df


def main():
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