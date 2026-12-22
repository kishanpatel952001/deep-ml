# --- cell 1 ---
import numpy as np

def train(X, y, W, b):
    """
    Train linear regression weights on standardized data.
    
    Args:
        X: numpy array of shape (n_samples, n_features) -- standardized features
        y: numpy array of shape (n_samples,) -- standardized targets
        W: numpy array of shape (n_features,) -- initial random weights
        b: float -- initial bias (0.0)
    
    Returns:
        W: numpy array of shape (n_features,) -- trained weights
        b: float -- trained bias
    """
    # TODO: implement your training strategy here
    # You can use ANY approach: gradient descent, normal equation,
    # momentum, adaptive learning rates, mini-batching, etc
    m,n = X.shape
    X = np.insert(X,0,1,axis =1)
    w = np.insert(W,0,b)
    batchsize = min(32,m)
    n_iterations=1000
    beta1 =  0.9
    beta2 = 0.999
    lr = 0.05 
    mt = np.zeros_like(w)
    vt=np.zeros_like(w)
    t=0
    
    
    for i in range(n_iterations):
        index = np.random.choice(m, size=batchsize, replace=False)
        x = X[index]
        y1 = y[index]
        grad = (2/index.size)*(x.T @(x @ w -y1))
        
        t +=1
        mt = beta1 *mt + (1-beta1)*grad
        vt = beta2 *vt + (1-beta2)*(grad**2)
        
        m_hat = mt / (1 - beta1 ** t)
        v_hat = vt / (1 - beta2 ** t)
        
        w = w - lr * m_hat / (np.sqrt(v_hat) + 1e-8)
    return w[1:],w[0]