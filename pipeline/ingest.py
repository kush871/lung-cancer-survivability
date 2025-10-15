import pandas as pd

def load_data(path='data/dataset_med.csv'):
    df = pd.read_csv(path, encoding='utf-8', sep=',', engine='python')
    print(f"Loaded dataset with shape: {df.shape}")
    return df
