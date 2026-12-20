import torch
import torch.nn as nn
import matplotlib.pyplot as plt

# simple ODE of du/dx = -u
torch.manual_seed(0) # generate the exact same number every runs
net = nn.Sequential(nn.Linear(1, 32), nn.Tanh(),
                    nn.Linear(32, 32), nn.Tanh(),
                    nn.Linear(32, 1))
opt = torch.optim.Adam(net.parameters(), lr=1e-3)

x = torch.linspace(0,2,100).reshape(-1, 1).requires_grad_(True) # tranck to input to diffrentiate for gradient
x0 = torch.zeros(1, 1)

for step in range(5000):
    opt.zero_grad()
    u = net(x)
    du = torch.autograd.grad(u, x, torch.ones_like(u), create_graph=True)[0]
    loss_ode = ((du + u) ** 2).mean()
    loss_ic = ((net(x0) - 1) ** 2).mean()
    loss = loss_ode + loss_ic
    loss.backward() # perform backprop
    opt.step() # update the parameters
    if step % 1000 == 0:
        print(step, loss.item()) # get the loss

# after learn, compare to the exact solution
xt = torch.linspace(0, 2, 200).reshape(-1, 1)
with torch.no_grad():
    plt.plot(xt, net(xt), label='train')
    plt.plot(xt, torch.exp(-xt), '--', label='exact')
plt.legend()
plt.show()