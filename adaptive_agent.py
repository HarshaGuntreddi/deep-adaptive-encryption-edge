import time
from dataclasses import dataclass
from typing import Literal

import torch
import numpy as np

from policy_model import default_policy
from telemetry import sample_telemetry, to_features

ProfileName = Literal["ascon_strong", "ascon_fast", "gift_ultra_light", "gift_balanced"]

@dataclass
class CryptoProfile:
    name: ProfileName
    cipher: str
    strength: str
    notes: str

PROFILES = [
    CryptoProfile("ascon_strong", "ascon", "high", "max rounds ascon style"),
    CryptoProfile("ascon_fast", "ascon", "med", "reduced rounds pseudo"),
    CryptoProfile("gift_ultra_light", "gift", "low", "tiny cost, lowest security"),
    CryptoProfile("gift_balanced", "gift", "med", "balanced cost/security"),
]

class AdaptiveAgent:
    def __init__(self):
        self.model = default_policy()
        self.history = []

    def choose_profile(self) -> CryptoProfile:
        tel = sample_telemetry()
        feats = to_features(tel)
        self.history.append(feats)
        # keep last 10
        self.history = self.history[-10:]

        x = np.array([[list(f.values()) for f in self.history]], dtype=np.float32)
        xt = torch.from_numpy(x)
        with torch.no_grad():
            logits = self.model(xt)
            probs = torch.softmax(logits, dim=-1)[0].numpy()
        idx = int(probs.argmax())
        return PROFILES[idx]

agent = AdaptiveAgent()
