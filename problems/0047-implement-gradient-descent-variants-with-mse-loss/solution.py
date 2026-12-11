import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    # Your code here
    y = y.reshape(-1,1)
    m,n = X.shape
    w =weights.reshape(-1,1)
    

    if method == 'batch':
        c = 2*learning_rate/m
        for _ in range(n_epochs):
            residue_X = np.matmul(X.T,(np.matmul(X,w)-y))
            w = w-c*residue_X

    if method =='stochastic':
        c = 2*learning_rate
        for _ in range(n_epochs):
            for i in range(m):
                row =X[i].reshape(1,n)
                residue_X = np.matmul(row.T,np.matmul(row,w)-y[i])
                w = w-c*residue_X
    if method == 'mini_batch':
        c = 2*learning_rate/batch_size
        for _ in range(n_epochs):
            for i in range(0, m, batch_size):
                X_batch = X[i : i + batch_size]
                y_batch = y[i : i + batch_size]
                c = 2 * learning_rate / len(X_batch)
                residue_X = np.matmul(X_batch.T, np.matmul(X_batch, w) - y_batch)
                w = w - c * residue_X

    return w.flatten()     

