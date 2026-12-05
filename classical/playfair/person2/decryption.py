from collections import Counter


def find_position(matrix, letter):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == letter:
                return r, c
    raise ValueError(f"Letter {letter} not found")


def playfair_decrypt(ciphertext, matrix):
    if len(ciphertext) % 2 != 0:
        raise ValueError("Ciphertext length must be even")

    plaintext = ""

    for i in range(0, len(ciphertext), 2):
        a, b = ciphertext[i], ciphertext[i + 1]
        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:
            plaintext += matrix[r1][(c1 - 1) % 5]
            plaintext += matrix[r2][(c2 - 1) % 5]
        elif c1 == c2:
            plaintext += matrix[(r1 - 1) % 5][c1]
            plaintext += matrix[(r2 - 1) % 5][c2]
        else:
            plaintext += matrix[r1][c2]
            plaintext += matrix[r2][c1]

    return plaintext


def digraph_frequency(ciphertext):
    digraphs = [
        ciphertext[i:i+2]
        for i in range(0, len(ciphertext), 2)
    ]
    return Counter(digraphs)


def verify(ciphertext, decrypted_text, create_digraphs, playfair_encrypt, matrix):
    digraphs = create_digraphs(decrypted_text)
    re_encrypted = playfair_encrypt(digraphs, matrix)
    return re_encrypted == ciphertext
