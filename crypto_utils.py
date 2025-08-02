import base64
import json
import os

from Crypto.Cipher import AES, PKCS1_v1_5
from Crypto.PublicKey import RSA
from Crypto.Util.Padding import pad, unpad


class HybridEncryptionHandler:
    def __init__(self, public_key_path: str, private_key_path: str):
        self.public_key_path = public_key_path
        self.private_key_path = private_key_path
        self._public_cipher = None
        self._private_cipher = None

    def _get_public_cipher(self):
        if not self._public_cipher:
            with open(self.public_key_path, "r") as file:
                public_key = RSA.import_key(file.read())
                self._public_cipher = PKCS1_v1_5.new(public_key)
        return self._public_cipher

    def _get_private_cipher(self):
        if not self._private_cipher:
            with open(self.private_key_path, "r") as file:
                private_key = RSA.import_key(file.read())
                self._private_cipher = PKCS1_v1_5.new(private_key)
        return self._private_cipher

    def decrypt_data(self, encrypted_key_b64: str, encrypted_data_b64: str) -> dict:
        private_cipher = self._get_private_cipher()
        sentinel = b"decryption_failed"
        decrypted_key = private_cipher.decrypt(base64.b64decode(encrypted_key_b64), sentinel=sentinel)
        if decrypted_key == sentinel:
            raise ValueError("RSA decryption failed!")

        encrypted_payload = base64.b64decode(encrypted_data_b64)
        iv = encrypted_payload[:16]
        encrypted_data = encrypted_payload[16:]
        cipher = AES.new(decrypted_key, AES.MODE_CBC, iv)
        decrypted_padded_data = cipher.decrypt(encrypted_data)
        decrypted_data = unpad(decrypted_padded_data, AES.block_size).decode("utf-8")
        return json.loads(decrypted_data)

    def encrypt_response(self, response_data: dict) -> dict:
        session_key = os.urandom(16)
        public_cipher = self._get_public_cipher()
        encrypted_key = base64.b64encode(public_cipher.encrypt(session_key)).decode()
        iv = os.urandom(16)

        json_data = json.dumps(response_data).encode()
        padded_data = pad(json_data, AES.block_size)
        cipher = AES.new(session_key, AES.MODE_CBC, iv)
        encrypted_data = cipher.encrypt(padded_data)
        encrypted_payload = base64.b64encode(iv + encrypted_data).decode()

        return {
            "encryptedKey": encrypted_key,
            "encryptedData": encrypted_payload,
        }
