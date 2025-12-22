# pip install pqcrypto

import pqcrypto.kem.ml_kem_512 as mlkem

def main():
    pk, sk = mlkem.generate_keypair()

    # sanity checks (helpful for avoiding swapped variables)
    print("pk len =", len(pk))
    print("sk len =", len(sk))  

    ct, ss = mlkem.encrypt(pk)
    _ss = mlkem.decrypt(sk, ct)

    assert ss == _ss
    print("OK: shared secrets match.")

if __name__ == "__main__":
    main()