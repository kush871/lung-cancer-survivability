import pandas as pd

def load_data(path='data/dataset_med.csv'):
    # Bolt: Removing engine='python' to use the faster C engine
    df = pd.read_csv(path, encoding='utf-8', sep=',')
    print(f"Loaded dataset with shape: {df.shape}")
    return df
