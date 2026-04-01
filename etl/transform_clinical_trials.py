import pandas as pd

def transform_data(file_path):

    df = pd.read_csv(file_path)

    print("Original Shape:", df.shape)

    # Clean column names
    df.columns = df.columns.str.lower().str.replace(" ", "_")

    # Remove duplicates
    df = df.drop_duplicates()

    # Handle missing values
    df = df.fillna("Unknown")

    # Convert enrollment to numeric
    if 'enrollment' in df.columns:
        df['enrollment'] = pd.to_numeric(df['enrollment'], errors='coerce')

    print("Cleaned Shape:", df.shape)

    df.to_csv("../data/processed/clinical_trials_cleaned.csv", index=False)

    return df


if __name__ == "__main__":
    file_path = "../data/raw/clinical_trials.csv"
    data = transform_data(file_path)
    print(data.head())