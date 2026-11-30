# -*- coding: utf-8 -*-
"""
Created on Wed Nov 18 11:42:12 2026

@author: a6748
"""
import matplotlib.pyplot as plt
from utils.ey_config import load_config
from run_config import runEYCalcPlus


#Load inputs
config = load_config('ExampleCompareIllumination.yaml')

config.data['illumination']['module_tilt'] = 0
config.data['illumination']['module_spacing'] = 600

results_Simple = runEYCalcPlus(config)

config.data['illumination']['IlluminationModel'] = 'Viewfactor'
results_VF = runEYCalcPlus(config)


fig, ax1 = plt.subplots(figsize=(8, 5))

plt.plot(results_Simple['wavelength'],results_Simple['hourlySpecIllumFront'].sum(axis = 2).sum(axis = 0), linestyle='-',color = 'r', label = 'Simple, Front')
plt.plot(results_VF['wavelength'],results_VF['hourlySpecIllumFront'].sum(axis = 2).sum(axis = 0), linestyle='-',color = 'b', label = 'VF, Front')
plt.plot(results_Simple['wavelength'],results_Simple['hourlySpecIllumBack'].sum(axis = 2).sum(axis = 0), linestyle='--',color = 'r', label = 'Simple, Back')
plt.plot(results_VF['wavelength'],results_VF['hourlySpecIllumBack'].sum(axis = 2).sum(axis = 0), linestyle='--',color = 'b', label = 'VF, Back')

ax1.legend(loc='upper right')
plt.title('Spectral irradiance, tilt = ' + str(config.data['illumination']['module_tilt'])+'° and modSpacing = ' + str(config.data['illumination']['module_spacing'])+' m')
plt.xlim([300,1200])
plt.ylim([0,4500])
ax1.set_xlabel('Wavelength (nm)')
ax1.set_ylabel('Spectral Irradiance (Wh/m²/nm)')
fig.tight_layout()
plt.show()