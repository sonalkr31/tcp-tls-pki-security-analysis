import hashlib
import hmac


def hkdf_extract(salt, ikm):
    return hmac.new(
        salt, ikm, hashlib.sha384
    ).digest()


def hkdf_expand(prk, info, length):
    hash_length = hashlib.sha384().digest_size

    if not 0 <= length <= 255 * hash_length:
        raise ValueError("Invalid output length")

    output = b""
    previous = b""
    counter = 1

    while len(output) < length:
        previous = hmac.new(
            prk,
            previous + info + bytes([counter]),
            hashlib.sha384
        ).digest()

        output += previous
        counter += 1

    return output[:length]


# Synthetic educational inputs, NOT actual TLS secrets.
classical_secret = bytes(range(32))
pq_secret = bytes(range(32, 64))

combined_secret = pq_secret + classical_secret

salt = bytes(48)

prk = hkdf_extract(salt, combined_secret)

client_key = hkdf_expand(
    prk, b"demo client key", 32
)

server_key = hkdf_expand(
    prk, b"demo server key", 32
)

print("=== HKDF-SHA384 EDUCATIONAL DEMO ===")
print("Classical secret length:", len(classical_secret))
print("Post-quantum secret length:", len(pq_secret))
print("Combined secret length:", len(combined_secret))
print("PRK length:", len(prk))
print("Client key length:", len(client_key))
print("Server key length:", len(server_key))

print("Client demo key:", client_key.hex())
print("Server demo key:", server_key.hex())

assert len(prk) == 48
assert len(client_key) == 32
assert len(server_key) == 32
assert client_key != server_key

print("Key separation test: PASS")
print("Length validation: PASS")
