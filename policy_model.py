import torch
import torch.nn as nn

class PolicyRNN(nn.Module):
    def __init__(self, input_size: int = 6, hidden_size: int = 32, num_layers: int = 1, num_actions: int = 4):
        super().__init__()
        self.rnn = nn.GRU(input_size, hidden_size, num_layers, batch_first=True)
        self.head = nn.Linear(hidden_size, num_actions)

    def forward(self, x):
        # x: [batch, seq, feat]
        out, _ = self.rnn(x)
        logits = self.head(out[:, -1, :])
        return logits

def default_policy():
    model = PolicyRNN()
    with torch.no_grad():
        for p in model.parameters():
            p.mul_(0.01)
    model.eval()
    return model
