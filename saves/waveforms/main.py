import numpy as np

half = False                          # True: one period fills only the first half of the table
sample_count = 2048 if half else 4096
suffix = "-cutoff" if half else ""
 
period = 2*np.pi
n = sample_count
x = np.linspace(0, period, n, endpoint=False)
rng = np.random.default_rng(1234)     # fixed seed: same file every run
triangle = (2/np.pi) * np.arcsin(np.sin(x))
 
rng = np.random.default_rng(1234)    # fixed seed: same file every run
x = np.linspace(0, period, sample_count, endpoint=False)
 
def colored_noise(n, alpha):
    # Build the spectrum directly: magnitude ~ 1/f^alpha with random phases.
    # Doing it in the frequency domain makes the result exactly periodic over
    # n samples, so the table loops with no click at the wrap-around point.
    bins = n // 2 + 1
    f = np.arange(bins, dtype=float)
    mag = np.zeros(bins)
    mag[1:] = f[1:] ** (-alpha)                  # bin 0 (DC) stays 0
    phase = rng.uniform(0, 2 * np.pi, bins)
    y = np.fft.irfft(mag * np.exp(1j * phase), n)
    return y / np.max(np.abs(y))                 # normalise to +-1
 

 
# Only ONE block below should be active (uncommented).
# Each block sets the output file name and the waveform values.
 
# ---- White noise: flat spectrum ----
#name = "white-noise"
#y = colored_noise(sample_count, 0.0)
 
# ---- Falling saw: starts at +1, falls linearly towards -1 ----
# name = "falling-saw-cutoff"
# y = 1 - (x / np.pi)
 
# ---- Rising saw: starts at -1, rises linearly towards +1 ----
# name = "saw-cutoff"
# y = (x / np.pi) - 1
 
# ---- Sine ----
# name = "sine-cutoff"
# y = np.sin(x)
 
# ---- Square: +1 for the first half period, -1 for the second ----
# name = "square-cutoff"
# y = np.where(x < np.pi, 1.0, -1.0)
 
# ---- Triangle: starts at 0, peaks at +1, then -1, same phase as the sine ----
# name = "triangle-cutoff"
# y = (2 / np.pi) * np.arcsin(np.sin(x))

# ---- Pulse 25%: thinner and more nasal than a square ----
#name = "pulse-25"
#y = np.where(x < period*0.25, 1.0, -1.0)
 
# ---- Pulse 12.5%: even thinner ----
#name = "pulse-12"
#y = np.where(x < period*0.125, 1.0, -1.0)
 
# ---- Soft-clipped sine: rounded square, warm and overdriven (bigger multiplier = squarer) ----
#name = "soft-clip-sine"
#y = np.tanh(3*np.sin(x))
 
# ---- Wavefolded sine: metallic and bright ----
#name = "wavefold-sine"
#y = np.sin(3*np.sin(x))
 
# ---- FM bell: electric-piano / bell tone ----
#name = "fm-bell"
#y = np.sin(x + 2*np.sin(2*x))
 
# ---- Full-wave rectified sine: an octave up and a bit buzzy ----
#name = "rectified-sine"
#y = np.abs(np.sin(x))
 
# ---- Half-wave rectified sine: hollow and pulsey ----
#name = "half-rectified-sine"
#y = np.maximum(np.sin(x), 0)
 
# ---- Organ: sine plus a few harmonics, like drawbars ----
#name = "organ"
#y = np.sin(x) + 0.5*np.sin(2*x) + 0.25*np.sin(3*x) + 0.125*np.sin(4*x)
 
# ---- Odd harmonics only: hollow, reedy (clarinet-like) ----
#name = "odd-harmonics"
#y = sum(np.sin(k*x)/k for k in (1, 3, 5, 7, 9))
 
# ---- Even harmonics only: fuller ----
#name = "even-harmonics"
#y = sum(np.sin(k*x)/k for k in (2, 4, 6, 8, 10))
 
# ---- Staircase sine: bit-crushed, retro (fewer steps = rougher) ----
#name = "staircase-sine"
#y = np.round(np.sin(x)*4)/4
 
# ---- Stepped random (sample and hold): robotic and glitchy, change the seed for other patches ----
#name = "stepped-random"
#y = np.repeat(rng.uniform(-1, 1, 16), n//16)
 
# ---- Trapezoid: between a triangle and a square ----
#name = "trapezoid"
#y = np.clip(1.5*triangle, -1, 1)
 
# ---- Band-limited falling saw: fewer harmonics, less aliasing at high notes (N = harmonic count) ----
#name = "bl-falling-saw"
#y = (2/np.pi) * sum(np.sin(k*x)/k for k in range(1, 48))
 
# ---- Band-limited square: odd harmonics only, less aliasing at high notes ----
name = "bl-square"
y = (4/np.pi) * sum(np.sin(k*x)/k for k in range(1, 48, 2))
 
 
# Remove any DC offset (pulses, rectified sines...), then normalise to +-1.
#y = y - y.mean()
y = y / np.max(np.abs(y))
 
with open(f"{name}.txt", "w") as f:
    for i in range(len(y)):
        f.write(f"{y[i]}\n")

