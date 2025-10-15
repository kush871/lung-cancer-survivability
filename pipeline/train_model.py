from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
import joblib

def train_model(df):
    # Drop unsupported columns
    df = df.drop(columns=['country', 'diagnosis_date', 'end_treatment_date'])

    X = df.drop(columns=['survived'])
    y = df['survived']


    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )

    # Handle class imbalance
    scale_pos_weight = len(y_train[y_train == 0]) / len(y_train[y_train == 1])

    # Train XGBoost model
    model = XGBClassifier(
        scale_pos_weight=scale_pos_weight,
        eval_metric='logloss',
        random_state=42
    )
    model.fit(X_train, y_train)

    # Save model
    joblib.dump(model, 'models/xgb_model.pkl')

    return model, X_test, y_test
