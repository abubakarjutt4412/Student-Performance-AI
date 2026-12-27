
import numpy as np


class LinearRegression:

    def __init__(self, input_features):
        # Initialize weights with zeros
        self.weights = np.zeros(input_features)

        # Initialize bias with zero
        self.bias = 0.0

    def predict(self, X):
        # Calculate predicted values
        predictions = np.dot(X, self.weights) + self.bias

        return predictions
