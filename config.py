import os

PROFILE_UPDATE_SECONDS = int(os.getenv("PROFILE_UPDATE_SECONDS", "5"))
LATENCY_TARGET_MS = int(os.getenv("LATENCY_TARGET_MS", "40"))
MAX_CPU_PERCENT = int(os.getenv("MAX_CPU_PERCENT", "70"))
MAX_POWER_MODE = os.getenv("MAX_POWER_MODE", "balanced")  # balanced / perf / low
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
KEY_MATERIAL = os.getenv("KEY_MATERIAL", "deadbeefcafebabe")
