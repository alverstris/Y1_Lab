# Generated from: MCLCD.ipynb
# Converted at: 2026-04-13T13:10:58.250Z
# Next step (optional): refactor into modules & generate tests with RunCell
# Quick start: pip install runcell

import numpy as np
import matplotlib.pyplot as plt

def arrayreducer(array,indexstart):
    listone = []
    for i in range(len(array)):
        try:
            listone.append(array[i+indexstart])
        except:
            break
    return listone

def arraytolist(array):
    listone = []
    for i in range(len(array)):
        listone.append(array[i])
    return listone

def Voltage_model(t,V_0,lambda_1):
    return V_0 * np.exp(- lambda_1 * t)

# def TheNormaliser(array):
#     j = array[-1]
#     for i in array:
#         if i < j:
#             j=i
#         else:
#             pass
#     for i in range(len(array)):
#         array[i] = array[i]-j
#     return array
    
time, voltage = np.loadtxt("MCLCD.Data.csv", delimiter = ',', skiprows = 1 , unpack = True)

voltage = arraytolist(voltage)
time = arraytolist(time)

TimeShifted = ()
VoltageShifted = ()
for i in range(len(voltage)):
    if round(voltage[i],2) == 4.94: 
        j=i
        while j !=0:
            if round(voltage[j],2) == 4.99: 
                VoltageShifted = arrayreducer(voltage,j)
                TimeShifted = arrayreducer(time,j)
                break
            else:
                j-=1
    else:
        pass
a = TimeShifted[0]


for i in range(len(TimeShifted)):
    TimeShifted[i] = TimeShifted[i] - a

# VoltageShifted = TheNormaliser(VoltageShifted)
    
i=0     
while i in range(len(TimeShifted)):
    try: 
        if VoltageShifted[i] <= 0.0:
            VoltageShifted.remove(VoltageShifted[i])
            TimeShifted.remove(TimeShifted[i])
        else:
            i+=1
    except:
        break

LnVS = np.log(VoltageShifted)

fit, cov = np.polyfit(TimeShifted,LnVS,1,cov='unscaled')

TheLiner = np.poly1d(fit)

plt.style.use('dark_background')
plt.title("MCLCD Discharge Graph Linearised")
plt.plot(TimeShifted,LnVS)
plt.plot(TimeShifted, TheLiner(TimeShifted))
plt.xlabel("Time (s)")
plt.ylabel("Log Shifted Voltage")
plt.legend(['Data','Least Squares Regression Fit'],loc = 'upper right')
plt.grid()
plt.show()
print(f"Least Squares Gradient is {fit[0]:.3g}.")

# m = - l t + ln V_0

lambda_1 = - fit[0]

j=0
for i in VoltageShifted:
    j += i

j = j / len(VoltageShifted)

V_model = []
for i in range(len(TimeShifted)):
    V_model.append(Voltage_model(TimeShifted[i],j,fit[0]))

plt.title("MCLCD Discharge Model vs Data")
plt.plot(TimeShifted, V_model)
plt.plot(TimeShifted, VoltageShifted)
plt.xlabel("Time (s)")
plt.ylabel("Voltage (V)")
plt.legend(['Model','Data'],loc = 'upper left')
plt.grid()
plt.show()

# check if all voltages above 0

# j=0
# for i in VoltageShifted:
#     if i >0:
#         pass
#     else:
#         j+=1
#         print(i)
# print(j)