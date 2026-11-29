
# BER (Bit Error Rate) 
def bit_error_rate(sent_bits, received_bits):
    errors = 0
    for sent_bit, received_bit in zip(sent_bits, received_bits):
        if sent_bit != received_bit:
            errors += 1
    return errors / len(sent_bits)

