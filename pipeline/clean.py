import pandas as pd

def clean_data(df):
    # Standardize column names
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

    # Parse dates
    df['diagnosis_date'] = pd.to_datetime(df['diagnosis_date'], errors='coerce')
    df['end_treatment_date'] = pd.to_datetime(df['end_treatment_date'], errors='coerce')

    # Calculate treatment duration
    df['treatment_duration_days'] = (df['end_treatment_date'] - df['diagnosis_date']).dt.days

    return df