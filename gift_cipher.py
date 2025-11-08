# toy gift-like block cipher placeholder
# again: not real implementation

from dataclasses import dataclass

@dataclass
class GiftParams:
    block_size: int = 64
    rounds: int = 20

class GiftCipher:
    def __init__(self, key: bytes, params: GiftParams | None = None):
        self.key = key
        self.params = params or GiftParams()

    def encrypt(self, plaintext: bytes) -> bytes:
        # super cheap "confusion": rotate bytes & xor with key
        data = bytearray(plaintext)
        for i in range(len(data)):
            data[i] = ((data[i] << 1) & 0xFE) ^ self.key[i % len(self.key)]
        return bytes(data)

    def decrypt(self, ciphertext: bytes) -> bytes:
        data = bytearray(ciphertext)
        for i in range(len(data)):
            v = data[i] ^ self.key[i % len(self.key)]
            data[i] = (v >> 1) & 0x7F
        return bytes(data)
