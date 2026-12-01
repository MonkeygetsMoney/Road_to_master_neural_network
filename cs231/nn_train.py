import numpy as np
import matplotlib.pyplot as plt

# Module 1: Neural Network Case Study

# Generate the data
N = 100
D = 2
K = 3 # number of categories
X = np.zeros((N*K, D)) # N*K examples (rows) x D columns
y = np.zeros(N*K, dtype='uint8')

for i in range(K):
    jx = range(N*i, N*(i+1))

    # position of the point
    r = np.linspace(0.0, 1, N) # radius
    t = np.linspace(i*4, (i+1)*4,N) + np.random.randn(N)*0.2 # theta
    X[jx] = np.c_[r*np.sin(t), r*np.cos(t)]
    y[jx] = i

# plot the data points
# show a swirl of data points with 3 categories toward the center
plt.scatter(X[:, 0], X[:, 1], c=y, s=40, cmap=plt.cm.Spectral)
plt.show()