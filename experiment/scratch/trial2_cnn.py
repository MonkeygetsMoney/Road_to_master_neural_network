from experiment.scratch.nn_class import Layer, Activation
import numpy as np
from scipy import signal

class Convolutional(Layer):
    def __init__(self, input_shape, kernel_size, depth):
        '''
        Accept the following arguments:
        - input_shape: shape of the input (row x column)
        - kernel_size: size of kernel
        - depth: numbers of kernel (size of the output)
        '''
        input_depth, input_height, input_width = input_shape
        self.depth = depth
        self.input_shape = input_shape
        self.input_depth = input_depth
        self.output_shape = (depth, input_height - kernel_size + 1, input_width - kernel_size + 1)
        self.kernels_shape = (depth, input_depth, kernel_size, kernel_size) # number of kernels, then the number of input (kernel for each input)
        # get kernels and biases randomly first
        self.kernels = np.random.randn(*self.kernels_shape)
        self.biases = np.random.randn(*self.output_shape)

    def forward(self, input):
        '''
        Compute forward propogation
        '''
        self.input = input
        self.output = np.copy(self.biases) 

        # loop through and update each index of output
        for i in range(self.depth):
            for j in range(self.input_depth):
                # use scipy for cross-correlation
                self.output[i] += signal.correlate2d(self.input[j], self.kernels[i, j], 'valid')
        return self.output

    def backward(self, output_gradient, learning_rate):
        kernels_gradient = np.zeros(self.kernels_shape)
        input_gradient = np.zeros(self.input_shape)

        for i in range(self.depth):
            for j in range(self.input_depth):
                kernels_gradient[i, j] = signal.correlate2d(self.input[j], output_gradient[i], 'valid')
                # update input
                input_gradient[j] += signal.convolve2d(output_gradient[i], self.kernels[i, j], 'full')

        # update the parameters
        self.kernels -= learning_rate * kernels_gradient
        self.biases -= learning_rate * output_gradient
        return input_gradient

# reshape layer
class Reshape(Layer):
    def __init__(self, input_shape, output_shape):
        self.input_shape = input_shape
        self.output_shape = output_shape

    def forward(self, input):
        return np.reshape(input, self.output_shape)

    def backward(self, output_gradient, learning_rate):
        return np.reshape(output_gradient, self.input_shape)

# cross entropy loss
def binary_cross_entropy(y_true, y_pred):
    # np.mean compute the average
    return -np.mean(y_true * np.log(y_pred) + (1 - y_true) * np.log(1 - y_pred))

def binary_cross_entropy_prime(y_true, y_pred):
    return ((1 - y_true) / (1 - y_pred) - y_true / y_pred) / np.size(y_true)

class Sigmoid(Activation):
    def __init__(self):
        def sigmoid(x):
            return 1 / (1 + np.exp(-x))

        def sigmoid_prime(x):
            s = sigmoid(x)
            return s * (1-s)

        super().__init__(sigmoid, sigmoid_prime) # pass to the parent class