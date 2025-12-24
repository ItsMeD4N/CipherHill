import numpy as np
import math

MODULUS = 26
KEY_SIZE = 2

def char_to_num(char):
    return ord(char.upper()) - ord('A')

def num_to_char(num):
    return chr((num % MODULUS) + ord('A'))

def get_determinant_modular(matrix, modulus):
    det = int(np.round(np.linalg.det(matrix)))
    return det % modulus

def mod_inverse(a, m):
    a = a % m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

def is_key_valid(matrix, modulus):
    det = get_determinant_modular(matrix, modulus)
    return det != 0 and math.gcd(det, modulus) == 1

def text_to_blocks(text, size):
    text = text.replace(" ", "").upper()
    remainder = len(text) % size
    if remainder != 0:
        padding_len = size - remainder
        text += 'X' * padding_len
    blocks = []
    for i in range(0, len(text), size):
        chunk = text[i:i+size]
        vec = np.array([[char_to_num(c)] for c in chunk])
        blocks.append(vec)
    return blocks

def encrypt_standard_hill(plaintext, key_matrix):
    blocks = text_to_blocks(plaintext, KEY_SIZE)
    ciphertext = ""
    for block in blocks:
        cipher_vec = np.dot(key_matrix, block) % MODULUS
        cipher_chars = "".join([num_to_char(n[0]) for n in cipher_vec])
        ciphertext += cipher_chars
    return ciphertext

def encrypt_dynamic_hill(plaintext, start_key):
    blocks = text_to_blocks(plaintext, KEY_SIZE)
    ciphertext = ""
    current_key = start_key.copy()
    shift_matrix = np.eye(KEY_SIZE, dtype=int)
    print("\n--- DETAIL PROSES DINAMIS ---")
    for i, block in enumerate(blocks):
        cipher_vec = np.dot(current_key, block) % MODULUS
        block_text = "".join([num_to_char(n[0]) for n in block])
        cipher_text_block = "".join([num_to_char(n[0]) for n in cipher_vec])
        print(f"Blok {i+1} [{block_text}]:")
        print(f"  > Key Matriks: \n{current_key}")
        print(f"  > Cipher Out : {cipher_text_block}")
        ciphertext += cipher_text_block
        valid = False
        temp_key = current_key.copy()
        attempt = 0
        while not valid:
            attempt += 1
            temp_key = (temp_key + shift_matrix) % MODULUS
            if is_key_valid(temp_key, MODULUS):
                current_key = temp_key
                valid = True
                print(f"  > Update Key: Berhasil (Pergeseran ke-{attempt})")
    return ciphertext

if __name__ == "__main__":
    pesan = "KAMPUSGANESHA"
    kunci_awal = np.array([
        [3, 3],
        [2, 5]
    ])
    print(f"PLAINTEXT ASLI: {pesan}")
    print("="*40)
    hasil_std = encrypt_standard_hill(pesan, kunci_awal)
    hasil_dyn = encrypt_dynamic_hill(pesan, kunci_awal)
    print("\n" + "="*40)
    print("HASIL AKHIR PERBANDINGAN")
    print("="*40)
    print(f"Plaintext     : {pesan} (+Padding 'X')")
    print(f"Hill Standar  : {hasil_std}")
    print(f"Hill Dinamis  : {hasil_dyn}")
