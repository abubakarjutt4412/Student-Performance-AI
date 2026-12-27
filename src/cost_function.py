
import numpy as np


def mean_squared_error(y_actual, y_predicted):

    errors = y_actual - y_predicted

    squared_errors = errors ** 2

    mse = np.mean(squared_errors)

    return mse
