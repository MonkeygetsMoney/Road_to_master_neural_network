from experiment.scratch.nn_class import *

X = np.reshape([[0,0], [0,1], [1,0], [1,1]], (4, 2, 1))
Y = np.reshape([[0], [1], [1], [0]], (4, 1, 1))

# define the network as a list
network = [
    Dense(2,3),
    Tanh(),
    Dense(3,1),
    Tanh()
]

epochs = 10000
learning_rate = 0.1

for i in range(epochs):
    error = 0
    for x, y in zip(X, Y):
        # forward propagation
        output = x
        for layer in network:
            # output of the current became the input of the next layer
            output = layer.forward(output)

        error += mse(y, output)

        # backward propagation
        grad = mse_prime(y, output)
        for layer in reversed(network):
            grad = layer.backward(grad, learning_rate)

    error /= len(X)
    print('%d/%d, error=%f' % (i + 1, epochs, error))