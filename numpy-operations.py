import numpy as np
import pandas as pd


def main():
    np.random.seed(0)

    df = pd.DataFrame(np.random.rand(3, 3), columns=["A", "B", "C"])

    print("Original DataFrame:")
    print(df)

    # Element-wise arithmetic operations
    add_result = df + 1
    sub_result = df - 1
    mul_result = df * 2
    div_result = df / 2

    # NumPy universal functions
    log_result = np.log(df)
    exp_result = np.exp(df)
    sqrt_result = np.sqrt(df)

    print("\nElement-wise operations:")
    print(add_result)

    print("\nUniversal functions (sqrt):")
    print(sqrt_result)

    # Statistical summary
    mean = np.mean(df.values)
    std = np.std(df.values)

    print("\nStatistical summary:")
    print(f"Mean: {mean:.6f}")
    print(f"Standard Deviation: {std:.6f}")


if __name__ == "__main__":
    main()