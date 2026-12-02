# Dial-Tone-Multi-Frequency-Decoder


A Python signal-processing project that picks out **DTMF (Dual-Tone Multi-Frequency)** tones, the "touch-tone" sounds a phone makes when you press a key, from a recorded audio file. It uses a bank of Butterworth bandpass filters, one for each DTMF frequency.
 
## Background
 
Every key on a phone keypad sends two sine waves at once: one from a **low-frequency group** (the row) and one from a **high-frequency group** (the column).
 
|            | **1209 Hz** | **1336 Hz** | **1477 Hz** | **1633 Hz** |
|------------|:-----------:|:-----------:|:-----------:|:-----------:|
| **697 Hz** | 1 | 2 | 3 | A |
| **770 Hz** | 4 | 5 | 6 | B |
| **852 Hz** | 7 | 8 | 9 | C |
| **941 Hz** | * | 0 | # | D |
 
To find out which key was pressed, you need to know which low tone and which high tone are present at the same moment. This project builds 8 narrow bandpass filters, one per frequency, and runs the recording through each of them.
 
## How It Works
 
1. **Load the audio**: read `dialtone_with_dtmf.wav` with `scipy.io.wavfile` and build a time axis from the sample rate.
2. **Design the filter bank**: for each of the 8 DTMF frequencies, design a **4th-order Butterworth bandpass** filter with a ±30 Hz passband around the tone, normalized to the Nyquist frequency (Fs / 2 = 22,050 Hz).
3. **Use second-order sections (SOS)**: the filters are built with `output='sos'`, which splits a high-order IIR filter into a cascade of 2nd-order (biquad) stages. Narrow, high-order bandpass filters in plain `(b, a)` form are numerically unstable because of coefficient rounding. SOS avoids that.
4. **Plot frequency responses**: `sosfreqz` computes each filter's magnitude response, plotted in dB on a log-frequency axis with the target tone marked.
5. **Filter the signal**: `sosfilt` runs the recording through every filter in the bank, and the outputs are plotted over time so you can see when each tone is active.
## Output Plots
 
- **Low-group filter responses**: magnitude (dB) vs. frequency for the 697, 770, 852 and 941 Hz filters
- **High-group filter responses**: magnitude (dB) vs. frequency for the 1209, 1336, 1477 and 1633 Hz filters
- **Filtered time-domain signals**: the output of each low-group and high-group filter over the first 10 seconds of the recording
- **Combined view**: low and high filter outputs overlaid
## Requirements
 
- Python 3.8+
- NumPy
- SciPy
- Matplotlib
- sounddevice (imported for optional audio playback)
```bash
pip install numpy scipy matplotlib sounddevice
```
 
## Usage
 
1. Clone the repository:
```bash
git clone https://github.com/shahzadfuze/<repo-name>.git
cd <repo-name>
```
2. Put your recording in the project folder as `dialtone_with_dtmf.wav` (or change the filename in the script).
3. Run the script:
```bash
python dtmf_filter.py
```
 
The plots open one after another. Close each window to move on to the next.
 
## Filter Design Parameters
 
| Parameter        | Value                         |
|------------------|-------------------------------|
| Sampling rate    | 44,100 Hz                     |
| Filter type      | Butterworth bandpass (IIR)    |
| Order            | 4 (cascaded as SOS)           |
| Bandwidth        | ±30 Hz around each DTMF tone  |
| Implementation   | `scipy.signal.butter` + `sosfilt` |
 
The ±30 Hz bandwidth is narrow enough to separate neighboring tones (the closest pair, 697 and 770 Hz, is 73 Hz apart) while still passing the small frequency drift found in real DTMF generators.
 
## Future Work
 
- **Envelope detection**: rectify and low-pass each filter output (or use a Hilbert transform) to get a clean energy envelope per tone
- **Thresholding and decoding**: detect when exactly one low tone and one high tone are above threshold, then map the pair to a keypad digit
- **Goertzel algorithm**: compare against the Goertzel algorithm, the standard efficient method for detecting a small set of known frequencies
- **Real-time decoding**: use `sounddevice` to decode tones live from a microphone
## Concepts Covered
 
- IIR filter design (Butterworth)
- Frequency normalization and the Nyquist frequency
- Second-order sections for numerical stability
- Frequency response analysis (magnitude in dB)
- Filter banks for multi-tone detection
## Author
 
**Shahzad**, Electrical and Computer Engineering, Temple University
[shahzadfuze.dev](https://shahzadfuze.dev)
