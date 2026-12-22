# Cell 1
import numpy as np

def mae(y_true, y_pred):
    """
    Calculate Mean Absolute Error between two arrays.

    Parameters:
        y_true (numpy.ndarray): Array of true values
        y_pred (numpy.ndarray): Array of predicted values

    Returns:
        float: Mean Absolute Error
    """
    # Your code here
    if y_true.shape != y_pred.shape : raise ValueError (" Shape not same")
    if y_true.size ==0 : raise ValueError("Cant operate on empty array")
    return np.mean(np.abs(y_true - y_pred))