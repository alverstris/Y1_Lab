# Generated from: Computing Project.ipynb
# Converted at: 2026-04-13T13:16:57.752Z
# Next step (optional): refactor into modules & generate tests with RunCell
# Quick start: pip install runcell

##library list
#This will be updated through the project as the libaries required varies

import numpy as np
import matplotlib.pyplot as plt
import sys
#import os
from scipy.optimize import curve_fit

##function list
#like the library list, this will also change through the project

def theMINERMAXER(array,a,b): # finding the min/max value of an array
#a represents whether min or max will be found, and b represents whether index should be returned or not
    value = int(array[0])
    index_value = 0
    if a == 0:
        for i in range (len(array)):
            if array[i] < value:
                value = array[i]
                index_value = i
            else: 
                pass
        if b == 0:
            return value
        elif b == 1:
            return value, index_value
        else:
            return sys.exit("Invalid Boolean logic used, use b = 0 for no index and b = 1 for index.")
    elif a == 1:
        for i in range (len(array)):
            if array[i] > value:
                value = array[i]
                index_value = i
            else:
                pass
        if b == 0:
            return value
        elif b == 1:
            return value, index_value
    else:
        return sys.exit("Invalid Boolean logic used, use a = 0 for min and a = 1 for max.")
        #note that this function returns tuples, in the form of: (min/max value, index of value)
    
def theLISTER(*values): # values[0] is positional argument determing whether to raise error or not with strings 
# converts a group of values into a list, made with consultation of [1] and [2].
    lister = [] 
    if values[0] == 'skip': 
        for i in values: 
            if isinstance(i, (int,float)) == True: 
                lister.append(i) 
            elif isinstance(i, str) == True:
                pass
            else:
               for j in range(len(i)):
                    lister.append(i[j])
    else:
        for i in values:
            if isinstance(i, (int,float)) == True: 
                lister.append(i) 
            elif isinstance(i, str) == True:
                sys.exit("String found in value list: " + str(i)) 
            else: 
               for j in range(len(i)):
                    lister.append(i[j])
    return lister

def theLINER(x_array,y_array): # finds the underlying straight line of any given data
    x_min = theMINERMAXER(x_array,0,1)
    x_max = theMINERMAXER(x_array,1,1)
    y_at_min = y_array[x_min[1]]
    y_at_max = y_array[x_max[1]]
    gradient = (y_at_max - y_at_min)/(x_max[0] - x_min[0])
    shift = y_at_max - gradient * x_max[0]
    return [shift, gradient]
    #returns lists

def theSUMER(values):
    j = 0
    for i in values:
        j += i
    return j

def normal(x_array, amplitude, mu, sigma):
    return (amplitude/(sigma * np.sqrt(2*np.pi)))*np.exp(-(x_array - mu)**2/(2 * sigma **2))

def theLINEARNORMALFUNCTION(x_array, shift, gradient, amplitude, mu, sigma): # combination of linear and normal functions
    return gradient * x_array + shift + normal(x_array, amplitude, mu, sigma)

def theNORMALER(x_array,y_array): # find the normal function of given data, after underlying functions have been removed
    y_mean = theMINERMAXER(y_array,1,1)
    x_mean = x_array[y_mean[1]]
    j=0
    for i in x_array:
        j += (i - x_mean) ** 2
    sigma = np.sqrt(j/(len(x_array)-1))
    return  y_mean[0]* np.sqrt(2*np.pi * sigma ** 2), x_mean, sigma # amplitude, mu, sigma

def theCOEFFICIENTRETURNER(frequency,spectra): # fitting a mathematical model to the data to find the maximum
# find line
    shift , gradient = theLINER(frequency,spectra)
# shift the values of the data in order for theNORMALER
    spectra_shifted = []
    for i in range (len(spectra)): # initially i in spectra; did not work as frequency was creating an array for every value
        spectra_shifted.append(spectra[i] - (gradient * frequency[i] + shift))
# apply values to theNormaler and turn it into a form theLINEARNORMALFUNCTION can use
    static_coefficients = theLISTER(theLINER(frequency, spectra), theNORMALER(frequency,spectra_shifted)) # this returns shift, gradient, amplitude, mu, sigma
# prepped for theLINEARNORMALFUNCTION
    return static_coefficients 


def theFITTER(frequency, spectra):
    guesses = theCOEFFICIENTRETURNER(frequency, spectra)
    optimised_values = curve_fit(theLINEARNORMALFUNCTION, frequency, spectra, p0 = guesses)
    optimised_spectra = theLINEARNORMALFUNCTION(frequency, *optimised_values[0])
    return optimised_spectra
    


## observing a single txt file

#os.getcwd()
index, freq, spectra = np.loadtxt("Data/10414.txt", delimiter = ' ', unpack=True)

## Verifying the output of the above functions; testing.

plt.plot(freq,spectra)
plt.style.use('dark_background')
plt.plot(freq, theFITTER(freq, spectra))
plt.show()


# Reference Section:

# [1]: https://www.pythonmorsels.com/accepting-any-number-arguments-function/
# [2]: https://stackoverflow.com/questions/179369/how-do-i-abort-the-execution-of-a-python-script