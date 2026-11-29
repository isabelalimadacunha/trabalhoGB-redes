# Codificação de canal

# NRZ: 1 vira +1 e 0 vira -1
def nrz_encode(bits):
    levels = []
    for bit in bits:
        if bit == 1:
            levels.append(1)
        else:
            levels.append(-1)
    return levels


# Nível positivo é 1, senão é 0
def nrz_decode(levels):
    bits = []
    for level in levels:
        if level > 0:
            bits.append(1)
        else:
            bits.append(0)
    return bits

# Manchester: 1 vira (-1, +1) e 0 vira (+1, -1)
def manchester_encode(bits):
    levels = []
    for bit in bits:
        if bit == 1:
            levels.extend([ -1, 1 ])
        else:
            levels.extend([ 1, -1 ])
    return levels

    
# Segundo chip maior que o primeiro é 1, senão é 0
def manchester_decode(levels):
    bits = []
    for i in range(0, len(levels), 2):
        first_level = levels[i]
        second_level = levels[i + 1]
        if second_level > first_level:
            bits.append(1)
        else:
            bits.append(0)
    return bits 
