import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Set a random seed for reproducible results
np.random.seed(42)


def main():
    # Create a time-series DataFrame with a Date column and random values
    dates = pd.date_range(start="2024-01-01", periods=30, freq="D")
    data = pd.DataFrame({
        "Date": dates,
        "Sales": np.random.randint(50, 200, size=30)
    })

    # Compute a rolling mean with a window of 7 days
    data["Rolling Mean"] = data["Sales"].rolling(window=7).mean()

    # Display the DataFrame with the rolling mean
    print("Daily sales with 7-day rolling mean:")
    print(data.set_index("Date"))
    print()

    # Plot the original data and rolling mean on the same graph
    plt.figure(figsize=(10, 5))
    plt.plot(data["Date"], data["Sales"], label="Daily Sales", color="skyblue")
    plt.plot(data["Date"], data["Rolling Mean"], label="7-Day Rolling Mean", color="coral")
    plt.xlabel("Date")
    plt.ylabel("Sales")
    plt.title("Daily Sales with 7-Day Rolling Mean")
    plt.legend()
    plt.tight_layout()
    plt.savefig("rolling_mean.png")
    print("Plot saved to: rolling_mean.png")


if __name__ == "__main__":
    main()