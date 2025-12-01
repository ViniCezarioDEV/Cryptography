import string

characters_list = list(string.ascii_letters +
                       string.punctuation +
                       'áÁàÀäÄãÃâÂ' +
                       'éÉèÈëËẽẼêÊ' +
                       'íÍìÌïÏĩĨîÎ' +
                       'óÓòÒöÖõÕôÔ' +
                       'úÚùÙüÜũŨûÛ' +
                       'çÇ' +
                       string.digits)

def KEY(text):
    key = ''
    for i in text:
        j = str(ord(i))
        key += j

    if len(key) < 12:
        for i in 'JaMorant':
            j = ord(i) + 12
            key += str(j)

    return int(key)


def encrypt(text, key):
    characters_list_alternative = scramble_list_with_key(characters_list, key)

    encrypted_text = ""
    for character in text:
        if character in characters_list_alternative:
            current_index = characters_list_alternative.index(character)
            new_index = (current_index + key) % len(characters_list_alternative)
            encrypted_char = characters_list_alternative[new_index]
            encrypted_text += encrypted_char
        else:
            encrypted_text += character

    if encrypted_text == text:
        cesar = ''
        for i in 'JaMorant':
            j = ord(i) + 12
            cesar += str(j)

        new_key = KEY(str(key) + cesar)
        crypto_text = encrypt(text, new_key)
        return crypto_text

    return encrypted_text


def decrypt(text, key):
    characters_list_alternative = scramble_list_with_key(characters_list, key)
    decrypted_text = ""
    for character in text:
        if character in characters_list_alternative:
            current_index = characters_list_alternative.index(character)
            original_index = (current_index - key) % len(characters_list_alternative)
            decrypted_char = characters_list_alternative[original_index]
            decrypted_text += decrypted_char
        else:
            decrypted_text += character

    if decrypted_text == text:
        cesar = ''
        for i in 'JaMorant':
            j = ord(i) + 12
            cesar += str(j)

        new_key = KEY(str(key) + cesar)
        decrypt_text = decrypt(text, new_key)
        return decrypt_text

    return decrypted_text




def scramble_list_with_key(base_list, key_value):
    scrambled = base_list.copy()

    key_str = str(key_value)

    for round_num in range(121):
        for i, digit in enumerate(key_str):
            digit_int = int(digit) if digit.isdigit() else ord(digit)
            pos1 = (digit_int + i + round_num) % len(scrambled)
            pos2 = (digit_int * (i + 1) + round_num) % len(scrambled)
            scrambled[pos1], scrambled[pos2] = scrambled[pos2], scrambled[pos1]

    scrambled.reverse()
    return scrambled


key = KEY('super secret password')

content = 'johndoe@gmail.com|netflixStrongPassword123'
encrypted_content = encrypt(content, key)
print(encrypted_content)

print(decrypt(encrypted_content, key))
