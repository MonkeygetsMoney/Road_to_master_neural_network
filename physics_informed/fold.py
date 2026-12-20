import torch
from torch.utils.data import Dataset, DataLoader
from torchvision import transforms, datasets, models
import matplotlib.pyplot as plt

# way to transform the image for training
# resize to 224x224
# convert image to tensor data
# normalized the images color channel to center around 0
data_transform = {
    'train': transforms.Compose([
        transforms.Resize(256),
        transforms.RandomResizedCrop(224),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ]),
    'val': transforms.Compose([
        transforms.Resize(256),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ])
}

aug = transforms.Compose([
    transforms.Resize(256),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])

train_set = datasets.ImageFolder(root='filepath/train', transform=aug)
val_set = datasets.ImageFolder(root='filepath/val', transform=aug)

labels = train_set.classes

train_loader = torch.utils.data.DataLoader(train_set, batch_size=32, shuffle=True)
val_loader = torch.utils.data.DataLoader(val_set, batch_size=32, shuffle=False)

def training(dataloader, model, loss_fn, optimizer):
    size = len(dataloader.dataset)

    model.train()
    # loop through the data

    running_loss = 0.0
    running_corrects = 0

    # iterate through the data
    for inputs, labels in dataloader:
        inputs = inputs.to(device)
        labels = labels.to(device)

        optimizer.zero_grad()

        outputs = model(inputs)
        _, pred = torch.max(outputs, 1)
        loss = loss_fn(outputs, labels)

        # compute backprop
        loss.backward()
        optimizer.step() # update the weights from the backprop

        running_loss += loss.item() * inputs.size(0) # multiply by the batch size
        running_corrects += torch.sum(pred == labels.data)
    return running_loss, running_corrects

def testing(dataloader, model, loss_fn):
    model.eval()
    running_loss = 0.0
    running_corrects = 0

    # iterate through the data
    with torch.no_grad():
        for inputs, labels in dataloader:
            inputs = inputs.to(device)
            labels = labels.to(device)

            outputs = model(inputs)
            loss = loss_fn(outputs, labels)

            running_loss += loss.item() * inputs.size(0) # multiply by the batch size
            running_corrects += torch.sum(outputs == labels.data)
    return running_loss, running_corrects

figure = plt.figure(figsize=(8, 8))
cols, rows = 3, 3
for i in range(1, cols * rows + 1):
    sample_idx = torch.randint(len(training_data), size=(1,)).item()
    img, label = training_data[sample_idx]
    figure.add_subplot(rows, cols, i)
    plt.title(labels_map[label])
    plt.axis("off")
    plt.imshow(img.squeeze(), cmap="gray")
plt.show()
        

        