import os
import time
from typing import Tuple

from ascon_cipher import AsconCipher
from gift_cipher import GiftCipher
from adaptive_agent import agent, CryptoProfile

from config import KEY_MATERIAL

KEY = KEY_MATERIAL.encode("utf-8")[:16] or b"defaultkey123456"

def select_cipher(profile: CryptoProfile):
    if profile.cipher == "ascon":
        return AsconCipher(KEY)
    else:
        return GiftCipher(KEY)

def encrypt_message(payload: bytes) -> Tuple[CryptoProfile, bytes]:
    profile = agent.choose_profile()
    cipher = select_cipher(profile)
    if profile.cipher == "ascon":
        nonce = b"0" * 16
        ct = cipher.encrypt(nonce, payload)
    else:
        ct = cipher.encrypt(payload)
    return profile, ct
