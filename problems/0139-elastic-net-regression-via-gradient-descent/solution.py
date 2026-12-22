import numpy as np

def elastic_net_gradient_descent(
    X: np.ndarray,
    y: np.ndarray,
    alpha1: float = 0.1,
    alpha2: float = 0.1,
    learning_rate: float = 0.01,
    max_iter: int = 1000,
    tol: float = 1e-4,
) -> tuple:
    # Implement Elastic Net regression here
    X = np.hstack((X,np.ones((X.shape[0],1))))
    m,n = X.shape
    w = np.zeros(n)

    def getgradient(A,theta,b,a1,a2):
        p,q = A.shape
        gradlasso= a1*np.sign(theta)
        gradlasso[-1]=0
        graderidge = a2 * theta
        graderidge[-1]=0
        grad = (1/p)* A.T @ (A@theta -b) + 2*graderidge +gradlasso
        return grad
    
    batchsize = min(m,64)
    n_itr = max_iter
    t,mt,vt=0,0,0
    adams1,adams2 = 0.9,0.999

    
    for i in range(n_itr):
        # index = np.random.choice(m,size=batchsize, replace=False)
        # x1 = X[index]
        # y1 = y[index].ravel()
        # t +=1
        # g = getgradient(x1,w,y1,alpha1,alpha2)
        # mt =adams1*mt + (1-adams1)*g
        # vt = adams2 *vt + (1-adams2)*(g**2)

        # m_cap = mt/(1-adams1**t)
        # v_cap = vt/(1-adams2**t)
        # w =w - learning_rate*m_cap/(np.sqrt(v_cap)+ 1e-6)

        x1=X
        y1 =y.flatten()
        g = getgradient(x1,w,y1,alpha1,alpha2)
        w= w- learning_rate *g

        if np.linalg.norm(g[:-1],ord=1)< tol :
            break

    return ( w[:-1], w[-1])

