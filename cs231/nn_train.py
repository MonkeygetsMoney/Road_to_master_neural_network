import numpy as np
import matplotlib.pyplot as plt

# Module 1: Neural Network Case Study

# Generate the data
N = 100
D = 2
K = 3 # number of categories
X = np.zeros((N*K, D)) # N*K examples (rows) x D columns
                       # this example demonstrate x and y coordinate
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

# training a softmax classifier
# start with a random weight
W = 0.01 * np.random.randn(D,K) # random value in D x K matrix
                                # which 3 nodes
b = np.zeros((1, K))

scores = np.dot(X, W) + b
# size of [300 x 3] with each column correspond to scores for each classes

# compute the cross-entropy loss
exp_scores = np.exp(scores)
probs = exp_scores / np.sum(exp_scores, axis=1, keepdims=True)

num_examples = X.shape[0] # 300 examples
normalized = -np.log(probs[range(num_examples), y])
print(probs.shape)
# inside the log, it will get the scores from y class
# it will log all values and reseult in (X.shape[0],) shape of loss
# the lower percentage, the higher the loss
# normalized all class scores in each row to sum up to 1

data_loss = np.sum(normalized)/num_examples

