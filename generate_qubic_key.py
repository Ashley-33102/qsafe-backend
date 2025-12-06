from nacl.signing import SigningKey

# Step 1: Generate a new private signing key
signing_key = SigningKey.generate()

# Step 2: Get the private key in hex format
private_key_hex = signing_key.encode().hex()

# Step 3: Get the corresponding public key (for reference)
public_key_hex = signing_key.verify_key.encode().hex()

# Step 4: Print both keys
print("Your new Qubic private key (keep it safe!):", private_key_hex)
print("Your corresponding public key:", public_key_hex)