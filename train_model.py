import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

def train_salary_model():
    # 1. Sample dataset: Years of Experience vs Salary (in LPA)
    data = {
        "Experience":[1,2,3,4,5,6,7,8],
        "Salary": [4.5, 6.0, 8.5, 10.0, 12.5, 15.0, 18.0, 21.0]
    }
    df = pd.DataFrame(data)
    print("Training Data:\n", df)

    # 2. Separate input feature (X) and target output (y)
    X = df[["Experience"]]  # Input must be 2D
    y = df["Salary"]        # Output is 1D

    # 3. Initialize and Train the Machine Learning Model
    model = LinearRegression()
    model.fit(X, y)
    print("\nModel training completed!")

    # 4. Test the model with a new value (e.g., 5.5 years experience)
    test_exp = pd.DataFrame({"Experience": [5.5]})
    predicted_salary = model.predict(test_exp)
    print(f"Predicted Salary for 5.5 years experience: {predicted_salary[0]:.2f} LPA")

    # 5. Save the trained model to a file (Crucial for MLOps!)
    joblib.dump(model, "salary_model.pkl")
    print("Model saved successfully as 'salary_model.pkl'!")

if __name__ == "__main__":
    train_salary_model()
