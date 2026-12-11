import torch
from torch import nn
from torch.utils.data import DataLoader
from torchvision import datasets
from torchvision.transforms import v2
import torch.nn.functional as F
import matplotlib.pyplot as plt

training_data = datasets.FashionMNIST(
    root='data',
    train=True,
    download=True,
    transform=v2.Compose([v2.ToImage(), v2.ToDtype(torch.float32, scale=True)]),
    # v2.ToImage will transform image or Numpy array into image tensor
    # v2.ToDtype will scales the pixel intensity in range [0, 1]

    target_transform=v2.Lambda(
        lambda y: F.one_hot(torch.tensor(y), num_classes=10).float()
        # convert labels into tensor contain classes
    )
)

test_data = datasets.FashionMNIST(
    root='data',
    train=False,
    download=True,
    transform=v2.Compose([v2.ToImage(), v2.ToDtype(torch.float32, scale=True)])
)

# labels_map = {
#     0: 'T-shirt',
#     1: 'Trouser',
#     2: 'Pullover',
#     3: 'Dress',
#     4: 'Coat',
#     5: 'Sandal',
#     6: 'Shirt',
#     7: 'Sneaker',
#     8: 'Bag',
#     9: 'Ankle Boot'
# }

# figure = plt.figure(figsize=(8,8))
# cols, rows = 3,3
# for i in range(1, cols * rows + 1):
#     sample = torch.randint(len(training_data), size=(1,)).item()
#     img, label = training_data[sample]
#     figure.add_subplot(rows, cols, i)
#     plt.title(labels_map[label])
#     plt.axis('off')
#     plt.imshow(img.squeeze(), cmap='gray')

# plt.show()

# can define size of batch for each training set
train_dataloader = DataLoader(training_data, batch_size=64, shuffle=True)
test_dataloader = DataLoader(test_data, batch_size=64, shuffle=True)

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

model = NeuralNetwork()
learning_rate = 1e-3
batch_size = 64
epochs = 5

def train_loop(dataloader, model, loss_fn, optimizer):
    size = len(dataloader.dataset)
    # set the model to training mode
    model.train()
    for batch, (X, y) in enumerate(dataloader):
        # compute the prediction and loss
        pred = model(X)
        loss = loss_fn(pred, y)

        # compute backpropagation
        loss.backward()
        optimizer.step() # update the weights from the computed gradient
        optimizer.zero_grad() # clear old gradient

        if batch % 100 == 0:
            loss, current = loss.item(), batch * batch_size + len(X)
            print(f'{loss:>7f} [{current:>5d}/{size:>5d}]')

def test_loop(dataloader, model, loss_fn):
    # set the model to evaluation mode
    model.eval()
    size = len(dataloader.dataset)
    num_batches = len(dataloader)
    test_loss, correct = 0,0

    # evaluate with torch.no_grad() since we just want to do forward pass
    # decrease computation time
    with torch.no_grad():
        for X, y in dataloader:
            pred = model(X)
            test_loop += loss_fn(pred, y).item() # how much loss from the prediction
            correct += (pred.argmax(1) == y).type(torch.float).sum().item()

    test_loss /= num_batches
    correct /= size

optimizer = torch.optim.SGD(model.parameters(), lr=learning_rate)

# save the model
torch.save(model.state_dict(), 'model.pth')
# save the model to a file names 'model.pth' and only save weight, biases, and state_dict instead of the whole model

# load the model
model = NeuralNetwork().to(device)
model.load_state_dict(torch.load('model.pth', weights_only=True)) # load the model tfrom the file 'model.pth
