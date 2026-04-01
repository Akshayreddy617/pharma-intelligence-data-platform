import pandas as pd

def extract_clinical_trials(file_path):
    try:
        # Read dataset
        df = pd.read_csv(file_path)

        print("✅ Dataset loaded successfully")
        print("📊 Number of records:", len(df))

        print("\n📌 Columns:")
        print(df.columns.tolist())

        return df

    except Exception as e:
        print("❌ Error loading dataset:", e)
        return None


if __name__ == "__main__":
    file_path = "../data/raw/clinical_trials.csv"

    data = extract_clinical_trials(file_path)

    if data is not None:
        print("\n🔍 First 5 rows:")
        print(data.head())