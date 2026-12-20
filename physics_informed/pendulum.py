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

# using damping
# with the use of damping, the amplitude of the curve bound by the solution
# another way is it will slowly decrease overtime

# same procedure as above
# define coeff
m = 5
Y = 0.55
k = 1

# initial condition
x = 1
x_exact = 1
v = 1
h = 0.01
amount = 75

x_data = []
x_exact_data = []
energy_data = []
time = []

for t in range(int(amount / h)):
    time.append(t)

    # add current position
    x_data.append(x)
    x_exact_data.append(x)

    # compute current energy
    E = 1/2 * pow(v, 2) + 1/2 * pow(x, 2)
    energy_data.append(E)

    # update current position
    x = x + (h*v)
    v_prime = Y/m * v + k/m * x
    v = v - (h * v_prime)

    term = (Y*t)/2*m
    x_exact = exp(-term) * cos(t)

plt.plot(time, x_data)
plt.plot(time, x_exact_data, ls='--')
plt.xlabel('Time')
plt.ylabel('Distance from equilibrium')
plt.show()


