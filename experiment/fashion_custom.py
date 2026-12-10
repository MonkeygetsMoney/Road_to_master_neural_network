# for future reference

import os
import pandas as pd
from torchvision.io import decode_image

class CustomImageDataset(Dataset): # paste in the dataset
    def __init__(self, file_label, img_path, transform=None, target_transform=None):
        '''
        initialize the dataset
        '''
        self.img_labels = pd.read_csv(file_label)
        self.img_path = img_path
        self.transform = transform
        self.target_transform = target_transform

    def __len__(self):
        '''
        return the number of data in the dataset
        '''
        return len(self.img_labels)

    def __getitem__(self, idx):
        '''
        get images and turn it into tensor
        '''
        img_path = os.path.join(self.img_path, self.img_labels.iloc[idx, 0])
        image = decode_image(img_path) # turn image into tensor
        label = self.img_labels.iloc[idx, 1]
        if self.transform:
            image = self.transform(image)
        if self.target_transform:
            label = self.target_transform(label)
        return image, label
    

