import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Set a random seed for reproducible results
np.random.seed(42)


def main():
    # Generate a DataFrame with randomly distributed values for age and income
    data = pd.DataFrame({
        "Age": np.random.randint(18, 65, size=200),
        "Income": np.random.normal(50000, 15000, size=200)
    })

    # Histogram to visualize the distribution of income
    plt.figure()
    plt.hist(data["Income"], bins=20, color="skyblue", edgecolor="black")
    plt.xlabel("Income")
    plt.ylabel("Frequency")
    plt.title("Income Distribution")
    plt.show()
    print("Histogram: Income distribution displayed")

    # Scatter plot to show the relationship between age and income
    plt.figure()
    plt.scatter(data["Age"], data["Income"], color="coral", alpha=0.6)
    plt.xlabel("Age")
    plt.ylabel("Income")
    plt.title("Age vs Income Relationship")
    plt.show()
    print("Scatter Plot: Age vs Income relationship displayed")


if __name__ == "__main__":
    main()