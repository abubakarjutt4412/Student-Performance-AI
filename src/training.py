
import numpy as np
import pandas as pd

from src.model import LinearRegression
from src.cost_function import mean_squared_error


def train_model():

    # 1. Load dataset
    df = pd.read_csv("dataset/students.csv")

    X = df.drop(columns=["final_marks"]).values.astype(float)
    y = df["final_marks"].values.astype(float)

    # 2. Shuffle dataset
    np.random.seed(42)
    indices = np.random.permutation(len(X))

    # 3. Split dataset (80% training, 20% testing)
    split_index = int(len(X) * 0.8)

    train_indices = indices[:split_index]
    test_indices = indices[split_index:]

    X_train = X[train_indices]
    X_test = X[test_indices]

    y_train = y[train_indices]
    y_test = y[test_indices]

    # 4. Normalize features using training data
    X_min = X_train.min(axis=0)
    X_max = X_train.max(axis=0)

    X_train = (X_train - X_min) / (X_max - X_min)
    X_test = (X_test - X_min) / (X_max - X_min)

    # 5. Create Linear Regression model
    model = LinearRegression(input_features=4)

    learning_rate = 0.01
    epochs = 1000
    n = len(X_train)

    # 6. Gradient Descent
    for epoch in range(epochs):

        predictions = model.predict(X_train)

        errors = predictions - y_train

        dw = (2 / n) * np.dot(X_train.T, errors)
        db = (2 / n) * np.sum(errors)

        model.weights -= learning_rate * dw
        model.bias -= learning_rate * db

    # 7. Model Evaluation
    test_predictions = model.predict(X_test)

    test_mse = mean_squared_error(
        y_test,
        test_predictions
    )

    # 8. Return all required results
    return (
        model,
        X_min,
        X_max,
        test_mse,
        y_test,
        test_predictions
    )


if __name__ == "__main__":

    model, X_min, X_max, test_mse, y_test, test_predictions = train_model()

    print("MODEL TRAINING COMPLETE!")
    print("Weights:", model.weights)
    print("Bias:", model.bias)
    print("Test MSE:", round(test_mse, 4))
