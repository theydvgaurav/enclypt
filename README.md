# Enclypt - Hybrid Encryption System

Welcome to **Enclypt**, a robust and secure hybrid encryption system that combines the best of both worlds: RSA asymmetric encryption and AES symmetric encryption. This project provides a simple yet powerful way to encrypt and decrypt sensitive data with enterprise-grade security.

## What Makes Enclypt Special?

Enclypt uses a **hybrid encryption approach** that gives you the best of both cryptographic worlds:

- **RSA Encryption**: For secure key exchange and digital signatures
- **AES Encryption**: For fast, efficient bulk data encryption
- **Hybrid System**: Combines both for optimal security and performance

This approach is similar to what you'd find in modern secure communication protocols like TLS/SSL, making it perfect for applications that need to transmit sensitive data securely.

## Features

- **Hybrid Encryption**: Combines RSA (2048-bit) and AES (256-bit) encryption
- **High Performance**: AES handles bulk data encryption efficiently
- **Enterprise Security**: RSA ensures secure key exchange
- **Easy Integration**: Simple Python API for quick implementation
- **Flexible Configuration**: Customizable key sizes and file paths
- **JSON Support**: Native support for JSON data structures


## Setting Up Your Keys

Before you can encrypt or decrypt data, you need to generate your RSA key pair. Don't worry - it's super easy!

### Generate Your Key Pair

Run the key generation script:

```bash
python key_gen.py
```

This will create two files in your project directory:
- `public.pem` - Your public key (safe to share)
- `private.pem` - Your private key (keep this secret!)



## Quick Start Guide

Let's get you up and running in just a few minutes!

### 1. Generate Your Keys
```bash
python key_gen.py
```

### 2. Set Up Environment Variables
```bash
export PUBLIC_KEY="public.pem"
export PRIVATE_KEY="private.pem"
```

### 3. Run the Example
```bash
python main.py
```

You should see output like:
```
Encrypting Data
{'encryptedKey': 'base64_encoded_key...', 'encryptedData': 'base64_encoded_data...'}
Decrypting Data
{'message': 'Hello World!'}
```
## How It Works

### The Hybrid Encryption Process

1. **Key Generation**: A random AES session key is generated
2. **RSA Encryption**: The session key is encrypted with your RSA public key
3. **AES Encryption**: Your data is encrypted with the session key
4. **Secure Transmission**: Both encrypted key and data are sent together

### The Decryption Process

1. **RSA Decryption**: The session key is decrypted using your private key
2. **AES Decryption**: Your data is decrypted using the recovered session key
3. **Data Recovery**: Your original data is restored


### What Makes This Secure?

- **Hybrid Approach**: Combines the best of symmetric and asymmetric encryption
- **Strong Algorithms**: Uses industry-standard RSA and AES
- **Secure Key Exchange**: Session keys are never transmitted in plain text
- **Proper Padding**: Uses PKCS#1 v1.5 padding for RSA
- **Random IVs**: Each encryption uses a unique initialization vector
