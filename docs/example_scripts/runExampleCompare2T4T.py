# -*- coding: utf-8 -*-
"""
Created on Wed Nov 18 11:42:12 2026

@author: a6748
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from run_config import runEYCalcPlus
from utils.ey_config import load_config

config = load_config('ExampleCompare2T4T.yaml')

config.data['electrical']['configuration'] = '2T'
config.data['electrical']['ModuleInputs']['Ncells'] = [72]
config.data['electrical']['ModuleInputs']['LengthCell'] = [0.21]
config.data['electrical']['ModuleInputs']['WidthCell'] = [0.21]
results2T = runEYCalcPlus(config)

config.data['electrical']['configuration'] = '4T'
config.data['electrical']['ModuleInputs']['Ncells'] = [126, 72]
config.data['electrical']['ModuleInputs']['LengthCell'] = [0.01, 0.21]
config.data['electrical']['ModuleInputs']['WidthCell'] = [2.52, 0.21]
results4T = runEYCalcPlus(config)

# ── Assign hours to months ────────────────────────────────────────────────────
# Create a datetime index for a full year at hourly resolution
hours = pd.date_range('2022-01-01', periods=8760, freq='h')
months = hours.month   # 1–12 for each hour

# ── Sum energy yield per month ────────────────────────────────────────────────
# EY values are in W/m² per hour → sum gives Wh/m² → divide by 1000 for kWh/m²
monthly_2T     = np.array([results2T['IVchar']['module']['Pmpp'][months == m].sum() / 1000 for m in range(1, 13)])
monthly_4T_top = np.array([results4T['IVchar']['module']['Pmpp'][months == m, 0].sum() / 1000 for m in range(1, 13)])
monthly_4T_bot = np.array([results4T['IVchar']['module']['Pmpp'][months == m, 1].sum() / 1000 for m in range(1, 13)])

# ── Plot ───────────────────────────────────────────────────────────────────────
month_labels = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

x     = np.arange(12)
width = 0.35

fig, ax = plt.subplots(figsize=(12, 6))

# 2T: single bar
ax.bar(x - width / 2, monthly_2T, width,
       color='steelblue', label='2T total')

# 4T: stacked bars (top cell on bottom, bottom cell on top)
ax.bar(x + width / 2, monthly_4T_top, width,
       color='tomato',    label='4T top (Pero)')
ax.bar(x + width / 2, monthly_4T_bot, width,
       bottom=monthly_4T_top,
       color='darkorange', label='4T bottom (Si)')

ax.set_xlabel('Month')
ax.set_ylabel('Energy Yield (kWh/m²)')
ax.set_title('Monthly Energy Yield: 2T vs 4T Module')
ax.set_xticks(x)
ax.set_xticklabels(month_labels)
ax.legend()

fig.tight_layout()
plt.show()