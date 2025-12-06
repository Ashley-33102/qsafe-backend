# mock_qubic.py
import hashlib, time

class MockQubicRPC:
    def __init__(self):
        self.ledger = {}               # tick -> hash
        self.tick = int(time.time())

    def get_latest_tick(self):
        self.tick += 1
        return self.tick

    def store_hash(self, data_hash: str):
        tick = self.get_latest_tick()
        self.ledger[tick] = data_hash
        return {"tick": tick, "hash": data_hash, "status": "stored"}

    def verify_hash(self, data_hash: str):
        for tick, stored_hash in self.ledger.items():
            if stored_hash == data_hash:
                return {"verified": True, "tick": tick}
        return {"verified": False, "tick": None}

    @staticmethod
    def compute_hash(data: dict):
        import json, hashlib
        # deterministic JSON string
        profile_json = json.dumps(data, sort_keys=True, separators=(',',':'))
        return hashlib.sha256(profile_json.encode('utf-8')).hexdigest()