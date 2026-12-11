# using PyTorch, try to fit y = sin(x)
import numpy as np
import matplotlib.pyplot as plt
import torch
from torch import nn

X = torch.rand(200,1) * 3 # random point from 0 to 3
Y = torch.sin(X)
# every x index correspond with y index

model = nn.Sequential(
    nn.Linear(1, 32), # input connect to 32 nodes in hidden layer
    nn.Tanh(),
    nn.Linear(32, 32),
    nn.Tanh(),
    nn.Linear(32, 1)
)

y = model(X).detach().numpy()
plt.scatter(X.numpy(), y)
plt.show()

opt = torch.optim.Adam(model.parameters(), lr=1e-3)
loss_fn = nn.MSELoss()

# number of training
for i in range(3000):
    opt.zero_grad() # clear old grad
    loss = loss_fn(model(X), Y) # compared predict to the actual
    loss.backward() # compute backprop
    opt.step() # update the parameters
    if i % 500 == 0:
        print(i, loss.item())

y = model(X).detach().numpy()
plt.scatter(X.numpy(), y)
plt.show()