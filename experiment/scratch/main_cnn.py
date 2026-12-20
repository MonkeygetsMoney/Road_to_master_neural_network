import numpy as np
from keras.datasets import mnist
from keras.utils import to_categorical

from experiment.scratch.nn_class import Dense
from experiment.scratch.trial2_cnn import *

# process tha data
def preprocess_data(x, y, limit):
    # get indeces of image with 0 or 1
    # only a small dataset
    zero_index = np.where(y==0)[0][:limit]
    one_index = np.where(y==1)[0][:limit]

    # stack and shuffle them, to get the data randomly
    all_indeces = np.hstack((zero_index, one_index))
    all_indeces = np.random.permutation(all_indeces)
    x, y = x[all_indeces], y[all_indeces]

    # reshape into 3d block to input into conv net
    x = x.reshape(len(x), 1, 28, 28)
    x = x.astype('float32') / 255

    # one-hot encoded for y
    y = to_categorical(y)
    y = y.reshape(len(y), 2, 1)

    return x, y

# load MNIST data for training and evaluate
(x_train, y_train), (x_test, y_test) = mnist.load_data()
x_train, y_train = preprocess_data(x_train, y_train, 100)
x_test, y_test = preprocess_data(x_test, y_test, 100)

# set up the network
network = [
    Convolutional((1, 28, 28), 3, 5),
    Sigmoid(),
    Reshape((5, 26, 26), (5 * 26 * 26, 1)), # column vector and 5 since it's modify by the kernels
    Dense(5 * 26 * 26, 100),
    Sigmoid(),
    Dense(100, 2), # Layer class contain all the info from previous to pass into the next layer
    Sigmoid()   
]

epochs = 20
learning_rate = 0.1

# training
for e in range(epochs):
    error = 0
    for x, y in zip(x_train, y_train):
        output = x
        for layer in network:
            output = layer.forward(output)

        error += binary_cross_entropy(y, output)

        grad = binary_cross_entropy_prime(y, output)
        for layer in reversed(network):
            grad = layer.backward(grad, learning_rate)

    error /= len(x_train)
    print(f'{e+1}/{epochs}, error={error}')

# testing
for x, y in zip(x_test, y_test):
    output = x

    # only doing forward pass, no backward to lower computation cost
    # this idea can be seen when using torch
    for layer in network:
        output = layer.forward(output)
    print(f'pred: {np.argmax(output)}, true: {np.argmax(y)}')
