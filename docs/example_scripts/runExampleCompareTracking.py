# -*- coding: utf-8 -*-
"""
Created on Wed Nov 18 11:42:12 2026

@author: a6748
"""
import matplotlib.pyplot as plt
import numpy as np
from utils.ey_config import load_config
from run_config import runEYCalcPlus


#Load inputs
config = load_config('ExampleCompareTracking.yaml')

results_Fixed = runEYCalcPlus(config)

#Setting tracking to 1 (east-west)
config.data['illumination']['tracking'] = 1
results_TEW = runEYCalcPlus(config)

#Setting tracking to 2 (dual-axis)
config.data['illumination']['tracking'] = 2
results_TDA = runEYCalcPlus(config)

##Daily figure and energy yield
fig, ax1 = plt.subplots(1,2,figsize=(10, 5))
SelectedTime = np.arange(0,24)
ax1[0].plot(results_Fixed['hourlyIllumFront'][SelectedTime],color = 'blue',label='Fixed')
ax1[0].plot(results_TEW['hourlyIllumFront'][SelectedTime],color = 'red',label='East-West')
ax1[0].plot(results_TDA['hourlyIllumFront'][SelectedTime],color = 'green',label='Dual axis')
ax1[0].legend()
ax1[0].set_xlabel('Time (hour)')
ax1[0].set_ylabel('Rec. Irr (W/m²)')

EY = np.array([results_Fixed['TotalEnergyYield'],results_TEW['TotalEnergyYield'],results_TDA['TotalEnergyYield']])/1e3
ax1[1].bar(['Fixed','East-West','Dual axis'],EY)
ax1[1].set_ylabel('EY (kWh/m²)')
fig.tight_layout()
plt.show()

