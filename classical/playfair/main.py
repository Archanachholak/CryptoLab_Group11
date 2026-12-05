from person1.preprocessing import prepare_plaintext, create_digraphs
from person1.encryption import generate_key_matrix, playfair_encrypt
from person2.decryption import (
    playfair_decrypt,
    digraph_frequency,
    verify
)


def main():
    keyword = input("Enter keyword: ").strip()
    plaintext = input("Enter plaintext: ").strip()

    matrix = generate_key_matrix(keyword)

    prepared = prepare_plaintext(plaintext)
    digraphs = create_digraphs(prepared)

    ciphertext = playfair_encrypt(digraphs, matrix)
    decrypted = playfair_decrypt(ciphertext, matrix)

    print("\nKey Matrix:")
    for row in matrix:
        print(" ".join(row))

    print("\nPrepared Digraphs:")
    print(" ".join(digraphs))

    print("\nCiphertext:")
    print(ciphertext)

    print("\nDecrypted Text:")
    print(decrypted)

    print("\nDigraph Frequency:")
    for pair, count in sorted(digraph_frequency(ciphertext).items()):
        print(f"{pair}: {count}")

    result = verify(
        ciphertext,
        decrypted,
        create_digraphs,
        playfair_encrypt,
        matrix
    )

    print("\nVerification:")
    print("SUCCESS" if result else "FAILED")


if __name__ == "__main__":
    main()
