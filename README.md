Q-Safe Backend

> Backend repository for Q-Safe, the blockchain-powered refugee digital identity and aid tracking system. This README is intended for the web developer to understand the project, integrate with the frontend, and continue work while the blockchain RPC issue is being resolved.


Table of Contents

1. Project Overview


2. Current Status


3. Folder Structure


4. Setup Instructions


5. Environment Variables


6. Core Modules


7. How to Run


8. Next Steps for Frontend Integration


9. Notes for Web Developer




---

Project Overview

Q-Safe backend is responsible for:

Creating and storing refugee profiles.

Linking family members via a Family Guardian system.

Tracking aid received (food, water, tents, vaccinations).

Recording medical history and vaccination details.

Generating Qubic blockchain transaction snapshots for profile verification.

Broadcasting transactions to Qubic testnet/mainnet (currently blocked due to RPC issue).


The backend is Python-based with MongoDB for storage and optional Qubic blockchain integration.


---

Current Status

All core backend modules are implemented.

Mock Qubic RPC integration works fully for development and testing.

Real Qubic RPC integration is pending because of the current testnet server issues.

Transaction generation and QR code export works locally.



---

Folder Structure

qsafe-backend/
├─ app.py                 # Main app entry point (Flask/FastAPI placeholder)
├─ db.py                  # MongoDB connection and helpers
├─ utils.py               # Snapshot and hash utility functions
├─ qubic_client.py        # Handles blockchain hash, signing, and transaction logic
├─ generate_qubic_key.py  # Generates Qubic private key
├─ mock_qubic.py          # Mock RPC for testing
├─ requirements.txt       # Python dependencies
├─ tests/                 # Unit tests for backend
│   ├─ test_flow.py
│   ├─ test_mongo.py
├─ .env                   # Environment variables (ignored in Git)
├─ .gitignore             # Ignored files list
├─ README.md              # This file
└─ tx_qr.png              # Sample QR code output


---

Setup Instructions

1. Clone the repo locally



git clone https://github.com/Ashley-33102/qsafe-backend.git
cd qsafe-backend

2. Create a virtual environment and install dependencies



python -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate
pip install -r requirements.txt

3. Create .env file
Include the following variables (without real private key in public repo):



QUBIC_API_URL=https://qubic.world/api
QUBIC_PRIVATE_KEY=YOUR_KEY_HERE
MONGO_URI=your_mongodb_uri
QUBIC_RPC_URL=https://testnet-rpc.qubic.org


---

Environment Variables

Variable	Description

MONGO_URI	MongoDB connection string
QUBIC_API_URL	Qubic API endpoint (currently placeholder)
QUBIC_RPC_URL	Qubic RPC endpoint for broadcasting transactions
QUBIC_PRIVATE_KEY	Private key for signing blockchain transactions



---

Core Modules

db.py – MongoDB connection and profile storage functions.

utils.py – build_snapshot() and hash_snapshot() functions for transaction creation.

qubic_client.py – Generates hash of profiles, prepares transactions, signs with private key, mock and real RPC integration.

mock_qubic.py – Mock blockchain RPC for local testing.

generate_qubic_key.py – Script to generate a Qubic private key for testing.



---

How to Run

1. Activate environment:



source env/bin/activate

2. Run main app (Flask/FastAPI placeholder):



python app.py

3. Run tests (all tests currently pass with mock RPC):



py -m tests.test_flow

4. Generate a transaction QR code:



from qubic_client import prepare_transaction
tx_base64 = prepare_transaction(profile_data, private_key="PLACEHOLDER_KEY")


---

Next Steps for Frontend Integration

Even though RPC is temporarily down, the web developer can:

1. Use the mock RPC for local testing.


2. Display profile data on frontend.


3. Display QR codes generated from transactions.


4. Integrate forms for:

Refugee profile creation

Family linking

Medical history input

Aid tracking



5. Prepare the UI components for real RPC integration once testnet is back.




---

Notes for Web Developer

All blockchain functions are ready; only the network connection is pending.

Sensitive data like private keys are not in the repo; use .env for testing.

Use mock functions until the RPC server is back online.

For QR codes, check the tx_qr.png example in the repo.

You can start working on the dashboard, forms, and API endpoints to connect with frontend.



---
