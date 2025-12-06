# tests/test_flow.py

from db import create_profile, get_profile
from utils import build_snapshot, hash_snapshot, generate_tx_qr
from qubic_client import (
    store_hash,
    verify_hash,
    prepare_transaction,
    broadcast_transaction
)
import uuid  # for unique IDs

def test_full_flow():
    print("STEP 1: Creating dummy profile...")

    # Generate a unique _id every time to avoid duplicate key errors
    unique_id = str(uuid.uuid4())

    profile = {
        "_id": unique_id,
        "id": unique_id,  # needed for snapshot consistency
        "name": "Ali",
        "age": 23,
        "family_guardian": None,
        "family_members": [],
        "camp": "TestCamp",
        "medical_history": [],
        "aid_received": [],
        "meta": {}
    }

    # STEP 1: Save profile in MongoDB
    create_profile(profile)
    print("Profile saved with _id:", unique_id)

    # STEP 2: Prepare snapshot
    snapshot = build_snapshot(profile)
    print("\nSnapshot:", snapshot)

    # STEP 3: Generate hash
    h = hash_snapshot(snapshot)
    print("\nHash:", h)

    # STEP 4: Store hash using mock/placeholder Qubic client
    stored_hash = store_hash(profile)
    print("\nHash stored in Qubic (mock/placeholder):", stored_hash)

    # STEP 5: Retrieve profile again from DB
    saved = get_profile({"_id": unique_id})
    print("\nSaved profile from DB:", saved)

    # STEP 6: Verify hash using mock/placeholder Qubic client
    result = verify_hash(saved)
    print("\nVerification result:", result)

    # ----------- NEW: Prepare & broadcast transaction -------------
    tx_base64 = prepare_transaction(saved)
    print("\nPrepared Base64 transaction:", tx_base64)

    broadcast_result = broadcast_transaction(tx_base64)
    print("\nBroadcast placeholder result:", broadcast_result)

    # ----------- NEW: Generate QR for transaction -------------
    generate_tx_qr(tx_base64, "tx_qr.png")
    print("\nTransaction QR code generated: tx_qr.png")


if __name__ == "__main__":
    test_full_flow()