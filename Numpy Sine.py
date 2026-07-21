# -*- coding: utf-8 -*-
"""
Created on Tue Jul  7 11:15:39 2026

@author: XSY
"""

import numpy as np
import math
import matplotlib.pyplot as plt

# Create random input and output data
x = np.linspace(-math.pi, math.pi, 2000)
y = np.sin(x)

# Randomly initialize weights
a = np.random.randn()
b = np.random.randn()
c = np.random.randn()
d = np.random.randn()

learning_rate = 1e-6
for t in range(2000):
    # Forward pass: compute predicted y
    # y = a + b x + c x^2 + d x^3
    y_pred = a + b * x + c * x ** 2 + d * x ** 3

    # Compute and print loss
    loss = np.square(y_pred - y).sum()
    if t % 100 == 99:
        print(t, loss)

    # Backprop to compute gradients of a, b, c, d with respect to loss
    grad_y_pred = 2.0 * (y_pred - y)
    grad_a = grad_y_pred.sum()
    grad_b = (grad_y_pred * x).sum()
    grad_c = (grad_y_pred * x ** 2).sum()
    grad_d = (grad_y_pred * x ** 3).sum()

    # Update weights
    a -= learning_rate * grad_a
    b -= learning_rate * grad_b
    c -= learning_rate * grad_c
    d -= learning_rate * grad_d

print(f'Result: y = {a} + {b} x + {c} x^2 + {d} x^3')

poly_y = a + b * x + c * x ** 2 + d * x ** 3


plt.plot(x, y, label = 'True sin(x)', color = 'blue', linewidth = 2)
plt.plot(x, poly_y, label = 'Polynomial Fit', color = 'red', linestyle = '--', linewidth = 2)
plt.xlabel('x', fontsize = 12)
plt.ylabel('y', fontsize = 12)
plt.axhline(0, color='black', linewidth=0.5, linestyle=':')  # Adds a centerline
plt.axvline(0, color='black', linewidth=0.5, linestyle=':')
plt.legend()
plt.grid(True, alpha=0.5)
plt.show()





