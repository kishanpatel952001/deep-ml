import numpy as np

def mini_batch_gd_step(X: np.ndarray, y: np.ndarray, weights: np.ndarray, bias: float, batch_indices: list, lr: float) -> np.ndarray:
    """
    Perform one mini-batch gradient descent update step for linear regression with MSE loss.
    Returns a 1D array of length D+1: updated weights followed by updated bias.
    """
    X= np.hstack((X,np.ones((X.shape[0], 1))))
    w = np.append(weights,bias)
    batch_size = len(batch_indices)

    return w - (2*lr/batch_size)*(X[batch_indices].T @ (X[batch_indices]@w - y[batch_indices]))
