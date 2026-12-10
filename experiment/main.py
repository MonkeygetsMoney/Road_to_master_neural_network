import torch
import numpy as np

x = torch.rand(5, 3)

# initialize tensor
# simple number
data = [[1, 2], [3, 4]]
x_data = torch.tensor(data)
#print(x_data)

# create from numpy array
nparray = np.array(data)
x_np = torch.from_numpy(nparray) # or still valid with torch.tensor(nparray)
#print(x_np)

x_ones = torch.ones_like(x_data) # retain the properties of input tensor but the values are just one
x_rand = torch.rand_like(x_data, dtype=torch.float)

# define the shape
shape = (2, 3, 3, 4)
# generate tensor with the properties of the shape given
rand_tensor = torch.rand(shape) # no need to given datatype
ones_tensor = torch.ones(shape)
zeros_tensor = torch.zeros(shape)
#print(rand_tensor)

# joining tensor together
t = torch.ones(5,2)
t[:,0] = 6
t[:,1] = 7

join = torch.cat([t, t, t], dim=1) # specific way to join the tensor
                                   # either column or row
join2 = torch.stack([t, t])

# arithmetic operations
# matrix multiplication (dot product) where each row take dot products
y = t @ t.T
# element wise product
z = t * t

# if has a single-element tensors, can convert into python value
# tensor rank 0
one = y.sum()
one = one.item()
#print(one, type(one))

# can convert from tensor to numpy array
n = y.numpy()
print(n)