import os
import torch
from torch import nn
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

# use accelerator to speed up computation if available, else use cpu
device = torch.accelerator.current_accelerator().type if torch.accelerator.is_available() else 'cpu'

# define the class
class NeuralNetwork(nn.Module):
    def __init__(self):
        super().__init__()
        # this is a parent class's constructor
        # inherited instances from the parents
        self.flatten = nn.Flatten()
        self.linear_relu_stack = nn.Sequential(
            nn.Linear(28*28, 512),
            nn.ReLU(),
            nn.Linear(512, 512),
            nn.ReLU(),
            nn.Linear(512, 10),
        )

    def forward(self, x):
        x = self.flatten(x)
        logits = self.linear_relu_stack(x)
        return logits

# sample_input (batch size of 3 with img of 28x28)
input_img = torch.rand(3,28,28)

# flatten the image from 28x28 to 784 pixel values
flatten = nn.Flatten()
flat_image = flatten(input_img)

# define layer
layer1 = nn.Linear(in_features=28*28, out_features=20)
# number of input connect to number of nodes in the next layer
hidden1 = layer1(flat_image)

# activation function use ReLU
# create complex map between model input and output (find some complex relationship)
hidden1 = nn.ReLU()(hidden1)

# build the network (input into sequential)
seq_modules = nn.Sequential(
    flatten,
    layer1,
    nn.ReLU(),
    nn.Linear(20, 10)
)
input_img = torch.rand(3,28,28)
logits = seq_modules(input_img)

# use softmax to formalized the predicted probabilities
softmax = nn.Softmax(dim=1) # across the columns, rows
pred_prob = softmax(logits)

# use model's paramters() or named_parameters to keep track of the model atrtributes