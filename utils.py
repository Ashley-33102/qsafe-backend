# utils.py
import json
import pyqrcode
import hashlib
# from qubic_client import compute_hash  # keep if you use Qubic-specific hashing later

# ---------------- Snapshot / Hash functions -----------------
def build_snapshot(profile: dict) -> str:
    """
    Convert profile to a stable JSON string snapshot.
    - Orders keys consistently
    - Removes None values for clean hashing
    """
    snapshot = {
        "id": profile.get("id"),
        "name": profile.get("name"),
        "age": profile.get("age"),
        "family_guardian": profile.get("family_guardian"),
        "family_members": profile.get("family_members", []),
        "camp": profile.get("camp"),
        "medical_history": profile.get("medical_history", []),
        "aid_received": profile.get("aid_received", []),
        "meta": profile.get("meta", {})
    }
    # Remove keys with None values to make hash stable
    clean_snapshot = {k: v for k, v in snapshot.items() if v is not None}
    # Return JSON string with sorted keys for consistent hash
    return json.dumps(clean_snapshot, sort_keys=True)

def hash_snapshot(snapshot_str: str) -> str:
    """
    Generate a SHA-256 hash of the snapshot string
    """
    return hashlib.sha256(snapshot_str.encode("utf-8")).hexdigest()

# ---------------- QR for profile hash -----------------
def make_qr_string(profile_id: str, current_hash: str) -> str:
    """
    QR payload minimal: id + hash
    """
    return json.dumps({"id": profile_id, "hash": current_hash})

def generate_qr_png(payload_str: str, filename: str):
    """
    Create QR code PNG from payload string
    """
    qr = pyqrcode.create(payload_str)
    qr.png(filename, scale=4)
    print(f"QR code saved as {filename}")

# ---------------- NEW: QR for Base64 transaction -----------------
def generate_tx_qr(tx_base64: str, filename: str):
    """
    Generate a QR PNG for the Base64-encoded transaction.
    This allows the frontend to display / scan it.
    """
    qr = pyqrcode.create(tx_base64)
    qr.png(filename, scale=4)
    print(f"Transaction QR code saved as {filename}")