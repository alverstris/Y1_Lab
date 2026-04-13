# Generated from: FringeSeparation.ipynb
# Converted at: 2026-04-13T13:08:12.390Z
# Next step (optional): refactor into modules & generate tests with RunCell
# Quick start: pip install runcell

from scipy.optimize import curve_fit
import numpy as np
from matplotlib.pyplot import * 
from statistics import *
from scipy.signal import find_peaks

# take in CSV, unpack into the x and y values
distance , intensity = np.loadtxt(r"Data\FringeCleaned.csv", delimiter = ',', skiprows = 1,unpack = True)

# plot a graph to verify correct unpacking

#plot(distance,intensity)
#show()

# create a fast slow cos function = cos x_1 * cos x_2:

def function(x,A,wavenumber_1,phi,wavenumber_2,translation):
    return A * np.cos(wavenumber_1 * x+phi) * np.cos(wavenumber_2 * x+phi) + translation

# guess values and curvefit

guess_t = mean(intensity)
guess_A = max(intensity) - guess_t

#wavenumber = amount of wave / x

# w_1 is slow curve, w_2 is quick oscillations
guess_w1 = 0.8*np.pi / (len(distance))

guess_phi = 0.6*np.pi

guess_w2 = 24 * np.pi / len(distance)

g0 = [guess_A, guess_w1,guess_phi, guess_w2, guess_t]

#optimised returning incorrect values; bounds must be used
lowerbound = [0,0,guess_phi,0,min(intensity)]
upperbound = [max(intensity),guess_w1,np.pi,guess_w2,max(intensity)]


bound = (lowerbound, upperbound)

#print(g0)
optimised , covariance = curve_fit(function,distance,intensity, p0 = g0,bounds = bound,maxfev=10**6)
#print(optimised)


# plot graphs
style.use("dark_background")
title("Intensity against x displacement")
plot(distance, intensity, label="Data")
#plot(distance,function(distance,*g0),label="Guesses for Model")
plot(distance, function(distance, *optimised),label="Fitted model")
xlabel("Distance (pixels)")
ylabel("Intensity (Gray Values)")


peak_dist = find_peaks(function(distance,*optimised))
peak_distance = []
for i in peak_dist[0]:
    peak_distance.append(i)
peak_intensity = []
for i in peak_distance:
    peak_intensity.append(function(distance,*optimised)[i])

# print(peak_intensity,len(peak_intensity))
# print(peak_distance,len(peak_distance))


distance_difference = []


for i in range(1,len(peak_distance)):
    distance_difference.append(peak_distance[i]-peak_distance[i-1])
mean_d_d = mean(distance_difference)
print(f"The average fringe separation distance for peaks is {mean_d_d} with a range of +/-{(max(distance_difference)-min(distance_difference))/2}")


trough_dist = find_peaks(-1*function(distance,*optimised))
trough_distance = []
for i in trough_dist[0]:
    trough_distance.append(i)
trough_intensity = []
for i in trough_distance:
    trough_intensity.append(function(distance,*optimised)[i])

d_d_2 = []
for i in range(1,len(trough_distance)):
    d_d_2.append(trough_distance[i]-trough_distance[i-1])
mean_d_d_2 = mean(d_d_2)
print(f"The average fringe separation distance for troughs is {mean_d_d_2} with a range of +/-{(max(d_d_2)-min(d_d_2))/2}")



plot(peak_distance,peak_intensity, 'x', mew = 5 , ms=10,label="Peaks")
plot(trough_distance,trough_intensity, 'o', mew = 5 , ms=10,label="Troughs")
legend()
show()