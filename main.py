import numpy as np
import matplotlib.pyplot as plt
import os

# OFDM Parameters
NFFT, NCP, N_SYMBOLS = 64, 16, 3000
np.random.seed(42)
os.makedirs("results", exist_ok=True)

# Generate Binary Data
bits = np.random.randint(0, 2, (N_SYMBOLS, NFFT, 2))

# QPSK Modulation
qpsk = ((1 - 2*bits[:,:,0]) + 1j*(1 - 2*bits[:,:,1])) / np.sqrt(2)

# OFDM Modulation
ofdm = np.fft.ifft(qpsk, axis=1)
tx = np.concatenate((ofdm[:, -NCP:], ofdm), axis=1)

# AWGN Channel
def transmit(tx, ebn0):
    power = np.mean(np.abs(tx)**2)
    noise_var = power / (2 * np.log2(4) * 10**(ebn0/10))
    noise = np.sqrt(noise_var) * (
        np.random.randn(*tx.shape) + 1j*np.random.randn(*tx.shape)
    )
    return tx + noise

# Receiver
def receiver(rx):
    rx = rx[:, NCP:]
    symbols = np.fft.fft(rx, axis=1)

    decoded = np.zeros_like(bits)
    decoded[:,:,0] = (symbols.real < 0)
    decoded[:,:,1] = (symbols.imag < 0)

    return symbols, decoded

# BER Calculation
EbN0_values = np.arange(0, 13, 2)
BER_values = []

for ebn0 in EbN0_values:
    rx = transmit(tx, ebn0)
    symbols, decoded = receiver(rx)
    ber = np.mean(bits != decoded)
    BER_values.append(ber)
    print(f"Eb/N0 = {ebn0} dB, BER = {ber}")

# BER Plot
plt.figure(figsize=(8,5))
plt.semilogy(EbN0_values, BER_values, 'o-')
plt.xlabel("Eb/N0 (dB)")
plt.ylabel("BER")
plt.title("BER Performance of OFDM System")
plt.grid(True, which="both")
plt.savefig("results/BER_vs_EbN0.png")
plt.show()

# QPSK Constellation
plt.figure(figsize=(7,6))
plt.scatter(symbols[0].real, symbols[0].imag)
plt.xlabel("In-phase (I)")
plt.ylabel("Quadrature (Q)")
plt.title("Received QPSK Constellation")
plt.grid()
plt.axis("equal")
plt.savefig("results/QPSK_Constellation.png")
plt.show()

# Transmitted vs Received Constellation
plt.figure(figsize=(8,7))
plt.scatter(qpsk[0].real, qpsk[0].imag, label="Transmitted")
plt.scatter(symbols[0].real, symbols[0].imag, marker='x', label="Received")
plt.xlabel("In-phase (I)")
plt.ylabel("Quadrature (Q)")
plt.title("Transmitted vs Received QPSK")
plt.legend()
plt.grid()
plt.axis("equal")
plt.savefig("results/Transmitted_vs_Received.png")
plt.show()

# PAPR Analysis
power = np.abs(ofdm)**2
papr_db = 10*np.log10(np.max(power, axis=1)/np.mean(power, axis=1))

print("\nAverage PAPR:", np.mean(papr_db), "dB")
print("Maximum PAPR:", np.max(papr_db), "dB")

# PAPR Distribution
plt.figure(figsize=(8,5))
plt.hist(papr_db, bins=40)
plt.xlabel("PAPR (dB)")
plt.ylabel("Number of OFDM Symbols")
plt.title("PAPR Distribution")
plt.grid()
plt.savefig("results/PAPR_Distribution.png")
plt.show()