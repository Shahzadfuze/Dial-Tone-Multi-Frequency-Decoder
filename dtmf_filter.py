import numpy as np
import scipy.signal as signal 
import matplotlib.pyplot as plt
from scipy.signal import TransferFunction
from numpy import sin,cos,exp,pi
import sounddevice as sd
import scipy.io as sio
from scipy.signal import sosfilt, sosfreqz

# Defining Sampling Freq
Fs = 44100 

ny = 0.5*Fs

# Define all our freqs we gonna use
low_tones = [697, 770, 852, 941]
high_tones = [1209, 1336, 1477, 1633] 

low_tones_norm = [0, 0, 0, 0]
high_tones_norm = [0, 0, 0, 0]

low_filter_val = []
high_filter_val = []

# Real
samplerate, data = sio.wavfile.read('dialtone_with_dtmf.wav')

# Create time axis
length = data.shape[0] / samplerate
time = np.linspace(0, length, data.shape[0])

# I have to use sos if I want to use a higher order iir because what it does is like add two second order filters together, 

# Normilizing the freqs to be used in the filter
#for i in range(4): 
#    low_tones_norm[i] = low_tones[i] / ny
#    b,a  = signal.butter(N=5, Wn=[low_tones_norm[i] - 0.02, low_tones_norm[i] + 0.02], btype='band')
#    low_filter_val.append((b,a)) 

plt.figure(figsize=(10,5))
for i in range(4):
    freq = low_tones[i]
    low_tones_norm[i] = low_tones[i] / ny

    # SOS bandpass
    sos = signal.butter(N=4, Wn=[(low_tones[i]-30)/ny, (low_tones[i]+30)/ny], btype='band', output='sos')

    low_filter_val.append(sos)

    # Frequency response
    W, H = signal.sosfreqz(sos, fs=Fs)
    Hdb = 20*np.log10(np.abs(H))

    plt.semilogx(W, Hdb)
    plt.axvline(x=freq, color='k', linestyle='--', alpha=0.7)
    plt.title(f"Low Tone {freq} Hz SOS Bandpass")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude (dB)")
    plt.grid(True)
plt.show()

plt.figure(figsize=(10,5))
for i in range(4):
    freq = high_tones[i]
    high_tones_norm[i] = high_tones[i] / ny

    # SOS bandpass
    sos = signal.butter(N=4, Wn=[(high_tones[i]-30)/ny, (high_tones[i]+30)/ny], btype='band', output='sos')

    high_filter_val.append(sos)

    # Frequency response
    W, H = signal.sosfreqz(sos, fs=Fs)
    Hdb = 20*np.log10(np.abs(H))

    plt.semilogx(W, Hdb)
    plt.axvline(x=freq, color='k', linestyle='--', alpha=0.7)
    plt.title(f"High Tone {freq} Hz SOS Bandpass")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude (dB)")
    plt.grid(True)
plt.show()

plt.figure(figsize=(12,5))

for i in range(4):

    sos = low_filter_val[i]

    low_filtered_data = sosfilt(sos, data)  

    plt.plot(time, low_filtered_data, label=f"{i} Hz Energy")
plt.xlabel("Time [s]")
plt.ylabel("Amplitude")
plt.title(f"Filtered {i} Hz DTMF Tone (Energy Envelope)")
plt.xlim(0, 10)  # zoom to first 10 seconds if needed
plt.grid(True)
plt.legend()
plt.show()

plt.figure(figsize=(12,5))

for i in range(4):

    sos = high_filter_val[i]

    high_filtered_data = sosfilt(sos, data)  

    plt.plot(time, high_filtered_data, label=f"{i} Hz Energy")
plt.xlabel("Time [s]")
plt.ylabel("Amplitude")
plt.title(f"Filtered {i} Hz DTMF Tone (Energy Envelope)")
plt.xlim(0, 10)  # zoom to first 10 seconds if needed
plt.grid(True)
plt.legend()
plt.show()

plt.figure(figsize=(12,5))

for i in range(4):
    plt.plot(time, low_filtered_data, label=f"Low {low_tones[i]} Hz")

for i in range(4):
    plt.plot(time, high_filtered_data, label=f"High {high_tones[i]} Hz")

plt.legend()
plt.xlim(0,10)
plt.show()
