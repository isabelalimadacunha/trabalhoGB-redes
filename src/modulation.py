# BPSK: cada nível (+1 ou -1) vira um símbolo no eixo I
def bpsk_modulate(levels):
    symbols = []
    for level in levels:
        symbols.append(complex(level, 0))
    return symbols


# Devolve a parte real de cada símbolo, a decisão fica no decode
def bpsk_demodulate(symbols):
    levels = []
    for symbol in symbols:
        levels.append(symbol.real)
    return levels


# QPSK: cada par de níveis vira um símbolo (I, Q) dividido por sqrt(2)
def qpsk_modulate(levels):
    symbols = []
    for i in range(0, len(levels), 2):
        s = complex(levels[i], levels[i + 1]) / (2 ** 0.5)
        symbols.append(s)

    return symbols


# Devolve I e Q de cada símbolo, multiplicados por sqrt(2)
def qpsk_demodulate(symbols):
    levels = []
    for symbol in symbols:
        levels.append(symbol.real * (2 ** 0.5))
        levels.append(symbol.imag * (2 ** 0.5))
    return levels
