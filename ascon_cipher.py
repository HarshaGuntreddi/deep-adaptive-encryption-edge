# toy ascon-like wrapper
# not spec compliant, just shape

from dataclasses import dataclass

@dataclass
class AsconParams:
    variant: str = "ASCON-128"
    rounds: int = 6

class AsconCipher:
    def __init__(self, key: bytes, params: AsconParams | None = None):
        self.key = key
        self.params = params or AsconParams()

    def encrypt(self, nonce: bytes, plaintext: bytes, aad: bytes = b"") -> bytes:
        # fake stream xor with key bytes repeated
        # enough to show wiring, not security
        keystream = (self.key * (len(plaintext) // len(self.key) + 1))[: len(plaintext)]
        return bytes([p ^ k for p, k in zip(plaintext, keystream)])

    def decrypt(self, nonce: bytes, ciphertext: bytes, aad: bytes = b"") -> bytes:
        # xor symmetric
        keystream = (self.key * (len(ciphertext) // len(self.key) + 1))[: len(ciphertext)]
        return bytes([c ^ k for c, k in zip(ciphertext, keystream)])
