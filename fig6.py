# -*- coding: utf-8 -*-
"""
Created on Sat Dec  6 21:55:11 2025

@author: DBA
"""

# figure6_storage_explosion.py
import matplotlib.pyplot as plt
import numpy as np

# Number of transactions (log scale)
tx_count = np.logspace(3, 7, 100)  # 10^3 to 10^7

# Average record size = 25 KB
avg_size_kb = 25

# Pure Blockchain: all data on-chain
pure_storage_gb = tx_count * avg_size_kb / 1e6  # KB → GB

# Hybrid: only 100 bytes on-chain per transaction
onchain_bytes_per_tx = 100
hybrid_onchain_gb = tx_count * onchain_bytes_per_tx / 1e9  # bytes → GB

# Hybrid: full data off-chain in MongoDB (3× replication)
offchain_gb = tx_count * avg_size_kb * 3 / 1e6  # 3× replication

plt.figure(figsize=(10, 6))

# Pure blockchain (red)
plt.plot(tx_count, pure_storage_gb, 'r-', linewidth=4, label='Pure Blockchain (All Data On-Chain)')

# Hybrid on-chain (green, filled area)
plt.fill_between(tx_count, 0, hybrid_onchain_gb, color='green', alpha=0.4)
plt.plot(tx_count, hybrid_onchain_gb, 'g-', linewidth=4, label='Hybrid: On-Chain (Only References)')

# Hybrid off-chain (purple)
plt.plot(tx_count, offchain_gb, color='#9467bd', linestyle='-', linewidth=4, alpha=0.9,
         label='Hybrid: Off-Chain (MongoDB)')

plt.yscale('log')
plt.xscale('log')
plt.ylim(1e-3, 1e5)
plt.grid(True, which="both", ls="--", alpha=0.5)
plt.title("Storage Explosion Prevented by Hybrid Design\n(10 Million Transactions)", fontsize=14, pad=20)
plt.xlabel("Number of Transactions", fontsize=12)
plt.ylabel("Storage Required (GB)", fontsize=12)
plt.legend(fontsize=11)
plt.tight_layout()

# Save for paper
plt.savefig("storage_explosion.pdf", dpi=300, bbox_inches='tight')
plt.show()