import numpy as np
from src import channel, line_coding, message, metrics, modulation
import matplotlib.pyplot as plt

NUM_BITS = 1000000
SNRS_DB = range(0, 11) # 0 a 10 dB
SEED = 42
DEMO_SNRS_DB = [0, 4, 8]
DEFAULT_MESSAGE = "Redes de Computadores"

# Transmite os bits pelo canal com ruído e devolve os bits recebidos
def transmit(bits, encode, decode, modulate, demodulate, noise, snr_db, rng):
    levels = encode(bits)
    symbols = modulate(levels)
    received = noise(symbols, snr_db, rng)
    received_levels = demodulate(received)

    return decode(received_levels)

line_codes = {
    "NRZ": (line_coding.nrz_encode, line_coding.nrz_decode),
    "Manchester": (line_coding.manchester_encode, line_coding.manchester_decode)
}
modulations = {
    "BPSK": (modulation.bpsk_modulate, modulation.bpsk_demodulate),
    "QPSK": (modulation.qpsk_modulate, modulation.qpsk_demodulate)
}

def save_log(results, path):
    with open(path, "w") as file:
        file.write("line_code,modulation,snr_db,ber\n")
        for (line_code_name, modulation_name), ber_values in results.items():
            for snr_db, ber in zip(SNRS_DB, ber_values):
                file.write(f"{line_code_name},{modulation_name},{snr_db},{ber}\n")

# Desenha a BER de cada combinação, e a referência (se houver) tracejada na mesma cor
def plot_results(results, title, path, reference=None):
    plt.figure(figsize=(10, 6))

    for i, ((line_code_name, modulation_name), ber_values) in enumerate(results.items()):
        color = f"C{i}"
        # BER 0 não aparece em escala log, então vira nan e o ponto não é desenhado
        ber_values = [ber if ber > 0 else np.nan for ber in ber_values]
        plt.semilogy(SNRS_DB, ber_values, marker="o", color=color, label=f"{line_code_name} + {modulation_name}")
        if reference is not None:
            reference_values = [ber if ber > 0 else np.nan for ber in reference[(line_code_name, modulation_name)]]
            plt.semilogy(SNRS_DB, reference_values, linestyle="--", color=color, alpha=0.5)

    if reference is not None:
        plt.plot([], [], linestyle="--", color="gray", label="AWGN (referência)")

    plt.xlabel("SNR (dB)")
    plt.ylabel("BER")
    plt.title(title)
    plt.grid(True, which="major")
    plt.grid(True, which="minor", linestyle=":", alpha=0.4)
    plt.legend()
    plt.savefig(path, dpi=150)
    plt.close()


# Transmite a mensagem em algumas SNR para mostrar o efeito do ruído no texto
def show_message(text, noise, line_codes, modulations, rng):
    bits = message.text_to_bits(text)
    print(f"\nMensagem enviada: {text}\n")
    for line_code_name, (encode, decode) in line_codes.items():
        for modulation_name, (modulate, demodulate) in modulations.items():
            for snr_db in DEMO_SNRS_DB:
                received_bits = transmit(bits, encode, decode, modulate, demodulate, noise, snr_db, rng)
                received_text = message.bits_to_text(received_bits)
                print(f"{line_code_name:<11}{modulation_name:<6}{snr_db:>3} dB   {received_text}")
    print()


# Mede a BER de todas as combinações em todas as SNR com o ruído escolhido
def run_simulation(noise, rng):
    results = {}
    for line_code_name, (encode, decode) in line_codes.items():
        for modulation_name, (modulate, demodulate) in modulations.items():
            ber = []
            for snr_db in SNRS_DB:
                bits = rng.integers(0, 2, NUM_BITS).tolist()
                received_bits = transmit(bits, encode, decode, modulate, demodulate, noise, snr_db, rng)
                ber.append(metrics.bit_error_rate(bits, received_bits))
                print(f"{line_code_name:<11}{modulation_name:<6}{snr_db:>3} dB   BER = {ber[-1]:.2e}")

            results[(line_code_name, modulation_name)] = ber
    return results


def main():
    rng = np.random.default_rng(SEED)

    text = input("Digite a mensagem que deseja transmitir: ") or DEFAULT_MESSAGE
    answer = input("Adicionar ruído em rajada na transmissão? (s/n): ")
    if answer.strip().lower() == "s":
        demo_noise = channel.burst_noise
        print("\nCanal: AWGN com rajadas")
    else:
        demo_noise = channel.awgn
        print("\nCanal: AWGN")
    # gerador separado para a demonstração não mudar os resultados da simulação
    show_message(text, demo_noise, line_codes, modulations, np.random.default_rng(SEED))

    print("Simulação com ruído AWGN")
    awgn_results = run_simulation(channel.awgn, rng)
    save_log(awgn_results, "results/logs/ber_awgn.csv")
    plot_results(awgn_results, "BER x SNR com ruído AWGN", "results/plots/ber_awgn.png")

    print("\nSimulação com ruído em rajada")
    burst_results = run_simulation(channel.burst_noise, rng)
    save_log(burst_results, "results/logs/ber_burst.csv")
    plot_results(burst_results, "BER x SNR com ruído em rajada", "results/plots/ber_burst.png", reference=awgn_results)


if __name__ == "__main__":
    main()
