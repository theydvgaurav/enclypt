from Crypto.PublicKey import RSA


def generate_rsa_keypair(public_key_path: str = "public.pem", private_key_path: str = "private.pem",
                         key_size: int = 2048):
    key = RSA.generate(key_size)
    private_key = key.export_key()
    with open(private_key_path, 'wb') as priv_file:
        priv_file.write(private_key)
    public_key = key.publickey().export_key()
    with open(public_key_path, 'wb') as pub_file:
        pub_file.write(public_key)

    print(f"Keys generated:\n- Public key: {public_key_path}\n- Private key: {private_key_path}")


if __name__ == "__main__":
    generate_rsa_keypair()
