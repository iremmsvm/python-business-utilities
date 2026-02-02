import pandas as pd


def clean_csv(file_path, output_path):
    """
    Cleans a CSV file by:
    - Removing empty rows
    - Standardizing column names
    - Removing duplicate rows
    """

    df = pd.read_csv(file_path)

    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
    df.dropna(how="all", inplace=True)
    df.drop_duplicates(inplace=True)

    df.to_csv(output_path, index=False)
    print("CSV cleaned and saved successfully.")


if __name__ == "__main__":
    clean_csv("sample_data.csv", "cleaned_data.csv")
