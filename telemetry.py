import time
from dataclasses import dataclass
from typing import Dict
import psutil
import random

@dataclass
class EdgeTelemetry:
    cpu: float
    mem: float
    temp: float
    rtt_ms: float
    packet_loss: float
    threat_score: float
    power_mode: str

def sample_telemetry() -> EdgeTelemetry:
    cpu = psutil.cpu_percent(interval=0.1)
    mem = psutil.virtual_memory().percent
    temp = _read_temp()
    rtt_ms = random.uniform(5, 120)
    packet_loss = random.uniform(0.0, 0.3)
    threat_score = random.uniform(0.0, 1.0)
    power_mode = "balanced"
    return EdgeTelemetry(cpu, mem, temp, rtt_ms, packet_loss, threat_score, power_mode)

def _read_temp() -> float:
    try:
        temps = psutil.sensors_temperatures()
        for arr in temps.values():
            if arr:
                return float(arr[0].current)
    except Exception:
        pass
    return 45.0

def to_features(t: EdgeTelemetry) -> Dict[str, float]:
    return {
        "cpu": t.cpu / 100.0,
        "mem": t.mem / 100.0,
        "temp": (t.temp - 30.0) / 70.0,
        "rtt": t.rtt_ms / 200.0,
        "loss": t.packet_loss,
        "threat": t.threat_score,
    }
