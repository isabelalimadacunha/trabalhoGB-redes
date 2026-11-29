
# Converte o texto em uma lista de bits 
def text_to_bits(text):
    bits = []
    for char in text:
        char_bits = bin(ord(char))[2:].zfill(8)
        for bit in char_bits:
            bits.append(int(bit))
    return bits


# Converte uma lista de bits de volta para texto
def bits_to_text(bits):
    text= ""
    for i in range(0, len(bits), 8):
        byte = bits[i:i+8]
        char = chr(int(''.join(str(bit) for bit in byte), 2))
        text += char
    return text
