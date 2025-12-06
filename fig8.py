# -*- coding: utf-8 -*-
"""
Created on Sat Dec  6 23:26:23 2025

@author: DBA
"""

import matplotlib.pyplot as plt
import numpy as np

# Data points exactly as in the original IEEE paper Figure 8
points = {
    "Pure Blockchain":     (8, 9.8),      # ~Bitcoin/Ethereum level
    "Proposed Hybrid":     (1200, 9.5),   # Their system
    "NoSQL Only":          (8000, 4.2),   # MongoDB/Cassandra style
    "Traditional DB":      (3500, 2.8),   # PostgreSQL/MySQL
}

# Create figure
plt.figure(figsize=(11, 7))
ax = plt.gca()
ax.set_xscale('log')  # Performance axis is logarithmic

# Plot each point with correct colors and sizes
for label, (x, y) in points.items():
    if label == "Pure Blockchain":
        color = "#e74c3c"   # red
        zorder = 5
    elif label == "Proposed Hybrid":
        color = "#2ecc71"   # green
        zorder = 6
    elif label == "NoSQL Only":
        color = "#3498db"   # blue
        zorder = 4
    else:  # Traditional DB
        color = "#7f8c8d"   # gray
        zorder = 3

    ax.scatter(x, y, s=600, c=color, edgecolors='black', linewidth=1.8, zorder=zorder, alpha=0.95)

    # Add labels with slight offset for readability
    if label == "Pure Blockchain":
        ax.text(x, y + 0.5, label, fontsize=14, fontweight='bold', ha='center', color='#c0392b')
    elif label == "Proposed Hybrid":
        ax.text(x, y + 0.5, label, fontsize=15, fontweight='bold', ha='center', color='#27ae60')
    elif label == "NoSQL Only":
        ax.text(x + 1000, y + 0.3, label, fontsize=13, ha='left', va='center')
    else:
        ax.text(x + 600, y - 0.6, label, fontsize=13, ha='left', va='top')

# Titles and labels
plt.title("Security-Performance Trade-off Space\nProposed Hybrid Achieves Near-Optimal Balance",
          fontsize=17, fontweight='bold', pad=30)
plt.xlabel("Performance (Transactions Per Second)", fontsize=14, labelpad=12)
plt.ylabel("Security & Immutability Score", fontsize=14, labelpad=12)

# Axis settings
ax.set_xlim(5, 20000)
ax.set_ylim(0, 11)
ax.set_xticks([10**0, 10**1, 10**2, 10**3, 10**4])
ax.set_xticklabels(['10⁰', '10¹', '10²', '10³', '10⁴'])
ax.set_yticks(np.arange(0, 11, 2))

# Light grid + subtle green zone highlighting the ideal area
ax.grid(True, which="both", ls="--", linewidth=0.7, alpha=0.5)
rect = plt.Rectangle((500, 8.5), 18000, 2, facecolor='green', alpha=0.08, zorder=1)
ax.add_patch(rect)

plt.tight_layout()
plt.show()