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

# training a softmax classifier (basically a 1 layer neural network with no hidden layer)
# start with a random weight
W = 0.01 * np.random.randn(D,K) # random value in D x K matrix
                                # which 3 nodes
b = np.zeros((1, K))

step_size = 1e-0
reg = 1e-3 # regularization strength
num_examples = X.shape[0] # 300 examples

for i in range(200):
    scores = np.dot(X, W) + b
    # size of [300 x 3] with each column correspond to scores for each classes

    # compute the cross-entropy loss
    exp_scores = np.exp(scores)
    probs = exp_scores / np.sum(exp_scores, axis=1, keepdims=True)

    normalized = -np.log(probs[range(num_examples), y])
    # inside the log, it will get the scores from y class
    # it will log all values and reseult in (X.shape[0],) shape of loss
    # the lower percentage, the higher the loss
    # normalized all class scores in each row to sum up to 1

    # compute the loss
    data_loss = np.sum(normalized)/num_examples
    reg_loss = 0.5*reg*np.sum(W*W)
    loss = data_loss + reg_loss
    if i % 10 == 0:
        print ('iteration %d: loss %f' % (i, loss))

    # optimize the loss function/ update the weight
    dscores = probs
    dscores[range(num_examples), y] -= 1 # minus 1 if it's the correct label
    dscores /= num_examples

    dW = np.dot(X.T, dscores)
    db = np.sum(dscores, axis=0, keepdims=True)
    dW += reg*W

    # update parameter
    W += -step_size * dW
    b += -step_size *db

scores = np.dot(X, W) + b
predicted_class = np.argmax(scores, axis=1)
print ('training accuracy: %.2f' % (np.mean(predicted_class == y)))

# plot resulting result
h = 0.02
x_min, x_max = X[:, 0].min() - 1, X[:, 0].max() + 1
y_min, y_max = X[:, 1].min() - 1, X[:, 1].max() + 1
xx, yy = np.meshgrid(np.arange(x_min, x_max, h),
                     np.arange(y_min, y_max, h))
Z = np.dot(np.c_[xx.ravel(), yy.ravel()], W) + b
Z = np.argmax(Z, axis=1)
Z = Z.reshape(xx.shape)
fig = plt.figure()
plt.contourf(xx, yy, Z, cmap=plt.cm.Spectral, alpha=0.8)
plt.scatter(X[:, 0], X[:, 1], c=y, s=40, cmap=plt.cm.Spectral)
plt.xlim(xx.min(), xx.max())
plt.ylim(yy.min(), yy.max())
plt.show()