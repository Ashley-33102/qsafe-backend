# qubic_client.py
import os
import json
import hashlib
import base64
import requests
from dotenv import load_dotenv
from utils import build_snapshot, hash_snapshot
from qubipy.rpc import rpc_client

load_dotenv()

# ----------------- RPC Setup -----------------
QUBIC_RPC_URL = os.getenv("QUBIC_RPC_URL", "https://testnet-rpc.qubic.org")
QUBIC_PRIVATE_KEY = os.getenv("QUBIC_PRIVATE_KEY")  # <-- YOUR REAL KEY COMES FROM .env

RPC = rpc_client.QubiPy_RPC(QUBIC_RPC_URL)
REAL_QUBIC = True


# ----------------- Hash utilities -----------------
def compute_hash(data: dict) -> str:
    profile_json = json.dumps(data, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(profile_json.encode('utf-8')).hexdigest()


def store_hash(data: dict) -> str:
    h = compute_hash(data)

    if hasattr(RPC, "store_hash"):
        RPC.store_hash(h)

    return h


def verify_hash(profile: dict) -> bool:
    h = compute_hash(profile)

    if hasattr(RPC, "verify_hash"):
        return RPC.verify_hash(h)

    return True


# ----------------- Tick info -----------------
def get_current_tick() -> int:
    try:
        resp = requests.get(f"{QUBIC_RPC_URL}/tick-info")
        if resp.status_code == 200:
            data = resp.json()
            return data.get("tickInfo", {}).get("tick", 0)
    except Exception:
        pass

    return 0


# ----------------- Transaction functions -----------------
def sign_transaction(tx_payload: dict) -> bytes:
    """
    Signs the transaction using your private key from .env
    (Real signing logic will replace this later)
    """

    if not QUBIC_PRIVATE_KEY:
        print("⚠️ WARNING: No private key found in .env, using placeholder")
        tx_payload["signedBy"] = "PLACEHOLDER_KEY"
    else:
        tx_payload["signedBy"] = QUBIC_PRIVATE_KEY

    tx_bytes = json.dumps(tx_payload, sort_keys=True).encode("utf-8")
    return tx_bytes


def prepare_transaction(profile_data: dict) -> str:
    """
    Build and return Base64-encoded transaction
    """

    snapshot = build_snapshot(profile_data)
    h = hash_snapshot(snapshot)

    tx_obj = {
        "profileId": profile_data.get("id"),
        "hash": h,
        "tick": get_current_tick()
    }

    tx_bytes = sign_transaction(tx_obj)
    tx_base64 = base64.b64encode(tx_bytes).decode("utf-8")

    return tx_base64


def broadcast_transaction(tx_base64: str) -> dict:
    """
    Broadcast Base64 transaction to Qubic network.
    """

    payload = {"encodedTransaction": tx_base64}

    try:
        resp = requests.post(f"{QUBIC_RPC_URL}/broadcast-transaction", json=payload)

        if resp.status_code == 200:
            return resp.json()

        return {"error": resp.text, "status": resp.status_code}

    except Exception as e:
        return {"error": str(e)}