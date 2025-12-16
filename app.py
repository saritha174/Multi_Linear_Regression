import joblib

def load_model():
    """Load the trained MLR model"""
    try:
        model = joblib.load("mlr_model.pkl")
        print("Model loaded successfully!")
        return model
    except FileNotFoundError:
        print("Error: Model file 'mlr_model.pkl' not found. Please run train_model.py first.")
        exit()

def predict_index_price(model):
    """Take user input and predict index price"""
    print("\nEnter the input values to predict Index Price ↓")

    try:
        # year = int(input("Enter year (e.g., 2017): "))
        # month = int(input("Enter month (1–12): "))
        interest_rate = float(input("Enter interest rate (e.g., 2.5): "))
        unemployment_rate = float(input("Enter unemployment rate (e.g., 5.5): "))
    except ValueError:
        print("Invalid input! Please enter number values only.")
        return

    # Arrange inputs in required order
    user_input = [[interest_rate, unemployment_rate]]

    # Make prediction
    prediction = model.predict(user_input)[0]

    print("\nPredicted Index Price:", round(prediction, 2))

def main():
    model = load_model()
    predict_index_price(model)

if __name__ == "__main__":
    main()
