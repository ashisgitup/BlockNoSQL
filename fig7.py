# -*- coding: utf-8 -*-
"""
Created on Sat Dec  6 22:11:27 2025

@author: DBA
"""

# figure7_audit_efficiency.py
import matplotlib.pyplot as plt
import numpy as np

# Number of audited samples (k)
samples_k = np.linspace(0, 1000, 1000)

# Tampering rates
tamper_rates = [0.001, 0.01, 0.05]  # 0.1%, 1%, 5%

# Detection probability: 1 - (1 - τ)^k
detection_probs = {}
for rate in tamper_rates:
    detection_probs[rate] = 1 - (1 - rate)**samples_k

# 99% confidence line (dashed)
conf_99 = np.full_like(samples_k, 0.99)

# Samples needed for 99% confidence
samples_for_99 = {rate: np.log(0.01) / np.log(1 - rate) for rate in tamper_rates}

plt.figure(figsize=(10, 6))

# Plot curves
colors = ['blue', 'purple', 'orange']
labels = ['0.1% Records Tampered', '1.0% Records Tampered', '5.0% Records Tampered']
for i, rate in enumerate(tamper_rates):
    plt.plot(samples_k, detection_probs[rate], color=colors[i], linewidth=2.5, label=labels[i])

# 99% line
plt.plot(samples_k, conf_99, 'k--', linewidth=1.5, label='99% Confidence')

# Vertical line for 1% tampering threshold (~460 samples)
plt.axvline(x=samples_for_99[0.01], color='k', linestyle=':', alpha=0.7, label='460 samples → 99% (1%)')

plt.xlabel('Number of Audited Samples (k)')
plt.ylabel('Probability of Detecting Tampering')
plt.title('Audit Efficiency: Detect Tampering with High Confidence\n(Validates Algorithm 4)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

# Save for paper
plt.savefig('audit_efficiency.pdf', dpi=300, bbox_inches='tight')
plt.show()

# Print thresholds
print("Samples for 99% confidence:")
for rate, n in samples_for_99.items():
    print(f"{rate*100:.1f}% tampering: {n:.0f} samples")