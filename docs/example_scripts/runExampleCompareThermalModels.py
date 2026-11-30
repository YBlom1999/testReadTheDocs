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
config = load_config('ExampleCompareThermalModels.yaml')

#Run SAPM with type = 0
config.data['thermal']['thermalModel'] = 'SAPM'
config.data['thermal']['SAPM_type'] = 0

results_SAPM0 = runEYCalcPlus(config)

#Run SAPM with type = 1
config.data['thermal']['thermalModel'] = 'SAPM'
config.data['thermal']['SAPM_type'] = 1

results_SAPM1 = runEYCalcPlus(config)

#Run Roos with NOCT = 48
config.data['thermal']['thermalModel'] = 'Ross'
config.data['thermal']['noct'] = 48

results_Ross = runEYCalcPlus(config)



# ── Plot daily power and temperature──────────────────────────────────────────
day_sel = 150
hours_sel = day_sel*24+np.arange(0,48)

fig, (ax1, ax2) = plt.subplots(2,1, figsize=(10, 8))
ax1.plot(np.arange(0,48),results_SAPM0['IVchar']['device']['Pmpp'][hours_sel],color = 'blue',label = 'SAPM, type = 0')
ax1.plot(np.arange(0,48),results_SAPM1['IVchar']['device']['Pmpp'][hours_sel],color = 'red',label = 'SAPM, type = 1')
ax1.plot(np.arange(0,48),results_Ross['IVchar']['device']['Pmpp'][hours_sel],color = 'green',label = 'Ross, NOCT = 48 C')

ax1.set_ylabel('Pmpp (W/m^2)')
ax1.legend()
ax1.set_title('Daily trend for 1 and 2 June')

ax2.plot(np.arange(0,48),results_SAPM0['hourlyTemperature'][hours_sel],color = 'blue',label = 'SAPM, type = 0')
ax2.plot(np.arange(0,48),results_SAPM1['hourlyTemperature'][hours_sel],color = 'red',label = 'SAPM, type = 1')
ax2.plot(np.arange(0,48),results_Ross['hourlyTemperature'][hours_sel],color = 'green',label = 'Ross, NOCT = 48 C')
ax2.set_ylabel('Tmod (C)')
ax2.legend()
ax2.set_xlabel('Time (h)')