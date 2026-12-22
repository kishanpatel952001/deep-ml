import numpy as np

def lr_range_finder(X, y, w0, a, b, n_steps):
    """
    Sweep learning rate from 10**a to 10**b over n_steps full-batch GD updates
    on a linear regression model (no bias). Return the list of MSE losses after
    each update.
    """
    lr = 10**(np.linspace(a,b,n_steps))
    m,n= X.shape

    def mse(lr):
        nonlocal w0
        w0 = w0 -(2*lr/m)* X.T @((X @ w0 ) -y)
        return ((X @ w0 - y) @ (X @ w0  - y).T)/m

    return [mse(l) for l in lr]

