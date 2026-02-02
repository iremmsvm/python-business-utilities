import pandas as pd


def analyze_csv(file_path):
    """
    Provides basic analysis for business datasets.
    """

    df = pd.read_csv(file_path)

    print("Dataset Overview")
    print("-" * 30)
    print(df.info())

    print("\nBasic Statistics")
    print("-" * 30)
    print(df.describe(include="all"))


if __name__ == "__main__":
    analyze_csv("cleaned_data.csv")
