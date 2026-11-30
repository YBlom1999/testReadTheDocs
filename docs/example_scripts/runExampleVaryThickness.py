# -*- coding: utf-8 -*-
"""
Created on Wed Nov 18 11:42:12 2026

@author: a6748
"""
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import matplotlib.cm as cm
import numpy as np

from run_config import sweepEYCalcPlus
from utils.ey_config import load_config

config = load_config('ExampleVaryThickness.yaml')

results = sweepEYCalcPlus(config)

##Extract results
thickness = np.array(config.data['sweep']['varyingValues']).flatten()
wavelength = np.array(results[0]['optics']['lambda'])

Abs_top = np.array([results[k]['optics']['A'][:,0] for k in range(len(results))])
Abs_bot = np.array([results[k]['optics']['A'][:,1] for k in range(len(results))])

energy_yield = np.array([results[k]['TotalEnergyYield'] for k in range(len(results))])

currentTop = np.array([results[k]['IVchar']['photocurrent'][:,0].mean() for k in range(len(results))])
currentBot = np.array([results[k]['IVchar']['photocurrent'][:,1].mean() for k in range(len(results))])

## Make plot of the change in absorptance
plt.rcParams.update({'font.size': 13})
cmap = cm.viridis
norm = mcolors.Normalize(vmin=thickness.min(), vmax=thickness.max())

fig, ax = plt.subplots(figsize=(10, 5))

for i, t in enumerate(thickness):
    color = cmap(norm(t))
    ax.plot(wavelength, Abs_top[i, :], color=color, linestyle='-',  linewidth=1.5)
    ax.plot(wavelength, Abs_bot[i, :], color=color, linestyle='--', linewidth=1.5)

# ── Colorbar for thickness ────────────────────────────────────────────────────
sm = cm.ScalarMappable(cmap=cmap, norm=norm)
plt.colorbar(sm, ax=ax, label='Perovskite thickness (nm)')

# ── Legend for line styles ────────────────────────────────────────────────────
ax.plot([], [], color='grey', linestyle='-',  label='Top cell (Pero)')
ax.plot([], [], color='grey', linestyle='--', label='Bottom cell (Si)')
ax.legend(loc='upper right')

ax.set_xlabel('Wavelength (nm)')
ax.set_ylabel('Absorptance (-)')
ax.set_xlim([wavelength.min(), wavelength.max()])
ax.set_ylim([0, 1])
ax.set_title('Absorptance vs wavelength for varying perovskite thickness')

fig.tight_layout()
plt.show()

## Make plot of the result
fig, ax = plt.subplots(figsize=(8, 5))

ax.plot(thickness, energy_yield/1e3, marker='o', color='steelblue', linewidth=2)

ax.set_xlabel('Thickness (nm)')
ax.set_ylabel('Energy Yield (kWh/m²)')
ax.set_title('Energy Yield vs Thickness')

fig.tight_layout()
plt.show()

## Make plot of currentMatching

fig, ax = plt.subplots(figsize=(8, 5))

ax.plot(thickness, currentTop, marker='o', color='blue', linewidth=2)
ax.plot(thickness, currentBot, marker='o', color='red', linewidth=2)

ax.set_xlabel('Thickness (nm)')
ax.set_ylabel('Average $J_{abs}$ (mA/cm²)')
ax.set_title('$J_{abs}$ vs Thickness')

fig.tight_layout()
plt.show()