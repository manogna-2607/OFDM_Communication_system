# OFDM Simulation Using Python

## Project Overview
This project implements a basic Orthogonal Frequency Division Multiplexing (OFDM) communication system using Python. It demonstrates the transmission and reception of digital data using QPSK modulation over an AWGN channel.

## Objectives
- Understand OFDM modulation and demodulation.
- Implement QPSK modulation.
- Simulate an AWGN communication channel.
- Calculate Bit Error Rate (BER).
- Analyze Peak-to-Average Power Ratio (PAPR).

## Technologies Used
- Python 3
- NumPy
- Matplotlib

## System Parameters
| Parameter | Value |
|---|---|
| FFT Size | 64 |
| Cyclic Prefix | 16 |
| OFDM Symbols | 3000 |
| Modulation | QPSK |
| Channel | AWGN |
| Eb/N0 Range | 0–12 dB |

## Working Process

1. Generate random binary data.
2. Apply QPSK modulation.
3. Perform IFFT for OFDM generation.
4. Add Cyclic Prefix.
5. Transmit the signal through an AWGN channel.
6. Remove the Cyclic Prefix at the receiver.
7. Perform FFT demodulation.
8. Recover the transmitted binary data.
9. Calculate BER.
10. Analyze PAPR.

## Results

The project generates the following graphs:

- BER vs Eb/N0
- Received QPSK Constellation Diagram
- Transmitted vs Received QPSK Constellation
- PAPR Distribution

All generated graphs are saved in the `results` folder.

## Installation

Install the required Python libraries:

```bash
pip install numpy matplotlib
```

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Install the required libraries.
4. Run the Python file:

```bash
python main.py
```

## Applications of OFDM
- Wi-Fi communication
- 4G LTE
- 5G communication
- Digital broadcasting
- Wireless communication systems

## Conclusion

This project demonstrates the fundamental working of an OFDM communication system using QPSK modulation. BER and PAPR analysis help evaluate its communication performance.

## Author
Manogna Golla

Electronics and Communication Engineering