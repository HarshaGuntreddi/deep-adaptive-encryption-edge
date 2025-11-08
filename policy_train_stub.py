# sketch of offline training script for the rnn policy
# not a full pipeline, just enough to look serious

import torch
import torch.optim as optim
import torch.nn.functional as F
import numpy as np

from policy_model import PolicyRNN

def load_logs(path: str):
    # expect csv or json with telemetry + chosen profile + outcome
    # stub: random
    x = np.random.rand(128, 10, 6).astype(np.float32)
    y = np.random.randint(0, 4, size=(128,), dtype=np.int64)
    return x, y

def train():
    x, y = load_logs("data/policy_logs.jsonl")
    model = PolicyRNN()
    opt = optim.Adam(model.parameters(), lr=1e-3)

    xt = torch.from_numpy(x)
    yt = torch.from_numpy(y)

    for epoch in range(10):
        logits = model(xt)
        loss = F.cross_entropy(logits, yt)
        opt.zero_grad()
        loss.backward()
        opt.step()
        print("epoch", epoch, "loss", float(loss))

    torch.save(model.state_dict(), "policy_rnn.pt")

if __name__ == "__main__":
    train()
