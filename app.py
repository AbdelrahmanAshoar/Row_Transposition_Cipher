# Row Transposition Cipher

def create_key_order(key):
    """Convert the key (letters) into numeric order based on alphabetical sorting."""
    key = key.upper()
    order = sorted(list(key))
    return [order.index(k) + 1 for k in key]


def encrypt(plaintext, key):
    """Encrypt plaintext using Row Transposition Cipher."""
    plaintext = plaintext.replace(" ", "").upper()
    key_order = create_key_order(key)
    num_cols = len(key_order)
    
    # Padding if not multiple of num_cols
    while len(plaintext) % num_cols != 0:
        plaintext += "_"
    
    # Create table (rows)
    rows = [plaintext[i:i + num_cols] for i in range(0, len(plaintext), num_cols)]
    
    # Read columns in order of key numbers
    ciphertext = ""
    for n in sorted(set(key_order)):
        col_index = key_order.index(n)
        for row in rows:
            ciphertext += row[col_index]
    
    return ciphertext


def decrypt(ciphertext, key):
    """Decrypt ciphertext using Row Transposition Cipher."""
    key_order = create_key_order(key)
    num_cols = len(key_order)
    num_rows = len(ciphertext) // num_cols
    
    # Create empty matrix
    matrix = [[""] * num_cols for _ in range(num_rows)]
    
    # Fill columns in sorted key order
    index = 0
    for n in sorted(set(key_order)):
        col_index = key_order.index(n)
        for row in range(num_rows):
            matrix[row][col_index] = ciphertext[index]
            index += 1
    
    # Read rows to get plaintext
    plaintext = "".join("".join(row) for row in matrix)
    return plaintext.replace("_", "").lower()


# -------------------------------
# Main Program (User Input)
# -------------------------------
print("=== Row Transposition Cipher ===")

plaintext = input("Enter the plaintext: ")
key = input("Enter the keyword (letters or numbers): ")

cipher = encrypt(plaintext, key)
decrypted = decrypt(cipher, key)

print("\n--- Results ---")
print(f"Plaintext : {plaintext}")
print(f"Keyword   : {key}")
print(f"Ciphertext: {cipher}")
print(f"Decrypted : {decrypted}")
