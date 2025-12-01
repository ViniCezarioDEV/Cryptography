# My Own Text Encryption System
  
*A customizable encryption method based on Caesar shift and some references to Ja Morant (NBA Player), dynamic key generation, and character scrambling.*

---

## 📘 Overview

This project implements a **custom encryption and decryption algorithm** using:

- Dynamic key generation based on the provided text  
- Extended ASCII + accented characters (for Brazilian Portuguese people, like me)
- Multi-round scrambling of the character list  
- Fallback recursive re-encryption if the output does not change  
- Custom Caesar-like shifting with a shuffled alphabet  

It is designed for learning purposes and lightweight obfuscation — **not as a replacement for real cryptographic libraries**.

---

## 🔑 Key Features

### ✔ Dynamic Key Generator (`KEY`)
Transforms the input text into a numeric key using ASCII codes.  
If the generated key is too short, it appends extra entropy using `"JaMorant"` shifted by +12.

### ✔ Encryption (`encrypt`)
- Scrambles the character list using the given key  
- Shifts each character by `key % len(list)`  
- If no character changes, a new key is generated and encryption is retried (recursive fallback)

### ✔ Decryption (`decrypt`)
- Reverses the process used in `encrypt`  
- Uses the same fallback mechanism if needed  

### ✔ List Scrambler (`scramble_list_with_key`)
Performs multi-round deterministic shuffling using every digit of the key.

---

## 🧠 How It Works (Simplified)

1. Convert the provided text into a numeric key  
2. Scramble the alphabet based on the key  
3. Apply a Caesar-like shift  
4. Recursive fallback if encryption does not modify the string  
5. Decrypting reverses every step using the same key  

---

## 📦 Example Usage

```python
key = KEY('secret password')
content = 'my netflix password is: strongP@s$'
encypted_content = encrypt(content, key)
print(encypted_content)
print(decrypt(encypted_content, key))
