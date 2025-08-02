import os

from crypto_utils import HybridEncryptionHandler


def runner():
    public_key_path = os.getenv("PUBLIC_KEY")
    private_key_path = os.getenv("PRIVATE_KEY")
    plain_dict = {"message": "Hello World!"}
    print("Encrypting Data")
    enc_util = HybridEncryptionHandler(public_key_path=public_key_path, private_key_path=private_key_path)
    cipher_dict = enc_util.encrypt_response(plain_dict)
    print(cipher_dict)
    print("Decrypting Data")
    print(enc_util.decrypt_data(cipher_dict.get("encryptedKey"), cipher_dict.get("encryptedData")))


if __name__ == "__main__":
    runner()
