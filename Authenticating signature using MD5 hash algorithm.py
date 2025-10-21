import hashlib

# Function to generate MD5 hash (signature)
def generate_md5_signature(message: str) -> str:
    """
    Generates an MD5 hash for a given message.
    """
    md5_hash = hashlib.md5()
    md5_hash.update(message.encode('utf-8'))
    return md5_hash.hexdigest()

# Function to verify the signature
def verify_md5_signature(message: str, received_signature: str) -> bool:
    """
    Verifies whether the given signature matches the message's MD5 hash.
    """
    calculated_signature = generate_md5_signature(message)
    return calculated_signature == received_signature


# --- Main Program ---

print("=== MD5 Signature Authentication System ===")

# Sender Side
original_message = input("\nEnter the message to send: ")
signature = generate_md5_signature(original_message)

print("\n--- Sender Side ---")
print("Original Message:", original_message)
print("Generated MD5 Signature:", signature)

# Simulating message transmission (receiver receives both)
received_message = original_message
received_signature = signature

# Receiver Side
print("\n--- Receiver Side ---")
print("Received Message:", received_message)
print("Received Signature:", received_signature)

# Verify authenticity
if verify_md5_signature(received_message, received_signature):
    print("\n✅ Signature Verified: Message is authentic and unchanged.")
else:
    print("\n❌ Signature Verification Failed: Message has been altered or signature is invalid!")