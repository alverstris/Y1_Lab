# Generated from: Exp 3 TLF.ipynb
# Converted at: 2026-04-13T13:16:27.323Z
# Next step (optional): refactor into modules & generate tests with RunCell
# Quick start: pip install runcell

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def exponential(x_array,amp,fac):
    return amp * np.exp(fac * x_array)

s_object , s1 , s2 , image = np.loadtxt("Data/Data.csv", delimiter = ',', skiprows = 1, unpack = True)

s_image = []

for i in range(len(s1)):
    s_image.append((s1[i]+s2[i])/2)

height = []

h_const = 1.2
for i in image:
    height.append(i/h_const)

guesses = [0.05,0.5]

optim, cov = curve_fit(exponential,s_object/100,height,p0 = guesses)

x_fit = np.linspace(0,0.22)

plt.plot(s_object/100,height,'x')
plt.plot(x_fit, exponential(x_fit,*optim))
plt.xlabel("s (m)")
plt.ylabel("Magnification")
plt.title("Finding Maximum Magnification")
plt.show()

print(f"Amplitude of exponential is {optim[0]:.3e}.")

for i in range(len(s_object)):
    s_object[i] = 100 / s_object[i]
    s_image[i] = 100 / s_image[i]
e_s_obj = s_object * 0.05
optim, cov = np.polyfit(s_object,s_image,1,w=1/e_s_obj,cov = 'unscaled')
optimiser = np.poly1d(optim)

plt.plot(s_object,s_image, 'x')
plt.style.use("dark_background")
plt.plot(s_object,optimiser(s_object))
plt.xlabel("1/s (1/m)")
plt.ylabel("1/s' (1/m)")
plt.legend(["Data","Linear Model"])
plt.title("Finding Focal Length")
plt.show()
print(f"Equation of line is {optimiser}.")