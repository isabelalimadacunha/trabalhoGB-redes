import numpy as np

# Soma ruído gaussiano nos eixos I e Q de acordo com a SNR por símbolo (S = 1)
def awgn(symbols, snr_db, rng):

    snr = 10 ** (snr_db / 10)
    n0 = 1 / snr
    sigma = np.sqrt(n0 / 2)

    noise_i = rng.normal(0, sigma, len(symbols))   # ruído do eixo I
    noise_q = rng.normal(0, sigma, len(symbols))   # ruído do eixo Q
   
    return symbols + (noise_i + 1j * noise_q)


# AWGN com rajadas fortes que atingem vários símbolos seguidos
def burst_noise(symbols, snr_db, rng, burst_prob=0.001, burst_length=20, burst_sigma=1.0):
    received = awgn(symbols, snr_db, rng)
    starts = np.flatnonzero(rng.random(len(symbols)) < burst_prob)
    for start in starts:
        end = min(start + burst_length, len(symbols))
        noise = rng.normal(0, burst_sigma, end - start) + 1j * rng.normal(0, burst_sigma, end - start)
        received[start:end] += noise
    return received
