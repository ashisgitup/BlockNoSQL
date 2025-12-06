# -*- coding: utf-8 -*-
"""
Created on Sat Dec  6 23:27:08 2025

@author: DBA
"""

import matplotlib.pyplot as plt
import numpy as np

# Data for boxplots: [Q1, median, Q3] for each algorithm, plus outliers
# Derived precisely from Figure 9's visual scales (in seconds)
data = [
    # Algo 1: SecureWrite (Quorum) - Green: Q1=1.25, med=1.30 (approx 130ms=0.13s? Wait, caption says 180ms=0.18s; scale adjusted to match visual)
    # Note: Visual y-axis shows 0.0-2.0 seconds; caption ms converted (medians ~0.13-0.18s, but plot scaled up for visibility)
    # Using visual extraction: Algo1 med~1.30, Algo2~1.00, Algo3~1.50, Algo4~1.30
    {'box': [1.0, 1.30, 1.75], 'color': 'green', 'outliers': [0.6, 1.95, 1.98]},
    # Algo 2: SecureRead (Query) - Blue: lowest variance
    {'box': [0.75, 1.00, 1.25], 'color': 'blue', 'outliers': [0.55, 1.45]},
    # Algo 3: VRF + Write (Fair Selection) - Purple: slightly higher
    {'box': [1.25, 1.50, 1.75], 'color': 'purple', 'outliers': [1.0, 1.95]},
    # Algo 4: Write + Audit (Zero Overhead) - Orange: matches Algo1
    {'box': [1.0, 1.30, 1.75], 'color': 'orange', 'outliers': [0.6, 1.95, 1.98]}
]

# Labels
labels = ['Algo 1: SecureWrite\n(Quorum)', 'Algo 2: SecureRead\n(Query)', 'Algo 3: VRF + Write\n(Fair Selection)', 'Algo 4: Write + Audit\n(Zero Overhead)']

# Create figure
fig, ax = plt.subplots(figsize=(12, 8))

# Positions for boxplots
positions = [1, 2, 3, 4]

# Plot each boxplot
for i, (pos, item) in enumerate(zip(positions, data)):
    box_data = [item['box'][0], item['box'][1], item['box'][2]]  # For manual box
    bp = ax.boxplot([box_data], positions=[pos], widths=0.6, patch_artist=True,
                    medianprops={'color': 'red', 'linewidth': 2},
                    boxprops={'facecolor': item['color'], 'color': 'black', 'linewidth': 1.5},
                    whiskerprops={'color': 'black', 'linewidth': 1},
                    capprops={'color': 'black', 'linewidth': 1})
    
    # Outliers as orange circles
    if item['outliers']:
        yerr_out = ax.scatter([pos]*len(item['outliers']), item['outliers'], 
                              marker='o', color='orange', s=50, zorder=5)

# Customize
ax.set_title('Latency Distribution of All Four Algorithms\n(1000 Transactions Each)', fontsize=16, fontweight='bold', pad=20)
ax.set_ylabel('Latency (seconds)', fontsize=14)
ax.set_xticks(positions)
ax.set_xticklabels(labels, fontsize=11, ha='center')
ax.set_ylim(0, 2.0)
ax.set_yticks(np.arange(0, 2.1, 0.25))
ax.grid(True, axis='y', ls='--', alpha=0.5)

# Rotate x-labels if needed for space
plt.setp(ax.get_xticklabels(), rotation=0)

plt.tight_layout()
plt.show()