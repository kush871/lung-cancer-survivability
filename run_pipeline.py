from pipeline.ingest import load_data
from pipeline.clean import clean_data
from pipeline.transform import transform_data
from pipeline.train_model import train_model
from pipeline.evaluate import evaluate_model

def main():
    print("📥 Step 1: Loading data...")
    df = load_data()

    print("🧼 Step 2: Cleaning data...")
    df = clean_data(df)

    print("🔧 Step 3: Transforming data...")
    df = transform_data(df)

    print("🤖 Step 4: Training model...")
    model, X_test, y_test = train_model(df)

    print("📊 Step 5: Evaluating model...")
    evaluate_model(model, X_test, y_test)

    print("\n✅ Pipeline completed successfully!")

if __name__ == "__main__":
    main()
