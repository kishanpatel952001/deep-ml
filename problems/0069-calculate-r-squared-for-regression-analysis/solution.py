
import numpy as np

def r_squared(y_true, y_pred):
    # Write your code here
    return 1-(np.sum((y_pred-y_true)**2))/np.sum((y_true - np.mean(y_true))**2)
    
