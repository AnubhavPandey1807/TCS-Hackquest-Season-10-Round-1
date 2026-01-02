import time
import random
from binascii import unhexlify

cipher_hex = "f60d1ef6307bc56ed4f3f8fe41ea97ccd2bf71addddfcd874be7083b601303b923ebba81ca"
cipher = unhexlify(cipher_hex)

known = b"HQX{"
ks_known = bytes(c ^ k for c, k in zip(cipher, known))

now = int(time.time())

for seed in range(now - 7*86400, now + 1):
    random.seed(seed)

    # try ALL realistic byte generators
    streams = {
        "randint": [random.randint(0, 255) for _ in range(len(known))],
    }

    random.seed(seed)
    streams["random"] = [int(random.random() * 256) for _ in range(len(known))]

    random.seed(seed)
    streams["getbits"] = [random.getrandbits(8) for _ in range(len(known))]

    for name, s in streams.items():
        if bytes(s) == ks_known:
            print("[+] MATCH FOUND")
            print("Seed:", seed)
            print("Method:", name)

            # decrypt full flag
            random.seed(seed)
            if name == "randint":
                ks = bytearray(random.randint(0, 255) for _ in range(len(cipher)))
            elif name == "random":
                ks = bytearray(int(random.random() * 256) for _ in range(len(cipher)))
            else:
                ks = bytearray(random.getrandbits(8) for _ in range(len(cipher)))

            flag = bytes(c ^ k for c, k in zip(cipher, ks))
            print("FLAG:", flag)
            exit()
