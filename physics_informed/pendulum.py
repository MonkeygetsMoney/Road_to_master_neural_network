import matplotlib.pyplot as plt
from math import *

x = 1
v = 0
h = 0.1
amount = 20

x_data = []
energy_data = []
time = []
# approx next value using Euler's method
# this stated that the tangent slope of current pt
# can approx the next pt if difference in x_f and x_i is small enough

for t in range(int(amount / h)):
    time.append(t)
    # add current x
    x_data.append(x)

    # compute current energy
    # energy of harmonic motion is E = 1/2 mv^2 + 1/2 kx^2
    E = 0.5 * pow(v, 2) + 0.5 * pow(x, 2)
    E *= (1 + pow(h, 2))
    energy_data.append(E)

    x = x + (h*v)
    v = v - (h*x) # based on Fnet = ma

plt.plot(time, x_data, label='distance')
plt.plot(time, energy_data, label='energy')
plt.xlabel('Time')
plt.legend()
plt.show()    



