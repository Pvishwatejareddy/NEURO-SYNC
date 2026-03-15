import pandas as pd


def read_csv(file_path):

    df = pd.read_csv(file_path)

    # convert dataset summary to text
    summary = df.describe().to_string()

    return summary


def extract_dataset(file_path):

    if file_path.endswith(".csv"):
        return read_csv(file_path)

    else:
        return "Unsupported dataset format"