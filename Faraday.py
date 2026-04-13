# Generated from: Untitled.ipynb
# Converted at: 2026-04-13T13:10:19.394Z
# Next step (optional): refactor into modules & generate tests with RunCell
# Quick start: pip install runcell

import numpy as np
import matplotlib.pyplot as plt

def P_current(seconds,amp = 0.0035, f = 500/np.pi):
    return amp * cos(2 * np.pi * f * seconds)

def P_current_no_diff(seconds,amp = 5, f = 500/np.pi):
    return amp * np.cos(2 * np.pi * f * seconds)
    
time = np.arange(0,0.01,0.00005)

# plt.plot(time,P_current(time))
# plt.show()

mu = 1.25663753*10**-6
D_1 = 0.05
D_2 = 0.03
N_2 = 100
N_1 = 50
R_2 = 27

from sympy import *

def maglink(time):
    t = Symbol('t')

    epsilon = -P_current(t)

    deri_func = epsilon.diff(t)
    a = []
    for i in time:
        a.append(deri_func.subs(t,i))
    array = np.array(a)
    return array

def transform(voltage):
    return voltage * (N_1/N_2) * (D_1/D_2)**2

fig, ax = plt.subplots(layout='constrained')

ax.plot(time, maglink(time),label='Secondary Coil Voltage')
ax.plot(time, transform(maglink(time)), label = 'Primary Coil Voltage')

plt.legend()
plt.grid()

ax.set_xlabel('Time (s)')
ax.set_ylabel('Voltage (V)')
plt.title('Induced Voltage for defined current function')

secax = ax.twinx()
secax.plot(time,P_current_no_diff(time), label = 'Primary Current', color = 'red')
secax.plot(time,maglink(time)/R_2, label = 'Secondary Current', color = 'green')
secax.set_ylabel('Current (A)')

plt.legend()
plt.show()