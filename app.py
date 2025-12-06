# app.py
from flask import Flask, request, jsonify
from db import create_profile, get_profile, update_profile, append_to_list, find_all
from qubic_client import store_hash, verify_hash, compute_hash
from utils import build_snapshot, make_qr_string, generate_qr_png
import uuid, os

app = Flask(__name__)

# Create profile
@app.route('/profile', methods=['POST'])
def create_profile_route():
    data = request.json
    # assign an id
    data['id'] = data.get('id') or str(uuid.uuid4())[:8]
    data.setdefault('medical_history', [])
    data.setdefault('aid_received', [])
    data.setdefault('family_members', [])
    data.setdefault('meta', {})
    # store in DB
    create_profile(data)
    # build snapshot and store hash on qubic
    snapshot = build_snapshot(data)
    result = store_hash(snapshot)
    return jsonify({"status":"ok","profile":data,"hash_tx":result})

# Add aid event
@app.route('/profile/<pid>/aid', methods=['PUT'])
def add_aid(pid):
    item = request.json  # {type, date, notes}
    query = {"id": pid}
    res = append_to_list(query, "aid_received", item)
    snapshot = build_snapshot(res)
    tx = store_hash(snapshot)
    return jsonify({"status":"ok","updated_profile":res,"hash_tx":tx})

# Add medical visit
@app.route('/profile/<pid>/medical', methods=['PUT'])
def add_medical(pid):
    item = request.json
    query = {"id": pid}
    res = append_to_list(query, "medical_history", item)
    snapshot = build_snapshot(res)
    tx = store_hash(snapshot)
    return jsonify({"status":"ok","updated_profile":res,"hash_tx":tx})

# Family linking (set guardian and list)
@app.route('/profile/<pid>/family', methods=['PUT'])
def set_family(pid):
    data = request.json   # {guardian: name, members: [...]}
    query = {"id": pid}
    update_data = {"family_guardian": data.get("guardian"), "family_members": data.get("members", [])}
    res = update_profile(query, update_data)
    snapshot = build_snapshot(res)
    tx = store_hash(snapshot)
    return jsonify({"status":"ok","updated_profile":res,"hash_tx":tx})

# Get profile + verification
@app.route('/profile/<pid>', methods=['GET'])
def get_profile_route(pid):
    p = get_profile({"id": pid})
    if not p:
        return jsonify({"status":"error","message":"not found"}), 404
    snapshot = build_snapshot(p)
    v = verify_hash(snapshot)
    return jsonify({"profile": p, "verified": v})

# Verify only
@app.route('/verify/<pid>', methods=['GET'])
def verify_only(pid):
    p = get_profile({"id": pid})
    if not p:
        return jsonify({"status":"error","message":"not found"}), 404
    snapshot = build_snapshot(p)
    v = verify_hash(snapshot)
    return jsonify(v)

# QR payload (returns JSON payload and optionally generate png)
@app.route('/qr/<pid>', methods=['GET'])
def qr_payload(pid):
    p = get_profile({"id": pid})
    if not p:
        return jsonify({"status":"error","message":"not found"}), 404
    snapshot = build_snapshot(p)
    current_hash = compute_hash(snapshot)
    payload = make_qr_string(p['id'], current_hash)
    # optional: create QR file
    filename = f"qrs/{p['id']}.png"
    os.makedirs("qrs", exist_ok=True)
    generate_qr_png(payload, filename)
    return jsonify({"qr_payload": payload, "qr_file": filename})

# Basic stats for dashboard
@app.route('/stats', methods=['GET'])
def stats():
    allp = find_all()
    return jsonify({"count": len(allp)})

if __name__ == '__main__':
    app.run(port=5000, debug=True)