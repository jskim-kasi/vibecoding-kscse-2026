#!/usr/bin/env python3
"""Tutorial 3: CW + Gaussian Random Noise Time Series -> FFT PSD & Parseval Check."""
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

DIR = os.path.dirname(os.path.abspath(__file__))

rng = np.random.default_rng(2026)
fs = 1024.0
T = 4.0
N = int(fs * T)
t = np.arange(N) / fs

f0 = 137.5
A = 0.25
sigma = 1.0

cw = A * np.sin(2.0 * np.pi * f0 * t)
noise = rng.normal(0.0, sigma, size=N)
x = cw + noise

# 1. Verify Parseval's theorem on unwindowed signal
X_raw = np.fft.rfft(x)
power_time = np.mean(x**2)
# For rfft of real even-length N: interior bins count twice, DC and Nyquist count once
weights = np.ones_like(X_raw, dtype=float) * 2.0
weights[0] = 1.0
weights[-1] = 1.0
power_freq = np.sum(weights * (np.abs(X_raw) ** 2)) / (N ** 2)
parseval_rel_err = abs(power_time - power_freq) / power_time
print(f"Parseval check: time_power={power_time:.6f}, freq_power={power_freq:.6f}, rel_err={parseval_rel_err:.2e}")
assert parseval_rel_err < 1e-12

# 2. Hann-windowed one-sided PSD
win = np.hanning(N)
win_norm = np.sum(win ** 2)
X = np.fft.rfft(x * win)
freqs = np.fft.rfftfreq(N, d=1.0 / fs)
psd = (np.abs(X) ** 2) / (fs * win_norm)
psd[1:-1] *= 2.0
psd_db = 10.0 * np.log10(psd + 1e-18)

peak_idx = int(np.argmax(psd))
peak_freq = freqs[peak_idx]
# Noise floor median outside +/- 5 bins around peak
mask = np.ones(len(psd), dtype=bool)
mask[max(0, peak_idx - 5):min(len(psd), peak_idx + 6)] = False
noise_floor_db = float(np.median(psd_db[mask]))
snr_db = float(psd_db[peak_idx] - noise_floor_db)
print(f"Detected peak: f_peak={peak_freq:.3f} Hz (true={f0} Hz), noise_floor={noise_floor_db:.2f} dB/Hz, SNR={snr_db:.2f} dB")

# 3. Plot 2-panel 1D figure
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.8, 5.4), dpi=300)
fig.patch.set_facecolor('#ffffff')

# Top: Time domain (first 0.25 s)
sub = t <= 0.25
ax1.plot(t[sub], x[sub], color='#64748B', lw=0.9, alpha=0.85, label='Noisy signal $x(t) = A\\sin(2\\pi f_0 t) + \\mathcal{N}(0,1)$')
ax1.plot(t[sub], cw[sub], color='#DC2626', lw=1.6, label=f'Buried CW tone ($A={A}$, $f_0={f0}$ Hz)')
ax1.set_xlim(0, 0.25)
ax1.set_xlabel('Time (s)', fontsize=10.5, fontweight='bold', color='#1E293B')
ax1.set_ylabel('Amplitude', fontsize=10.5, fontweight='bold', color='#1E293B')
ax1.set_title('Tutorial 3: Time Series (CW Tone Buried in Gaussian Noise) & FFT Power Spectrum', fontsize=12, fontweight='bold', color='#1B365D', pad=10)
ax1.grid(True, linestyle='--', alpha=0.35, color='#CBD5E1')
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)
ax1.legend(loc='upper right', fontsize=8.8, frameon=True, facecolor='#F8FAFC')

# Bottom: Frequency domain PSD
ax2.plot(freqs, psd_db, color='#1B365D', lw=1.0, label='Hann-windowed PSD')
ax2.axhline(noise_floor_db, color='#D97706', ls='--', lw=1.2, label=f'Median Noise Floor ({noise_floor_db:.1f} dB/Hz)')
ax2.scatter([peak_freq], [psd_db[peak_idx]], color='#DC2626', s=65, zorder=5)
ax2.annotate(f'Peak: {peak_freq:.2f} Hz\nSNR = {snr_db:.1f} dB',
             xy=(peak_freq, psd_db[peak_idx]),
             xytext=(peak_freq + 45, psd_db[peak_idx] - 6),
             fontsize=9.5, fontweight='bold', color='#DC2626',
             arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.2))
ax2.set_xlim(0, fs / 2)
ax2.set_xlabel('Frequency (Hz)', fontsize=10.5, fontweight='bold', color='#1E293B')
ax2.set_ylabel('PSD (dB / Hz)', fontsize=10.5, fontweight='bold', color='#1E293B')
ax2.grid(True, linestyle='--', alpha=0.35, color='#CBD5E1')
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)
ax2.legend(loc='lower right', fontsize=8.8, frameon=True, facecolor='#F8FAFC')

plt.tight_layout()
out_png = os.path.join(DIR, "cw_fft_psd.png")
plt.savefig(out_png, dpi=300)
print(f"Saved {out_png}")
