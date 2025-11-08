from fastapi import FastAPI
from pydantic import BaseModel
import base64

from adaptive_agent import agent
from telemetry import sample_telemetry
from edge_encryptor import encrypt_message

app = FastAPI(title="deep-adaptive-encryption-edge")

class EncryptRequest(BaseModel):
    data: str

class EncryptResponse(BaseModel):
    profile: str
    cipher: str
    strength: str
    ciphertext_b64: str

@app.get("/health")
async def health():
    return {"ok": True}

@app.get("/profile")
async def current_profile():
    tel = sample_telemetry()
    profile = agent.choose_profile()
    return {
        "telemetry": tel.__dict__,
        "selected_profile": profile.name,
        "cipher": profile.cipher,
        "strength": profile.strength,
        "notes": profile.notes,
    }

@app.post("/encrypt", response_model=EncryptResponse)
async def encrypt(req: EncryptRequest):
    data = req.data.encode("utf-8")
    profile, ct = encrypt_message(data)
    return EncryptResponse(
        profile=profile.name,
        cipher=profile.cipher,
        strength=profile.strength,
        ciphertext_b64=base64.b64encode(ct).decode("ascii"),
    )
