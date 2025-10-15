import pandas as pd
from sklearn.preprocessing import StandardScaler

def transform_data(df):
    # One-hot encode categorical columns
    df = pd.get_dummies(df, columns=['smoking_status', 'treatment_type', 'cancer_stage'])

    # Map binary categories
    df['gender'] = df['gender'].map({'Male': 0, 'Female': 1})
    df['family_history'] = df['family_history'].map({'No': 0, 'Yes': 1})

    # Scale numerical features
    num_cols = ['age', 'bmi', 'cholesterol_level', 'treatment_duration_days']
    scaler = StandardScaler()
    df[num_cols] = scaler.fit_transform(df[num_cols])

    return df
